"""The practice problems: their tags, and the course page written from them."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, practice


ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "docs/courses/course_problem_bank.md"
COURSE = ROOT / "docs/courses/course_maths.md"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


@pytest.fixture(scope="module")
def problems() -> list[entries.Entry]:
    return practice.load(ROOT / "kb")


@pytest.fixture
def tides(problems) -> entries.Entry:
    """One ocean problem, to be broken in one way per test."""
    wanted = "oceanography_tidal_constituents"
    return dict(next(p for p in problems if p["id"] == wanted))


def test_every_problem_has_valid_tags(knowledge_base, problems):
    assert practice.check(knowledge_base, problems) == []


def test_the_page_on_disk_is_current(problems):
    text = BANK.read_text(encoding="utf-8")
    titles = practice.modules(COURSE.read_text(encoding="utf-8"))
    current = practice.page(text, problems, titles)
    assert text == current, "run python -m geokb practice"


def test_the_page_says_how_many_problems_it_holds(problems):
    text = BANK.read_text(encoding="utf-8")
    assert text.count(f"The bank holds {len(problems)} problems") == 2


def test_a_core_problem_reads_the_same_in_its_course(problems):
    course = COURSE.read_text(encoding="utf-8")
    core = [problem for problem in problems if problem["difficulty"] == "core"]
    assert core
    for problem in core:
        _, found, after = course.partition(f":label: {problem['solved_in']}\n")
        assert found, problem["id"]
        exercise = after.partition("\n::::")[0]
        assert problem["text"] in exercise, problem["id"]
        assert f"{{solution}} {problem['solved_in']}\n" in course, problem["id"]


def test_a_problem_belongs_to_the_folder_above_practice(tides, problems):
    assert entries.home(tides) == ("earth", "ocean")
    shared = next(p for p in problems if p.get("within") == "atmosphere")
    assert entries.home(shared) == ("earth", None)


@pytest.mark.parametrize(
    ("change", "complaint"),
    [
        ({"difficulty": "easy"}, "unknown difficulty 'easy'"),
        ({"subfield": "Sea"}, "unknown subfield 'Sea'"),
        ({"text": ""}, "no text"),
        ({"rules": []}, "no rules"),
        ({"id": "tides"}, "its id is 'tides'"),
        ({"level": "core"}, "unknown tag 'level'"),
        ({"sources": "Yang (2009)"}, "not a list of published works"),
        ({"sources": []}, "not a list of published works"),
        ({"rules": ["rule.magic"]}, "which is no rule"),
        ({"rules": ["rule.behaviour"]}, "not a rule its application obeys"),
        ({"practises": ["periodogramme"]}, "which is no strategy"),
        ({"practises": ["ime_flux"]}, "which it may not build on"),
        ({"leads_to": ["periodogram"]}, "which is no sentence"),
        ({"leads_to": ["how_many_ill_next_week"]}, "a sentence of another system"),
    ],
)
def test_a_wrong_tag_is_reported(knowledge_base, tides, change, complaint):
    found = practice.check(knowledge_base, [{**tides, **change}])
    assert len(found) == 1
    assert complaint in found[0]


@pytest.mark.parametrize(
    ("change", "complaint"),
    [
        ({"practises": ["ime_flux"]}, "which it may not build on"),
        ({"leads_to": ["how_many_ill_next_week"]}, "a sentence of another system"),
    ],
)
def test_a_universal_problem_names_nothing_of_a_system(
    knowledge_base, tides, change, complaint
):
    filed = {"layer": "general", "_file": f"general/practice/{tides['id']}.md"}
    universal = {**tides, "practises": [], "leads_to": [], **filed}
    assert practice.check(knowledge_base, [universal]) == []
    found = practice.check(knowledge_base, [{**universal, **change}])
    assert len(found) == 1
    assert complaint in found[0]


def test_a_problem_from_a_book_says_so_on_the_page(knowledge_base, tides):
    book = "Yang (2009), Introductory Mathematics for Earth Scientists, §8.4"
    taken = {**tides, "sources": [book]}
    assert practice.check(knowledge_base, [taken]) == []
    marks = "% practice: grid, x\n% practice: end\n% practice: list, x\n% practice: end"
    titles = {9: "Cyclicity and Climate"}
    assert f"*After {book}.*" in practice.page(marks, [taken], titles)
    assert "*After" not in practice.page(marks, [tides], titles)


def test_two_problems_cannot_share_an_id(knowledge_base, tides):
    found = practice.check(knowledge_base, [tides, tides])
    assert len(found) == 2


def test_two_problems_cannot_share_a_place(tides):
    twice = [tides, {**tides, "id": "again"}]
    with pytest.raises(practice.EntryError, match="is taken"):
        practice.page("", twice, {9: "Cyclicity and Climate"})


def test_a_page_without_its_marks_is_refused(tides):
    with pytest.raises(practice.EntryError, match="0 parts"):
        practice.page("no marks", [tides], {9: "Cyclicity and Climate"})


def test_a_file_without_tags_is_refused(tmp_path):
    folder = tmp_path / "domain/earth/practice"
    folder.mkdir(parents=True)
    (folder / "bare.md").write_text("Only words.\n", encoding="utf-8")
    with pytest.raises(practice.EntryError, match="no tags"):
        practice.load(tmp_path)


def test_the_page_names_what_a_problem_practises(problems):
    """A reader of the Problem Bank sees the method and the question behind it."""
    titles = {14: "Partial Differential Equations"}
    piles = next(p for p in problems if p["id"] == "permafrost_ground_temperature")
    page = practice.page(
        "% practice: grid, x\n% practice: end\n% practice: list, x\n% practice: end\n",
        [{**piles, "courses": [{"name": "maths", "chapter": 14, "place": 1}]}],
        titles,
    )
    assert "Practises `yearly_wave_in_the_ground`." in page


def test_the_page_names_the_question_a_problem_leads_to(tides):
    """A problem with a stored question points at it by name."""
    titles = {9: "Cyclicity and Climate"}
    marks = (
        "% practice: grid, x\n% practice: end\n% practice: list, x\n% practice: end\n"
    )
    page = practice.page(
        marks, [{**tides, "leads_to": ["what_the_tide_will_do"]}], titles
    )
    assert "Leads to `what_the_tide_will_do`." in page


def test_a_problem_with_no_links_says_nothing_of_them(tides):
    bare = {k: v for k, v in tides.items() if k not in ("practises", "leads_to")}
    assert practice._links(bare) == ""


def test_a_problem_is_not_tagged_with_a_rival_of_the_method_it_names(problems):
    """A problem whose words name one method cannot practise a rival of it.

    The keys are what a problem's own words say; the values are the method that
    cannot then be what it practises (a t statistic from a mean and a spread is
    not a bootstrap, which needs the observations themselves).
    """
    rivals = {
        "Newton-Raphson": "bisection",
        "bisection": "gauss_newton_update",
        r"\bar{x} - \mu_0": "bootstrap_interval",
        "Gutenberg-Richter": "gpd_poisson_return_period",
        "mean and its standard error": "ordinary_least_squares",
    }
    for problem in problems:
        for named, rival in rivals.items():
            if named in problem["text"]:
                assert rival not in problem.get("practises", []), problem["id"]
