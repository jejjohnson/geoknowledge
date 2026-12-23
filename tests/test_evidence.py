"""Entries point at bench runs; the numbers are read from the bench's metrics files."""

from __future__ import annotations

import copy
import json
import subprocess
from pathlib import Path

import pytest

from geokb._src import entries, evidence, validate
from geokb._src.errors import EntryError


KNOWLEDGE = Path(__file__).resolve().parent.parent
ROOT = KNOWLEDGE / "kb"
EVIDENCE = KNOWLEDGE / "evidence"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_every_pointer_resolves(knowledge_base):
    assert evidence.check(knowledge_base, evidence.load(EVIDENCE)) == []


def test_no_entry_holds_a_bench_number(knowledge_base):
    # Decision 3: an entry says where it was exercised; the numbers stay in the file.
    allowed = {"scenario", "realism", "evidence", "sentence", "plan", "called"}
    extra = {
        holder["id"]: sorted(set(pointer) - allowed)
        for holder, pointer in evidence.pointers(knowledge_base)
        if set(pointer) - allowed
    }
    assert extra == {}
    for strategy in entries.by_part(knowledge_base, "strategy"):
        assert "measured_by" not in strategy, strategy["id"]
    for link in entries.by_part(knowledge_base, "implementation"):
        assert "ran" not in link, link["id"]


def test_every_copy_names_the_bench_commit_it_came_from():
    for name, found in evidence.load(EVIDENCE).items():
        source = found["source"]
        assert source["repo"] == "jejjohnson/geobench", name
        assert len(source["commit"]) == 40, name
        # geobench/<scenario>.json, or geobench/geostack/<scenario>.json; an earlier
        # run of a cost file, geobench/costs/history/<batch>/<commit>.json, names the
        # file it was and the commit it came from
        relative = name.removeprefix("geobench/")
        if "/history/" in relative:
            folder, _, rest = relative.partition("history/")
            batch, _, kept = rest.partition("/")
            assert source["commit"].startswith(kept.removesuffix(".json")), name
            relative = f"{folder}{batch}.json"
        folder = "" if relative.startswith("diagnostics/") else "kb/"
        assert source["path"] == f"results/metrics/{folder}{relative}"


def test_a_link_that_ran_must_point_at_its_run(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    del changed["plumax.ime_flux"]["exercised_in"]
    problems = validate.validate(changed)
    assert "plumax.ime_flux: a link that ran must point at the bench run" in problems


def test_a_pointer_must_cite_the_scenario_it_ran(knowledge_base):
    found = evidence.load(EVIDENCE)
    changed = copy.deepcopy(knowledge_base)
    (pointer,) = changed["kernellib.matern"]["exercised_in"]
    pointer["evidence"] = "geobench/geostack/basin_xch4_field_v1.json"
    assert evidence.check(changed, found) == [
        "kernellib.matern: exercised in gulf_stream_like_field_v1, "
        "its evidence is geobench/geostack/basin_xch4_field_v1.json"
    ]


def test_a_pointer_names_a_rung_of_realism(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["ime_flux"]["exercised_in"][0]["realism"] = "real"
    problems = evidence.check(changed, evidence.load(EVIDENCE))
    assert problems == ["ime_flux: realism 'real' is not a rung"]


def test_a_missing_file_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["ime_flux"]["exercised_in"][0]["evidence"] = "geobench/nowhere.json"
    problems = evidence.check(changed, evidence.load(EVIDENCE))
    assert problems == ["ime_flux: no evidence file geobench/nowhere.json"]


def test_a_run_with_a_variant_not_as_expected_is_reported(knowledge_base):
    found = copy.deepcopy(evidence.load(EVIDENCE))
    found["geobench/geostack/gulf_stream_like_field_v1.json"]["metrics"][
        "as_expected"
    ] -= 1
    problems = evidence.check(knowledge_base, found)
    assert "kernellib.matern: not every variant in " in problems[-1]


def test_a_file_without_the_plans_strategy_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["ime_flux"]["exercised_in"][0]["plan"][-1] = "cross_sectional_flux"
    changed["ime_flux"]["exercised_in"][0]["evidence"] = (
        "geobench/empty_and_leaking_scenes_v1.json"
    )
    changed["ime_flux"]["exercised_in"][0]["scenario"] = "empty_and_leaking_scenes_v1"
    problems = evidence.check(changed, evidence.load(EVIDENCE))
    assert problems == [
        "ime_flux: geobench/empty_and_leaking_scenes_v1.json "
        "holds no measurement of cross_sectional_flux"
    ]


def test_a_pointer_reads_the_numbers_from_its_file(knowledge_base):
    (pointer,) = knowledge_base["ime_flux"]["exercised_in"]
    numbers = evidence.reading(pointer, "ime_flux", evidence.load(EVIDENCE))
    assert numbers == {"relative_error": [-0.2057, -0.1344], "seeds": 8}
    assert evidence.reading(pointer, "ime_flux", {}) is None


def test_detection_numbers_come_from_the_curve_and_the_empty_scenes():
    metrics = {
        "measure.t.detection_rate.25": 0.11,
        "measure.t.detection_rate.30": 0.3,
        "measure.t.scenes": 100.0,
        "measure.t.false_alarm_rate": 0.01,
        "measure.t.false_alarm_scenes": 200.0,
    }
    assert evidence.found("t", metrics) == {
        "scenes": 100,
        "detection_rate": {25: 0.11, 30: 0.3},
        "false_alarms": "2 of 200 empty scenes",
    }
    assert evidence.summary(evidence.found("t", metrics)) == (
        "never sees 90% of sources in the measured range"
    )


def test_the_pilots_scores_are_read_for_the_method_and_its_rival(knowledge_base):
    # the ten-day forecast that beat its rival kept 70 % of the front's slope
    copies = evidence.load(EVIDENCE)
    pointer = knowledge_base["linear_inverse_model"]["exercised_in"][1]
    kept = evidence.reading(pointer, "linear_inverse_model", copies)
    assert kept["sharpness_ratio"]["baseline"] == 0.7019
    assert kept["of_the_rival"]["baseline"] == 0.9996
    (pointer,) = knowledge_base["front_displacement"]["exercised_in"]
    line = evidence.summary(evidence.reading(pointer, "front_displacement", copies))
    assert line.startswith("front off by 22 km, its rival 0 km (baseline)")
    # a file without the score, or without the rule, says nothing of it
    assert evidence.found("sharpness_ratio", {"measure.f.skill.baseline": 1.0}) == {}
    assert evidence.found("gain_beyond_spread", {}) == {}


def test_the_margins_luck_is_that_of_a_t_test_over_four_years(knowledge_base):
    # the mean over the spread of four gains is t₃ / 2, and P(t₃ > 2) = 0.0697
    (pointer,) = knowledge_base["gain_beyond_spread"]["exercised_in"]
    numbers = evidence.reading(pointer, "gain_beyond_spread", evidence.load(EVIDENCE))
    # 1000 trials: a standard error of 0.008
    assert numbers["a_copy_passes"] == pytest.approx(0.0697, abs=0.016)
    assert numbers["the_better_answer_passes"] == 1.0


def _git(folder: Path, *arguments: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(folder), *arguments], capture_output=True, text=True
    )
    return done.stdout.strip()


def test_only_committed_metrics_are_copied(tmp_path):
    bench = tmp_path / "geobench"
    metrics = bench / "results" / "metrics" / "kb"
    metrics.mkdir(parents=True)
    (metrics / "s.json").write_text(json.dumps({"variants": 1.0}))
    (metrics / "geostack").mkdir()
    (metrics / "geostack" / "s.json").write_text(json.dumps({"variants": 3.0}))
    diagnostics = metrics.parent / "diagnostics"
    diagnostics.mkdir()
    (diagnostics / "s.json").write_text(json.dumps({"sharpness": 0.7}))
    _git(bench, "init", "-q")
    _git(bench, "-c", "user.name=t", "-c", "user.email=t@t", "add", ".")
    _git(bench, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "m")
    nested, copy, scored = evidence.copy_metrics(bench, tmp_path / "out")
    # the scores of saved predictions stay apart from the run of the same name
    assert scored == tmp_path / "out" / "diagnostics" / "s.json"
    assert json.loads(scored.read_text())["metrics"] == {"sharpness": 0.7}
    # a run of another backend keeps its folder
    assert nested == tmp_path / "out" / "geostack" / "s.json"
    assert json.loads(nested.read_text())["source"]["path"].endswith("geostack/s.json")
    written = json.loads(copy.read_text())
    assert written["source"]["commit"] == _git(bench, "rev-parse", "HEAD")
    assert written["metrics"] == {"variants": 1.0}
    # a file changed since the commit names no commit that holds it
    (metrics / "s.json").write_text(json.dumps({"variants": 2.0}))
    with pytest.raises(EntryError, match="differs from the commit"):
        evidence.copy_metrics(bench, tmp_path / "out")


def test_a_read_sensitivity_is_what_the_file_gives(knowledge_base):
    # the smallest source rate found in nine scenes of ten, recomputed from the copy
    copies = evidence.load(EVIDENCE)
    metrics = copies["geobench/empty_and_leaking_scenes_v1.json"]["metrics"]
    for test in ("connected_excess_test", "peak_exceedance_test"):
        stated = float(knowledge_base[test]["costs"]["sensitivity"]["expr"])
        assert stated == evidence.smallest_detected(metrics, test, 0.9)


def test_a_typed_read_number_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["peak_exceedance_test"]["costs"]["sensitivity"]["expr"] = "40"
    problems = evidence.check(changed, evidence.load(EVIDENCE))
    assert problems == [
        "peak_exceedance_test: read sensitivity: states 40 but the file gives 60.0"
    ]
