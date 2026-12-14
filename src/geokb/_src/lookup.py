"""Finding the entries a request's words point at, by a fixed rule.

The first step from a request to a sentence is to find which words of the knowledge
base it uses. Lookup does that without judgement: it splits the request into words
and scores every entry by the words it shares, weighting a word by how rare it is in
the knowledge base, so the same request always gives the same entries in the same
order.
"""

from __future__ import annotations

import dataclasses
import math
import re
from collections.abc import Iterable

from geokb._src.entries import Entry, KnowledgeBase, by_part, flatten


# Fields an entry is named by (weight 2) and described by (weight 1).
NAME_FIELDS = ("id", "aliases")
TEXT_FIELDS = ("summary", "text", "intent", "statement", "hides")
NAME_WEIGHT = 2.0
TEXT_WEIGHT = 1.0
# Words that say nothing about which entry is meant.
STOPWORDS = frozenset(
    [
        "a",
        "about",
        "actually",
        "all",
        "also",
        "an",
        "and",
        "any",
        "are",
        "as",
        "at",
        "be",
        "because",
        "been",
        "being",
        "both",
        "but",
        "by",
        "can",
        "could",
        "did",
        "do",
        "does",
        "each",
        "for",
        "from",
        "get",
        "getting",
        "give",
        "got",
        "had",
        "has",
        "have",
        "here",
        "how",
        "i",
        "if",
        "in",
        "into",
        "is",
        "it",
        "its",
        "just",
        "kind",
        "kinda",
        "know",
        "like",
        "me",
        "might",
        "more",
        "most",
        "much",
        "my",
        "need",
        "nothing",
        "now",
        "of",
        "off",
        "on",
        "only",
        "or",
        "other",
        "our",
        "out",
        "over",
        "really",
        "roughly",
        "same",
        "should",
        "show",
        "so",
        "some",
        "something",
        "sort",
        "such",
        "take",
        "than",
        "that",
        "the",
        "their",
        "them",
        "then",
        "there",
        "these",
        "they",
        "thing",
        "this",
        "those",
        "to",
        "too",
        "try",
        "up",
        "us",
        "very",
        "want",
        "was",
        "we",
        "were",
        "what",
        "when",
        "where",
        "whether",
        "which",
        "while",
        "who",
        "will",
        "with",
        "would",
        "you",
        "your",
    ]
)
# Parts a request is looked up in by default: what it may ask for and with what.
PARTS = ("clause", "strategy", "noun", "verb", "question", "principle", "property")


@dataclasses.dataclass(frozen=True)
class Hit:
    """One entry a request points at.

    Args:
        id: The entry's id.
        part: Its part of speech.
        score: s = Σ_w idf(w) · weight(w), over the request's words w the entry has.
        words: The request's words it has, in the request's order.
    """

    id: str
    part: str
    score: float
    words: tuple[str, ...]


def words(text: str) -> list[str]:
    """The words of a text, lower case, without stopwords, each cut to its stem.

    Examples:
        >>> words("How big are the plumes, and did the leaks get worse?")
        ['big', 'plum', 'leak', 'wors']
        >>> words("matched_filter (MF)")
        ['match', 'filter', 'mf']
    """
    tokens = re.findall(r"[a-z0-9]+", text.lower().replace("_", " "))
    # A single letter (the "s" of "that's") names nothing.
    kept = [token for token in tokens if len(token) > 1 and token not in STOPWORDS]
    return [_stem(token) for token in kept]


def _stem(word: str) -> str:
    """Cut a word to the stem its forms share: warms, warming and warmed to warm.

    A plural ``s`` is dropped (but not of ``ss``, ``us`` or ``is``), then one
    suffix (``ing``, ``ed``, ``es``), a doubled final consonant is undone (mapping to
    map), a final ``e`` is dropped, so share and sharing meet, and a final ``y``
    after a consonant becomes ``i``, so eddy and eddies meet. A stem keeps three
    letters.

    Examples:
        >>> forms = ("warming", "warms", "mapping", "share", "sharing")
        >>> [_stem(word) for word in forms]
        ['warm', 'warm', 'map', 'shar', 'shar']
        >>> [_stem(word) for word in ("gas", "class", "flux", "mf")]
        ['gas', 'class', 'flux', 'mf']
        >>> [_stem(word) for word in ("speed", "speeds", "mapping", "mappings")]
        ['spe', 'spe', 'map', 'map']
        >>> [_stem(word) for word in ("eddy", "eddies", "day")]
        ['eddi', 'eddi', 'day']
    """
    # a plural s first, so a plural and its singular meet: speeds and speed,
    # mappings and mapping
    plural = word.endswith("s") and not word.endswith(("ss", "us", "is"))
    if plural and len(word) - 1 >= 3:
        word = word[:-1]
    for suffix in ("ing", "ed", "es"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            word = word[: -len(suffix)]
            break
    doubled = len(word) > 3 and word[-1] == word[-2] and word[-1] not in "aeiouls"
    if doubled:
        word = word[:-1]
    if len(word) > 3 and word.endswith("e"):
        word = word[:-1]
    # eddy and eddie (from eddies) meet at eddi
    if len(word) > 3 and word.endswith("y") and word[-2] not in "aeiou":
        word = word[:-1] + "i"
    return word


def _flat(value: object) -> Iterable[str]:
    """Every string inside a value, a string, a list of strings or None."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from _flat(item)


def _fields(entry: Entry, fields: tuple[str, ...]) -> set[str]:
    """The words of the given fields of an entry."""
    found: set[str] = set()
    for field in fields:
        for text in _flat(entry.get(field)):
            found.update(words(text))
    return found


def index(
    knowledge_base: KnowledgeBase, parts: tuple[str, ...] = PARTS
) -> dict[str, tuple[Entry, set[str], set[str]]]:
    """Each entry of the parts, with the words it is named by and described by."""
    found = {}
    for part in parts:
        for entry in by_part(knowledge_base, part):
            named = _fields(entry, NAME_FIELDS)
            described = _fields(entry, TEXT_FIELDS) - named
            found[entry["id"]] = (entry, named, described)
    return found


def lookup(
    knowledge_base: KnowledgeBase,
    request: str,
    parts: tuple[str, ...] = PARTS,
    limit: int = 10,
) -> list[Hit]:
    """The entries a request's words point at, best first.

    s(e) = Σ_{w ∈ q ∩ e} idf(w) · weight(w, e),  idf(w) = log(N / n_w),

    with q the request's words, N the number of entries searched, n_w the number of
    them that have w, and weight 2 where e is named by w (its id or an alias) and 1
    where e only describes it (summary, text, intent, statement, what it hides).

    Args:
        knowledge_base: All entries.
        request: The request, in any words.
        parts: The parts of speech to search.
        limit: How many entries to return.

    Returns:
        At most ``limit`` hits with a positive score, highest first and by id
        among equal scores, so a request always gives the same list.

    Examples:
        >>> knowledge_base = {
        ...     "ime_flux": {"id": "ime_flux", "part": "strategy",
        ...                  "aliases": ["integrated mass enhancement"],
        ...                  "summary": "Flux of a plume from its mass."},
        ...     "kriging": {"id": "kriging", "part": "strategy",
        ...                 "summary": "Map a field from scattered points."},
        ... }
        >>> [hit.id for hit in lookup(knowledge_base, "what's the flux of this plume?")]
        ['ime_flux']
        >>> lookup(knowledge_base, "the of a")
        []
    """
    entries = index(knowledge_base, parts)
    count = len(entries)
    holders: dict[str, int] = {}
    for _, named, described in entries.values():
        for word in named | described:
            holders[word] = holders.get(word, 0) + 1
    asked = list(dict.fromkeys(words(request)))
    hits = []
    for name, (entry, named, described) in entries.items():
        score = 0.0
        matched = []
        for word in asked:
            if word in named:
                weight = NAME_WEIGHT
            elif word in described:
                weight = TEXT_WEIGHT
            else:
                continue
            # idf(w) = log(N / n_w)
            score += math.log(count / holders[word]) * weight
            matched.append(word)
        if score > 0.0:
            hits.append(Hit(name, entry["part"], score, tuple(matched)))
    hits.sort(key=lambda hit: (-hit.score, hit.id))
    return hits[:limit]


def clause_recall(knowledge_base: KnowledgeBase, limit: int = 10) -> float:
    """How well a sentence's own text finds the clauses of its accepted parses.

    r = Σ_s |C_s ∩ L_s| / Σ_s |C_s|,

    with C_s the clauses of the accepted parses of sentence s and L_s the first
    ``limit`` clauses that looking up its text returns. This is the baseline a
    better lookup must beat; it is not a target.

    Args:
        knowledge_base: All entries.
        limit: How many clauses each lookup returns.

    Returns:
        r, between 0 and 1.
    """
    found = 0
    total = 0
    for sentence in by_part(knowledge_base, "sentence"):
        clauses = {
            name
            for parse in sentence["parses"]
            if parse["status"] == "accepted"
            for name, _ in flatten(parse)
        }
        hits = lookup(knowledge_base, sentence["text"], ("clause",), limit)
        found += len(clauses & {hit.id for hit in hits})
        total += len(clauses)
    return found / total
