"""The symbols of a strategy: what each argument is called in its maths, the role it
plays, and the types its code gives it.

A strategy whose contract names a ``symbol`` for an argument is *symbolised*. Its
equations colour every symbol by role with the site's macros (``\\rIn{…}`` for an
input, ``\\rOut{…}`` for an output, …), its ``where`` list names the symbols the
contract does not hold, and its ``sizes`` give a size symbol for each dim left to the
clause. The checks here make the maths, the contract and the code say the same thing.
"""

from __future__ import annotations

import ast
import re

from geokb._src.entries import Entry, KnowledgeBase


# The roles a symbol can play, with the macro that colours it (myst.yml, geostack.css).
ROLE_MACROS = {
    "input": "rIn",
    "external": "rExt",
    "parameter": "rPar",
    "constant": "rCon",
    "state": "rSta",
    "estimated": "rEst",
    "output": "rOut",
}
MACRO_ROLES = {macro: role for role, macro in ROLE_MACROS.items()}
# An input of the contract plays one of these roles; an output, one of the last two.
INPUT_ROLES = ("input", "external", "parameter", "constant", "state")
OUTPUT_ROLES = ("output", "estimated")
# The element types of an argument, with jaxtyping's name and Arrow's.
DTYPES = {
    "float": ("Float", "Float64"),
    "int": ("Int", "Int64"),
    "bool": ("Bool", "Boolean"),
    "complex": ("Complex", None),
    "str": (None, "Utf8"),
    "time": (None, "Datetime"),
    "any": ("Shaped", "Any"),
}
_MACRO = re.compile(r"\\(" + "|".join(MACRO_ROLES) + r")\{")


def is_symbolised(strategy: Entry) -> bool:
    """Whether any argument of a strategy's contract names its symbol.

    Examples:
        >>> is_symbolised({"contract": {"inputs": {"x": {"symbol": "x"}}}})
        True
        >>> is_symbolised({"contract": {"inputs": {"x": {"dims": []}}}})
        False
    """
    return any("symbol" in argument for _, _, argument in sided(strategy))


def sided(strategy: Entry) -> list[tuple[str, str, Entry]]:
    """Every argument of a strategy's contract with its side and name, inputs first.

    An input and an output may share a name (a field scaled in place), so they are
    kept apart here.

    Examples:
        >>> contract = {"inputs": {"field": {"symbol": "a"}},
        ...             "outputs": {"field": {"symbol": "b"}}}
        >>> [(side, name) for side, name, _ in sided({"contract": contract})]
        [('inputs', 'field'), ('outputs', 'field')]
    """
    contract = strategy.get("contract")
    if not isinstance(contract, dict):
        return []
    return [
        (side, name, argument)
        for side in ("inputs", "outputs")
        for name, argument in contract.get(side, {}).items()
    ]


def arguments(strategy: Entry) -> dict[str, Entry]:
    """Every argument of a strategy's contract, inputs first, by name.

    Examples:
        >>> contract = {"inputs": {"x": {}}, "outputs": {"y": {}}}
        >>> list(arguments({"contract": contract}))
        ['x', 'y']
    """
    contract = strategy.get("contract")
    if not isinstance(contract, dict):
        return {}
    return {**contract.get("inputs", {}), **contract.get("outputs", {})}


def coloured(tex: str) -> list[tuple[str, str]]:
    """Every symbol a TeX string colours, with its role, in order.

    The macro's argument is read to its matching brace, so a symbol may hold braces of
    its own.

    Examples:
        >>> coloured(r"\\rOut{r} = \\rIn{\\frac{\\mathrm{d}M}{\\mathrm{d}t}} - x")
        [('output', 'r'), ('input', '\\\\frac{\\\\mathrm{d}M}{\\\\mathrm{d}t}')]
        >>> coloured("y = a x")
        []
    """
    found = []
    for match in _MACRO.finditer(tex):
        depth = 1
        position = match.end()
        while position < len(tex) and depth:
            depth += {"{": 1, "}": -1}.get(tex[position], 0)
            position += 1
        symbol = tex[match.end() : position - 1]
        found.append((MACRO_ROLES[match.group(1)], _plain(symbol)))
    return found


def _plain(tex: str) -> str:
    """A TeX string without its spaces, so two spellings of one symbol compare equal."""
    return re.sub(r"\s+", "", tex)


def declared(strategy: Entry) -> dict[str, str | None]:
    """Every symbol a strategy declares, with its role: an argument's ``symbol`` and
    ``element``, and each ``where`` entry (whose role may be left out).

    Examples:
        >>> strategy = {
        ...     "contract": {"inputs": {"x": {"symbol": r"\\vect{x}", "role": "input",
        ...                                   "element": "x_n"}}},
        ...     "where": [{"symbol": r"\\mathcal{D}", "means": "the rows"}],
        ... }
        >>> declared(strategy)
        {'\\\\vect{x}': 'input', 'x_n': 'input', '\\\\mathcal{D}': None}
    """
    symbols: dict[str, str | None] = {}
    for _, _, argument in sided(strategy):
        for key in ("symbol", "element"):
            if key in argument:
                symbols[_plain(argument[key])] = argument.get("role")
    for entry in strategy.get("where", []):
        symbols[_plain(entry.get("symbol", ""))] = entry.get("role")
    return symbols


def family(symbol: str, index: list[str]) -> re.Pattern[str]:
    """A pattern for every member of a family of symbols: the symbol with each index
    letter of its subscripts replaced by any other index (``\\mu_k`` matches
    ``\\mu_1`` and ``\\mu_{k^\\star}``).

    Examples:
        >>> pattern = family(r"\\mu_{t,k}", ["k"])
        >>> bool(pattern.fullmatch(r"\\mu_{t,2}"))
        True
        >>> bool(pattern.fullmatch(r"\\mu_{s,2}"))
        False
        >>> bool(family(r"\\sigma_k^2", ["k"]).fullmatch(r"\\sigma_1^2"))
        True

        An iteration's superscript is an index too:

        >>> bool(family(r"\\vect{z}^{(k)}", ["k"]).fullmatch(r"\\vect{z}^{(k-1)}"))
        True
    """
    plain = _plain(symbol)
    letters = "".join(re.escape(letter) for letter in index)
    # an index letter stands alone after _, {, , or ( and before }, ,, ^, ) or the end
    pieces = re.split(rf"(?<=[_{{,(])([{letters}])(?=[}},^)]|$)", plain)
    pattern = ""
    for position, piece in enumerate(pieces):
        if position % 2:
            pattern += r"(?:[^{},()\s]+|\{[^{}]*\}|\\[a-zA-Z]+)"
        else:
            pattern += re.escape(piece)
    return re.compile(pattern)


def _known(
    symbols: dict[str, str | None], families: dict[str, re.Pattern[str]], symbol: str
) -> str | None:
    """The declared form a coloured symbol is, itself or a member of a family."""
    if symbol in symbols:
        return symbol
    # the most specific family first: \\mu_{t,k} before \\mu_k
    matches = [form for form, pattern in families.items() if pattern.fullmatch(symbol)]
    return max(matches, key=len, default=None)


def annotation(knowledge_base: KnowledgeBase, argument: Entry) -> str:
    """The type an argument has in the code: jaxtyping for an array, the carrier's own
    form for a carrier, and a table's form for a column of a table.

    Examples:
        >>> annotation({}, {"dims": ["cell", "channel"]})
        'Float[Array, "cell channel"]'
        >>> annotation({}, {"dims": ["{term}"], "dtype": "bool"})
        'Bool[Array, "term"]'
        >>> kb = {"carrier.geoarray": {"annotation": "GeoArray",
        ...                            "maps": {"cell": "y x"}}}
        >>> annotation(kb, {"dims": ["cell"], "carrier": "geoarray"})
        'GeoArray["y x"]'

        An element the clause names may stand for several axes (a cell on a day):

        >>> annotation({}, {"dims": ["{element}"], "many": True})
        'Float[Array, "*element"]'
    """
    # a dim the clause binds to several axes is variadic in jaxtyping
    variadic = "*" if argument.get("many") else ""
    dims = [
        variadic + dim.strip("{}") if dim.startswith("{") else dim
        for dim in argument.get("dims", [])
    ]
    carrier = argument.get("carrier")
    if carrier is not None:
        entry = knowledge_base.get(f"carrier.{carrier}", {})
        maps = entry.get("maps", {})
        # a dim the clause binds is one of the carrier's spatial domains
        spatial = entry.get("spatial", "")
        mapped = [
            spatial if dim.startswith("{") else maps.get(dim, dim)
            for dim in argument.get("dims", [])
        ]
        return f'{entry.get("annotation", carrier)}["{" ".join(mapped)}"]'
    jaxtyping = DTYPES.get(argument.get("dtype", "float"), ("Float", None))[0]
    return f'{jaxtyping or "Shaped"}[Array, "{" ".join(dims)}"]'


def tables(strategy: Entry) -> dict[str, list[str]]:
    """The tables a strategy's contract reads and writes, each with its columns.

    Examples:
        >>> contract = {"inputs": {"k": {"table": "rows"}, "v": {"table": "rows"}},
        ...             "outputs": {"a": {"table": "groups"}, "n": {}}}
        >>> tables({"contract": contract})
        {'rows': ['k', 'v'], 'groups': ['a']}
    """
    found: dict[str, list[str]] = {}
    for _, name, argument in sided(strategy):
        if "table" in argument:
            found.setdefault(argument["table"], []).append(name)
    return found


def table_annotation(strategy: Entry, table: str) -> str:
    """A table's type, its row dim then each column with its Arrow type.

    Examples:
        >>> contract = {"inputs": {
        ...     "key": {"table": "rows", "dims": ["{element}"], "dtype": "str"},
        ...     "values": {"table": "rows", "dims": ["{element}"]}}}
        >>> table_annotation({"contract": contract}, "rows")
        'Table["element", key: Utf8, values: Float64]'
    """
    columns = [
        (name, argument)
        for _, name, argument in sided(strategy)
        if argument.get("table") == table
    ]
    row = " ".join(dim.strip("{}") for dim in columns[0][1].get("dims", []))
    typed = [f"{name}: {DTYPES[a.get('dtype', 'float')][1]}" for name, a in columns]
    return f'Table["{row}", {", ".join(typed)}]'


def check(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    """Check that a symbolised strategy's maths, contract and code agree.

    Algorithm:
        1. Every argument names its symbol and its role, an input an input role and an
           output an output role; a dtype, a dim, a carrier and a table are known.
        2. Every symbol the equations colour is declared with that role, and every
           declared symbol with a role is coloured with it somewhere.
        3. Every ``where`` entry says what its symbol means. One with an ``index``
           stands for a family: ``\\mu_k`` with ``index: [k]`` is also ``\\mu_1``;
           so does an argument's ``element`` with an ``index``.
        4. The code agrees with the contract: a JAX and a Rust form for arrays, whose
           signatures name the inputs in order and (JAX) type them as the contract
           does, with any settings after them (keyword-only in JAX); a DuckDB and a
           Polars form for tables, naming every column. A form that does not fit the
           method is left out with its reason (``absent``).

    Returns:
        One line per problem; none for a strategy that names no symbol, unless its
        equations colour one anyway.
    """
    name = strategy["id"]
    equations = strategy.get("notations", {}).get("tex", [])
    found = [pair for tex in equations for pair in coloured(tex)]
    if not is_symbolised(strategy):
        if found:
            return [f"{name}: its equations colour symbols its contract does not name"]
        return []
    problems = _check_arguments(knowledge_base, strategy)
    symbols = declared(strategy)
    families = {
        _plain(entry["symbol"]): family(entry["symbol"], entry["index"])
        for entry in strategy.get("where", [])
        if entry.get("index") and entry.get("symbol")
    }
    # an argument's element may stand for a family too (x_t of a trajectory is x_0)
    families |= {
        _plain(argument["element"]): family(argument["element"], argument["index"])
        for _, _, argument in sided(strategy)
        if argument.get("index") and argument.get("element")
    }
    shown = set()
    for role, symbol in found:
        form = _known(symbols, families, symbol)
        if form is None:
            problems.append(f"{name}: colours {symbol} as {role}, declared nowhere")
        elif symbols[form] != role:
            problems.append(
                f"{name}: colours {symbol} as {role}, declared as {symbols[form]}"
            )
        else:
            shown.add((role, form))
    for _, argument_name, argument in sided(strategy):
        forms = {
            _plain(argument[key]) for key in ("symbol", "element") if key in argument
        }
        if not any((argument.get("role"), form) in shown for form in forms):
            problems.append(f"{name}: {argument_name} is coloured in no equation")
    for entry in strategy.get("where", []):
        if not entry.get("symbol") or not entry.get("means"):
            problems.append(f"{name}: a where entry needs a symbol and what it means")
        elif "\\" in entry["means"]:
            problems.append(
                f"{name}: say what {entry['symbol']} means in words, not TeX"
            )
        elif entry.get("role") not in (None, *ROLE_MACROS):
            problems.append(f"{name}: {entry['symbol']} has unknown role")
        elif (
            entry.get("role") and (entry["role"], _plain(entry["symbol"])) not in shown
        ):
            problems.append(f"{name}: {entry['symbol']} is coloured in no equation")
        elif not entry.get("role") and not any(
            _plain(entry["symbol"]) in _plain(tex)
            or (
                entry.get("index")
                and families[_plain(entry["symbol"])].search(_plain(tex))
            )
            for tex in equations
        ):
            problems.append(f"{name}: {entry['symbol']} is in no equation")
    problems += _check_code(knowledge_base, strategy)
    return problems


def check_carrier(knowledge_base: KnowledgeBase, carrier: Entry) -> list[str]:
    """A carrier names its annotation and maps only dims of the vocabulary.

    Examples:
        >>> kb = {"dim.obs": {"part": "dim"}}
        >>> check_carrier(kb, {"id": "carrier.c", "annotation": "C",
        ...                    "maps": {"obs": "row col", "pixel": "y x"}})
        ["carrier.c: maps 'pixel', not a dim of the vocabulary"]
    """
    name = carrier["id"]
    problems = [] if carrier.get("annotation") else [f"{name}: name its annotation"]
    for dim in carrier.get("maps", {}):
        if knowledge_base.get(f"dim.{dim}", {}).get("part") != "dim":
            problems.append(f"{name}: maps {dim!r}, not a dim of the vocabulary")
    return problems


def _check_arguments(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    """Roles, dtypes, dims, carriers and tables of a symbolised contract (step 1)."""
    name = strategy["id"]
    problems = []
    contract = strategy["contract"]
    sizes = strategy.get("sizes", {})
    for side, allowed in (("inputs", INPUT_ROLES), ("outputs", OUTPUT_ROLES)):
        for argument_name, argument in contract.get(side, {}).items():
            where = f"{name}: {argument_name}"
            if "symbol" not in argument:
                problems.append(f"{where} names no symbol")
            if argument.get("role") not in allowed:
                problems.append(f"{where}: role must be one of {', '.join(allowed)}")
            if argument.get("dtype", "float") not in DTYPES:
                problems.append(f"{where}: unknown dtype {argument['dtype']!r}")
            problems += _check_dims(knowledge_base, where, argument, sizes)
    for table, columns in tables(strategy).items():
        dims = {
            tuple(arguments(strategy)[column].get("dims", [])) for column in columns
        }
        if len(dims) != 1 or len(next(iter(dims))) != 1:
            problems.append(f"{name}: the columns of {table} share one row dim")
    return problems


def _check_dims(
    knowledge_base: KnowledgeBase, where: str, argument: Entry, sizes: dict[str, str]
) -> list[str]:
    """Each dim is left to the clause with a size symbol, or is a dim of the
    vocabulary; a carrier is known and holds each dim."""
    problems = []
    carrier = argument.get("carrier")
    maps = knowledge_base.get(f"carrier.{carrier}", {}).get("maps")
    if carrier is not None and maps is None:
        problems.append(f"{where}: unknown carrier {carrier!r}")
    dims = argument.get("dims", [])
    if argument.get("many") and not any(dim.startswith("{") for dim in dims):
        problems.append(f"{where}: many applies only to a dim the clause binds")
    for dim in dims:
        if dim.startswith("{"):
            if dim.strip("{}") not in sizes:
                problems.append(f"{where}: give {dim} a size symbol in sizes")
        elif knowledge_base.get(f"dim.{dim}", {}).get("part") != "dim":
            problems.append(f"{where}: dim {dim!r} is not in the vocabulary")
        if maps is not None and dim.startswith("{"):
            spatial = knowledge_base[f"carrier.{carrier}"].get("spatial")
            if not spatial:
                problems.append(f"{where}: carrier {carrier} has no spatial axes")
        elif maps is not None and dim not in maps:
            problems.append(f"{where}: carrier {carrier} holds no dim {dim!r}")
    return problems


def _check_code(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    """The code of a symbolised strategy agrees with its contract (step 4)."""
    name = strategy["id"]
    notations = strategy.get("notations", {})
    absent = strategy.get("absent", {})
    contract = strategy["contract"]
    inputs = list(contract.get("inputs", {}))
    problems = []
    for language, reason in absent.items():
        if knowledge_base.get(language, {}).get("part") != "notation":
            problems.append(f"{name}: absent {language!r} is not a notation")
        elif language in notations:
            problems.append(f"{name}: {language} is written and also said absent")
        elif not reason:
            problems.append(f"{name}: say why there is no {language} form")
    if tables(strategy):
        columns = [column for found in tables(strategy).values() for column in found]
        for language in ("duckdb", "polars"):
            code = notations.get(language)
            if code is None:
                if language not in absent:
                    problems.append(f"{name}: a table method is written in {language}")
                continue
            for column in columns:
                if not re.search(rf"\b{column}\b", code):
                    problems.append(f"{name}: its {language} form names no {column}")
        return problems
    for language in ("jax", "rust"):
        if language not in notations and language not in absent:
            problems.append(f"{name}: an array method is written in {language}")
    if "jax" in notations:
        problems += _check_jax(knowledge_base, name, notations["jax"], contract)
    if "rust" in notations:
        # the inputs first, in order; the settings may follow them
        found = rust_arguments(notations["rust"])
        if found[: len(inputs)] != inputs:
            problems.append(f"{name}: its rust form takes {found}, not {inputs}")
    return problems


def _check_jax(
    knowledge_base: KnowledgeBase, name: str, code: str, contract: Entry
) -> list[str]:
    """The first function of a JAX form takes the inputs in order, typed as the
    contract types them, and returns the outputs."""
    try:
        function = next(
            node
            for node in ast.walk(ast.parse(code))
            if isinstance(node, ast.FunctionDef)
        )
    except (SyntaxError, StopIteration):
        return [f"{name}: its jax form defines no function"]
    problems = []
    found = [argument.arg for argument in function.args.args]
    inputs = contract.get("inputs", {})
    if found != list(inputs):
        return [f"{name}: its jax form takes {found}, not {list(inputs)}"]
    for argument in function.args.args:
        expected = annotation(knowledge_base, inputs[argument.arg])
        given = _source(argument.annotation)
        if given != expected:
            problems.append(f"{name}: jax types {argument.arg} {given}, not {expected}")
    outputs = [
        annotation(knowledge_base, a) for a in contract.get("outputs", {}).values()
    ]
    expected = outputs[0] if len(outputs) == 1 else f"tuple[{', '.join(outputs)}]"
    given = _source(function.returns)
    if given != expected:
        problems.append(f"{name}: jax returns {given}, not {expected}")
    return problems


def _source(node: ast.expr | None) -> str:
    """An annotation as one line of source, with double quotes."""
    return "" if node is None else ast.unparse(node).replace("'", '"')


def rust_arguments(code: str) -> list[str]:
    """The argument names of the first function of a Rust form.

    Examples:
        >>> rust_arguments("fn r(a: f64, b: ArrayView1<f64>) -> f64 { a - b.sum() }")
        ['a', 'b']
        >>> rust_arguments("let x = 1;")
        []
    """
    match = re.search(r"fn\s+\w+\s*(?:<[^>]*>)?\s*\(([^)]*)\)", code)
    if match is None:
        return []
    return [
        part.split(":")[0].strip() for part in match.group(1).split(",") if ":" in part
    ]


# The order the roles are listed in: what comes in, what is held, what is made.
ROLE_ORDER = tuple(ROLE_MACROS)
_SETS = {
    "float": r"\mathbb{R}",
    "int": r"\mathbb{Z}",
    "complex": r"\mathbb{C}",
    "bool": r"\{0, 1\}",
}
# The order a strategy's code is shown in; any other notation follows.
CODE_ORDER = ("jax", "rust", "duckdb", "polars", "numpy")


def size_symbol(knowledge_base: KnowledgeBase, strategy: Entry, dim: str) -> str:
    """The size symbol of a dim: from the strategy's ``sizes`` for a dim the clause
    binds, else from the vocabulary.

    Examples:
        >>> kb = {"dim.channel": {"size": r"N_{\\mathcal{S}_y}"}}
        >>> size_symbol(kb, {"sizes": {"term": "Q"}}, "{term}")
        'Q'
        >>> size_symbol(kb, {}, "channel")
        'N_{\\\\mathcal{S}_y}'
    """
    if dim.startswith("{"):
        return strategy.get("sizes", {}).get(dim.strip("{}"), dim.strip("{}"))
    return knowledge_base.get(f"dim.{dim}", {}).get("size", dim)


def shape_tex(
    knowledge_base: KnowledgeBase, strategy: Entry, argument: Entry
) -> str | None:
    """The set an argument lives in, in TeX: its numbers raised to its sizes. None for
    a key or a time, whose values are not numbers.

    Examples:
        >>> kb = {"dim.cell": {"size": r"N_{\\Omega_x}"}, "dim.channel": {"size": "C"}}
        >>> shape_tex(kb, {}, {"dims": ["cell", "channel"]})
        '\\\\mathbb{R}^{N_{\\\\Omega_x} \\\\times C}'
        >>> shape_tex(kb, {}, {"dims": [], "dtype": "bool"})
        '\\\\{0, 1\\\\}'
        >>> shape_tex(kb, {}, {"dims": ["cell"], "dtype": "complex"})
        '\\\\mathbb{C}^{N_{\\\\Omega_x}}'
        >>> shape_tex(kb, {}, {"dims": ["cell"], "dtype": "any"}) is None
        True
    """
    base = _SETS.get(argument.get("dtype", "float"))
    if base is None:
        return None
    sizes = [size_symbol(knowledge_base, strategy, d) for d in argument.get("dims", [])]
    return f"{base}^{{{' \\times '.join(sizes)}}}" if sizes else base


def describe(knowledge_base: KnowledgeBase, strategy: Entry) -> Entry:
    """What a page shows of a symbolised strategy: its symbols by role, its contract
    as the code types it, and its code in order.

    Returns:
        ``rows``, one per symbol, contract arguments first within a role and symbols
        with no role last, each with its role, symbol, element, name, shape (TeX, or
        None) and units; ``contract``, one per argument or table, with its side, name,
        type, units and symbol; ``code``, the notation keys in the order to show them.

    Examples:
        >>> strategy = {"contract": {
        ...     "inputs": {"x": {"dims": [], "units": "m", "symbol": "x",
        ...                      "role": "input"}},
        ...     "outputs": {"y": {"dims": [], "units": "m", "symbol": "y",
        ...                       "role": "output"}}},
        ...     "where": [{"symbol": "a", "means": "a gain", "role": "parameter"}],
        ...     "notations": {"tex": [], "numpy": "y = a * x", "jax": "..."}}
        >>> found = describe({}, strategy)
        >>> [(row["role"], row["symbol"]) for row in found["rows"]]
        [('input', 'x'), ('parameter', 'a'), ('output', 'y')]
        >>> found["contract"][0]["type"], found["code"]
        ('Float[Array, ""]', ['jax', 'numpy'])
    """
    rows = []
    for _, name, argument in sided(strategy):
        rows.append(
            {
                "role": argument.get("role", ""),
                "symbol": argument.get("symbol", ""),
                "element": argument.get("element", ""),
                "name": name.replace("_", " "),
                "shape": shape_tex(knowledge_base, strategy, argument),
                "dims": [dim.strip("{}") for dim in argument.get("dims", [])],
                "units": argument.get("units", ""),
                "contract": True,
            }
        )
    for entry in strategy.get("where", []):
        rows.append(
            {
                "role": entry.get("role", ""),
                "symbol": entry["symbol"],
                "element": "",
                "name": entry["means"],
                "shape": entry.get("shape"),
                "dims": [],
                "units": entry.get("units", ""),
                "contract": False,
            }
        )
    order = {role: index for index, role in enumerate(ROLE_ORDER)}
    rows.sort(key=lambda row: (order.get(row["role"], len(order)), not row["contract"]))
    contract = []
    shown_tables = set()
    for side in ("inputs", "outputs"):
        for name, argument in strategy.get("contract", {}).get(side, {}).items():
            table = argument.get("table")
            if table is None:
                type_ = annotation(knowledge_base, argument)
                contract.append(
                    {
                        "side": side,
                        "name": name,
                        "type": type_,
                        "units": argument.get("units", ""),
                        "symbol": argument.get("symbol", ""),
                        "role": argument.get("role", ""),
                    }
                )
            elif table not in shown_tables:
                shown_tables.add(table)
                columns = tables(strategy)[table]
                contract.append(
                    {
                        "side": side,
                        "name": table,
                        "type": table_annotation(strategy, table),
                        "units": ", ".join(
                            f"{c}: {arguments(strategy)[c].get('units', '')}"
                            for c in columns
                        ),
                        "symbol": "",
                        "role": argument.get("role", ""),
                    }
                )
    keys = [key for key in strategy.get("notations", {}) if key != "tex"]
    code = [key for key in CODE_ORDER if key in keys]
    code += [key for key in keys if key not in code]
    return {"rows": rows, "contract": contract, "code": code}
