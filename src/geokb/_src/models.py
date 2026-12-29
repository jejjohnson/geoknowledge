"""What a model assumes, seen twice. From the physics: what it keeps, how it is carved
up, how its processes work and where its doubt sits. From the data: what one sample is
and what it depends on."""

from __future__ import annotations

from geokb._src.entries import Entry, KnowledgeBase


# The part of a model's description that fills the slots of each level, and whether a
# model has several of them (it may keep two things, and run many processes).
LEVELS = {
    "keeps": ("model_conservation", True),
    "architecture": ("model_architecture", False),
    "processes": ("model_process_law", True),
    "uncertainty": ("model_uncertainty", True),
}
# A slot nobody has thought about yet says so, and is never left out.
UNDECIDED = "undecided"
# How sure the model is of the form of a process: a law, a measured curve, a habit.
GRADES = ("A", "B", "C")
# What each sample already covers, so that samples are not grouped along it.
COVERS = {
    "a_series": ("by_season",),
    "a_map": ("by_place",),
    "a_cube": ("by_place", "by_season"),
}
# What a well-mixed box cannot do: it has no inside to move things through.
NEEDS_AN_INSIDE = ("transport", "diffusion")


def steps(level: Entry) -> list[str]:
    """The words a place on a level may name: its ladder, or the banks of its slots.

    Examples:
        >>> steps({"ladder": ["point", "laplace"]})
        ['point', 'laplace']
        >>> steps({"slots": {"space": {"bank": ["one_box"]},
        ...                  "time": {"bank": ["steady"]}}})
        ['one_box', 'steady']
    """
    if "slots" in level:
        return [word for slot in level["slots"].values() for word in slot["bank"]]
    return level.get("ladder", [])


def check_slots(level: Entry) -> list[str]:
    """Every slot of a level asks something and has a bank, and no word is in two slots,
    in the view from the physics and in the one from the data.

    Examples:
        >>> check_slots({"id": "x", "slots": {"a": {"asks": "?", "bank": ["w", "w"]},
        ...                                   "b": {"bank": ["v"]}}})
        ['x: slot b needs a question and a bank', "x: the banks repeat 'w'"]
    """
    name = level["id"]
    slots = level["slots"] | level.get("seen_from_data", {})
    found = [
        f"{name}: slot {slot} needs a question and a bank"
        for slot, said in slots.items()
        if not said.get("asks") or not said.get("bank")
    ]
    words = [w for said in slots.values() for w in said.get("bank", [])]
    repeated = sorted({word for word in words if words.count(word) > 1})
    return found + [f"{name}: the banks repeat {word!r}" for word in repeated]


def check(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    """Check what a strategy says it assumes as a model.

    Every slot holds a word of its bank or ``undecided``. The model names the card it
    answers, and every flow of that card is one of its processes or is left out on
    purpose (``leaves_out``). A process with no stored law is a habit, grade C.

    A model that knows no physics names no card and is described from the data alone
    (``data``). Where both views are given, they may not contradict each other.

    Which rules the laws may come from is checked with every other reference of the
    strategy (``validate``).

    Returns:
        One line per problem found, as ``validate`` gives.
    """
    name, model = strategy["id"], strategy["model"]
    seen = _check_data(knowledge_base, name, model["data"]) if "data" in model else []
    if "card" not in model:
        physics = [part for part in LEVELS if part in model]
        if physics or "data" not in model:
            return [f"{name}: a model with no card is described by its data alone"]
        return seen
    card = knowledge_base.get(model["card"] or "", {})
    if card.get("part") != "card":
        return [f"{name}: its model answers {model.get('card')!r}, which is not a card"]

    found = seen
    for part, (level, several) in LEVELS.items():
        said = model.get(part)
        if not said:
            found.append(f"{name}: its model does not say {part!r}")
            continue
        slots = knowledge_base[level]["slots"]
        for one in said if several else [said]:
            found += _check_filled(f"{name}: {part}", slots, one)
    if found:
        return found
    return (
        _check_processes(knowledge_base, name, model, card)
        + _check_sense(name, model)
        + _check_views(name, model)
    )


def data_slots(knowledge_base: KnowledgeBase) -> dict[str, Entry]:
    """The slots of the view from the data, gathered from the levels they sit on."""
    return {
        slot: told
        for level, _ in LEVELS.values()
        for slot, told in knowledge_base[level].get("seen_from_data", {}).items()
    }


def _check_data(knowledge_base: KnowledgeBase, name: str, data: Entry) -> list[str]:
    """Every slot of the view from the data holds a word of its bank."""
    found = []
    slots = data_slots(knowledge_base)
    for slot in data:
        if slot not in slots:
            found.append(f"{name}: data has no slot {slot!r}")
    given = data.get("given")
    if not isinstance(given, list) or not given:
        return [*found, f"{name}: data lists nothing under 'given'"]
    if "nothing_given" in given:
        # what follows nothing does not follow it in any way
        slots = {slot: told for slot, told in slots.items() if slot != "joined"}
        if len(given) > 1:
            found.append(f"{name}: data is given nothing and something")
        if "joined" in data:
            found.append(f"{name}: data follows nothing, and says how")
    for word in given:
        found += _check_filled(
            f"{name}: data", {"given": slots["given"]}, {"given": word}
        )
    others = {slot: told for slot, told in slots.items() if slot != "given"}
    found += _check_filled(f"{name}: data", others, data)
    if data.get("grouped_by") in COVERS.get(data.get("sample", ""), ()):
        found.append(
            f"{name}: groups {data['grouped_by']} samples that each cover it already"
        )
    return found


def _check_views(name: str, model: Entry) -> list[str]:
    """What the physics and the data say against each other."""
    data = model.get("data")
    if data is None:
        return []
    found = []
    doubts = {doubt["sits_in"] for doubt in model["uncertainty"]}
    memory = data["memory"]
    if model["architecture"]["time"] == "steady":
        if memory not in ("no_past", UNDECIDED):
            found.append(f"{name}: steady, but it remembers")
    elif memory == "no_past" and doubts & {"the_start", "the_step"}:
        found.append(f"{name}: no memory, but doubt in the start or the step")
    if data["hidden"] == "a_noisy_truth" and doubts == {"nowhere"}:
        found.append(f"{name}: a truth behind the noise, but no doubt anywhere")
    if data["hidden"] == "nothing_hidden" and "the_observation" in doubts:
        found.append(f"{name}: doubts the observation, but hides nothing behind it")
    if model["architecture"]["edge"] == "values_given" and data["given"] == [
        "nothing_given"
    ]:
        found.append(f"{name}: values given at the edge, but the data follow nothing")
    return found


def read_across(model: Entry) -> dict[str, str]:
    """What one view of a model already says about an undecided slot of the other.

    These words are shown to a reader and never written into the entry.

    Examples:
        >>> read_across({"card": "card.x", "data": {"memory": "undecided"},
        ...              "architecture": {"time": "steady", "edge": "closed"},
        ...              "processes": [],
        ...              "uncertainty": [{"sits_in": "the_observation"}]})
        {'memory': 'no_past', 'hidden': 'a_noisy_truth'}
        >>> read_across({"data": {"hidden": "a_noisy_truth", "family": "heavy_tailed"}})
        {'sits_in': 'the_observation', 'shape': 'tail_or_bound'}
    """
    data = model.get("data", {})
    if "card" not in model:
        said = {}
        if data.get("hidden") == "a_noisy_truth":
            said["sits_in"] = "the_observation"
        if data.get("family") == "heavy_tailed":
            said["shape"] = "tail_or_bound"
        return said

    said = {}
    time = model["architecture"]["time"]
    doubts = {doubt["sits_in"] for doubt in model["uncertainty"]}
    if time == "steady":
        said["memory"] = "no_past"
    elif time == "at_steps" and not any(
        process["reads"] in ("the_past", UNDECIDED) for process in model["processes"]
    ):
        said["memory"] = "one_step"
    if model["architecture"]["edge"] == "values_given" or any(
        process["process"] == "input" for process in model["processes"]
    ):
        said["given"] = "another_variable"
    if "the_observation" in doubts:
        said["hidden"] = "a_noisy_truth"
    said = {
        slot: word
        for slot, word in said.items()
        if data.get(slot, UNDECIDED) in (UNDECIDED, [UNDECIDED])
    }
    if time != "steady" and UNDECIDED not in doubts:
        # not a slot of its own: where the doubt sits already answers it
        said["each step"] = "with an error" if "the_step" in doubts else "exact"
    return said


def _check_filled(where: str, slots: Entry, said: Entry) -> list[str]:
    """Every slot is filled, with a word of its bank or ``undecided``."""
    found = []
    for slot, told in slots.items():
        # doubt that sits nowhere has no shape
        if slot == "shape" and said.get("sits_in") == "nowhere":
            continue
        word = said.get(slot)
        if word is None:
            found.append(f"{where} does not fill {slot!r}; say {UNDECIDED} if so")
        elif word != UNDECIDED and word not in told["bank"]:
            found.append(
                f"{where} fills {slot!r} with {word!r}, not a word of its bank"
            )
    return found


def _check_processes(
    knowledge_base: KnowledgeBase, name: str, model: Entry, card: Entry
) -> list[str]:
    """The processes and what is left out cover the flows of the card, once each way."""
    found = []
    left_out = model.get("leaves_out", [])
    run = [process.get("flow") for process in model["processes"]]
    for flow in dict.fromkeys([*run, *left_out]):
        if flow not in card["rates"]:
            found.append(f"{name}: {flow!r} is not a flow of {card['id']}")
        elif flow in run and flow in left_out:
            found.append(f"{name}: {flow} is both a process and left out")
    for flow in card["rates"]:
        if flow not in run and flow not in left_out:
            found.append(f"{name}: neither runs nor leaves out {flow} of {card['id']}")
    for process in model["processes"]:
        grade, flow = process.get("grade"), process.get("flow")
        if grade not in GRADES:
            found.append(f"{name}: {flow} has grade {grade!r}, not A, B or C")
        elif grade != "C" and not process.get("law"):
            found.append(f"{name}: {flow} names no law, so its grade is C")
        law = process.get("law")
        if law and knowledge_base.get(law, {}).get("part") != "principle":
            found.append(f"{name}: {flow} names {law!r} as its law, which is not one")
    return found


def _check_sense(name: str, model: Entry) -> list[str]:
    """The pairs of words that contradict each other."""
    found = []
    held = model["architecture"]
    kinds = {process["process"] for process in model["processes"]}
    if held["space"] == "one_box":
        found += [
            f"{name}: {kind} inside one box, which has no inside"
            for kind in NEEDS_AN_INSIDE
            if kind in kinds
        ]
    doubts = [doubt["sits_in"] for doubt in model["uncertainty"]]
    if held["time"] == "steady" and "the_step" in doubts:
        found.append(f"{name}: a steady model has no step to doubt")
    if "nowhere" in doubts and len(doubts) > 1:
        found.append(f"{name}: its doubt sits nowhere and somewhere")
    return found


def filled(model: Entry) -> dict[str, str]:
    """A model as one line per slot, so that two can be laid side by side.

    A process is told apart by the flow it stands for (and by what it does, where a flow
    has several), and a doubt by where it sits. A field left empty says nothing.

    Examples:
        >>> said = filled({"keeps": [{"kept": "people", "as": "budget"}],
        ...                "architecture": {"space": "one_box"},
        ...                "processes": [{"flow": "infection", "process": "meeting"}],
        ...                "uncertainty": [{"sits_in": "the_start",
        ...                                 "shape": "one_width"}]})
        >>> for line in said.items():
        ...     print(*line, sep=" = ")
        people kept: as = budget
        space = one_box
        infection: process = meeting
        doubt in the_start = one_width
    """
    lines = {}
    for one in model.get("keeps", []):
        lines |= {f"{one['kept']} kept: {k}": v for k, v in one.items() if k != "kept"}
    lines |= model.get("architecture", {})
    if model.get("leaves_out"):
        lines["leaves out"] = ", ".join(sorted(model["leaves_out"]))
    processes = model.get("processes", [])
    flows = [one["flow"] for one in processes]
    for one in processes:
        many = flows.count(one["flow"]) > 1
        label = f"{one['flow']} ({one['process']})" if many else one["flow"]
        lines |= {f"{label}: {k}": v for k, v in one.items() if v and k != "flow"}
    for one in model.get("uncertainty", []):
        lines[f"doubt in {one['sits_in']}"] = one.get("shape") or "yes"
    for slot, word in model.get("data", {}).items():
        said = ", ".join(sorted(word)) if isinstance(word, list) else word
        lines[f"data: {slot}"] = said
    return lines


def differences(first: Entry, second: Entry) -> list[tuple[str, str, str]]:
    """The slots in which two models of one card differ, with what each says there.

    Examples:
        >>> box = {"keeps": [], "architecture": {"space": "one_box"}, "processes": [],
        ...        "uncertainty": []}
        >>> differences(box, {**box, "architecture": {"space": "layers"}})
        [('space', 'one_box', 'layers')]
        >>> differences(box, box)
        []
    """
    one, two = filled(first), filled(second)
    return [
        (slot, one.get(slot, "-"), two.get(slot, "-"))
        for slot in dict.fromkeys([*one, *two])
        if one.get(slot) != two.get(slot)
    ]
