"""The house notation as entries: one ``symbol`` entry per symbol of the maths
standard, taken out of the GeoStack skills (``style-math`` and the skills that write
maths), with its macro, its Unicode, its shape, its units, its role and its topic.

The skills stay the prose; the entries are the one table every page and every agent
reads. The checks here hold the rules ``style-math`` states about how a symbol may be
written (no ``\\bm``, no ``\\operatorname``, no ``^*``, no mathematical bold in Unicode)
and keep each entry's closed lists closed. A conflict between the skills is ``open``
on the entries it touches until it is settled, then ``decided``, and the design page
records the decision.
"""

from __future__ import annotations

import re

from geokb._src.entries import Entry, KnowledgeBase
from geokb._src.symbols import ROLE_MACROS


#: what kind of object a symbol is (its `object`); the letter's typeface follows from it
OBJECTS = (
    "scalar",
    "vector",
    "matrix",
    "set",
    "space",
    "index",
    "size",
    "field",
    "function",
    "linear_map",
    "operator",
    "functional",
    "density",
    "family",
    "random_operator",
    "differential",
    "decoration",
    "relation",
    "macro",
    "convention",
)
#: the topic files of ``style-math`` (``references/``), and the domain tables
TOPICS = (
    "typography",
    "roles",
    "role_families",
    "indices",
    "linear_algebra",
    "probability",
    "extremes",
    "stochastic_processes",
    "functions",
    "calculus",
    "neural_operators",
    "optimisation",
    "kernels",
    "geoscience",
    "methane",
)
#: the chunks of the roles topic, in the order the page lists them: the coordinates,
#: the domains they range over, each role's field on its part of them, its vector,
#: its stacks, the rest
GROUPS = ("coordinates", "geometries", "fields", "vectors", "stacks", "other")
#: the topics whose symbols are grouped
GROUPED_TOPICS = ("roles",)
#: the skills a symbol may be taken from; ``source`` names one, then where in it
SKILLS = (
    "style-math",
    "style-python",
    "style-code-sketch",
    "repo-math-reference",
    "repo-tutorials",
    "six-step-cycle",
    "derivation",
    "explainer",
)
#: the fields every symbol entry has
REQUIRED = ("topic", "object", "name", "macro", "unicode", "meaning", "source")
#: forms ``style-math`` forbids in the maths of any page
FORBIDDEN_TEX = {
    r"\bm{": "\\bm, which MathJax rejects",
    r"\operatorname": "\\operatorname, which GitHub rejects",
    "^*": "^*, which reads as a conjugate; write ^\\star or _*",
    r"\,": "a spacing macro",
    r"\;": "a spacing macro",
    r"\quad": "a spacing macro",
    r"\qquad": "a spacing macro",
    r"\!": "a spacing macro",
    r"\:": "a spacing macro",
    r"\dfrac": "a sizing macro",
    r"\tfrac": "a sizing macro",
    r"\big": "a sizing macro",
    r"\Big": "a sizing macro",
}
# Mathematical bold and bold italic Latin and Greek, which terminals draw unreliably,
# as code point ranges, and ᵧ (U+1D67), which is a Greek gamma and not a y.
_BOLD_RANGES = (
    (0x1D400, 0x1D433),
    (0x1D468, 0x1D49B),
    (0x1D6A8, 0x1D6E1),
    (0x1D71C, 0x1D755),
    (0x1D67, 0x1D67),
)
_OPEN = re.compile(r"N\d+")
_IDENTIFIER = re.compile(r"[a-z_][a-z0-9_]*")


def check(knowledge_base: KnowledgeBase, entry: Entry) -> list[str]:
    """Check one symbol entry against the house notation's own rules.

    Args:
        knowledge_base: Every entry, to resolve the dims a symbol's code names.
        entry: A ``symbol`` entry.

    Returns:
        One line per problem; empty when the entry is well formed.

    Examples:
        >>> kb = {"dim.state": {"id": "dim.state", "part": "dim"}}
        >>> entry = {"id": "sym.state", "topic": "roles", "group": "vectors",
        ...          "object": "vector",
        ...          "name": "state", "macro": r"\\vect{x}", "unicode": "x",
        ...          "meaning": "the input of the forward model",
        ...          "source": ["style-math §3"],
        ...          "code": {"name": "state", "dims": ["state"]}}
        >>> check(kb, entry)
        []
        >>> check(kb, {**entry, "unicode": "𝐱", "macro": r"\\bm{x}"})[0]
        'sym.state: the macro uses \\\\bm, which MathJax rejects'
    """
    name = entry["id"]
    problems = [
        f"{name}: a symbol needs {key!r}" for key in REQUIRED if not entry.get(key)
    ]
    if problems:
        return problems
    if entry["object"] not in OBJECTS:
        problems.append(f"{name}: unknown object {entry['object']!r}")
    if entry["topic"] not in TOPICS:
        problems.append(f"{name}: unknown topic {entry['topic']!r}")
    if entry["topic"] in GROUPED_TOPICS and entry.get("group") not in GROUPS:
        problems.append(f"{name}: a {entry['topic']} symbol needs a group in {GROUPS}")
    if entry["topic"] not in GROUPED_TOPICS and "group" in entry:
        problems.append(f"{name}: only {', '.join(GROUPED_TOPICS)} symbols are grouped")
    if "role" in entry and entry["role"] not in ROLE_MACROS:
        problems.append(f"{name}: unknown role {entry['role']!r}")
    for form, why in FORBIDDEN_TEX.items():
        written = (entry["macro"], entry.get("shape", ""), entry.get("domain", ""))
        if any(form in text for text in written):
            problems.append(f"{name}: the macro uses {why}")
    if _has_bold(entry["unicode"]):
        problems.append(f"{name}: the Unicode has a mathematical bold letter or ᵧ")
    for source in entry["source"]:
        if source.split(" ")[0] not in SKILLS:
            problems.append(f"{name}: source {source!r} names no known skill")
    for state in ("open", "decided"):
        for conflict in entry.get(state, []):
            if not _OPEN.fullmatch(conflict):
                problems.append(
                    f"{name}: {state} conflict {conflict!r} is not N<number>"
                )
    if both := set(entry.get("open", [])) & set(entry.get("decided", [])):
        problems.append(f"{name}: {', '.join(sorted(both))} both open and decided")
    code = entry.get("code", {})
    if "name" in code and not _IDENTIFIER.fullmatch(code["name"]):
        problems.append(f"{name}: code name {code['name']!r} is not snake_case")
    for dim in code.get("dims", []):
        if not _is_dim(knowledge_base, dim):
            problems.append(f"{name}: code dim {dim!r} is not in kb/core/dims.yaml")
    return problems


def _is_dim(knowledge_base: KnowledgeBase, dim: str) -> bool:
    """Whether a dim name is a dim entry or one of its aliases."""
    if knowledge_base.get(f"dim.{dim}", {}).get("part") == "dim":
        return True
    return any(
        dim in entry.get("aliases", [])
        for entry in knowledge_base.values()
        if entry.get("part") == "dim"
    )


def _has_bold(text: str) -> bool:
    """Whether a text holds a mathematical bold letter or ᵧ.

    Examples:
        >>> _has_bold("Σ_x"), _has_bold("\U0001d431"), _has_bold("Σᵧ")
        (False, True, True)
    """
    return any(low <= ord(c) <= high for c in text for low, high in _BOLD_RANGES)
