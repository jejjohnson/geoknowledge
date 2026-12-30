"""The methods written for the practice problems give the answers the problems expect.

Each test runs the method's own array form, as its entry stores it, on the numbers of
the problem that practises it, so a wrong exponent or a lost factor of two shows here.
"""

from pathlib import Path

import numpy as np
import pytest
import scipy

from geokb._src import entries


ROOT = Path(__file__).resolve().parents[1]
YEAR = 365.25 * 86400.0
GRAVITY = 9.80665


@pytest.fixture(scope="module")
def run():
    """A function that runs the stored array form of a method on named numbers."""
    knowledge = entries.load(ROOT / "kb")

    def _run(method, *outputs, **given):
        entry = knowledge[method]
        forms = entry["notations"]
        code = forms.get("numpy") or forms["scipy"]
        names = {"np": np, "scipy": scipy, **(entry.get("settings") or {}), **given}
        exec(code, names)
        wanted = outputs or tuple(entry["contract"]["outputs"])
        found = [names[name] for name in wanted]
        return found[0] if len(found) == 1 else found

    return _run


# Method, what it is given, what the problem expects, and how closely it says so.
ANSWERS = [
    # a 1 cm bubble in basalt and in rhyolite, and a 0.02 mm cloud drop
    (
        "stokes_settling_speed",
        {"density_difference": 2700.0, "diameter": 0.01, "viscosity": 100.0},
        1.47e-3,
        0.01,
    ),
    (
        "stokes_settling_speed",
        {"density_difference": 998.8, "diameter": 2e-5, "viscosity": 1.8e-5},
        0.0121,
        0.01,
    ),
    # a 5 cm hailstone: the square law alone, √(4 g Δρ d / 3 C ρ_a)
    (
        "fall_speed_with_both_drags",
        {
            "density_difference": 898.8,
            "diameter": 0.05,
            "viscosity": 1.8e-5,
            "fluid_density": 1.2,
        },
        np.sqrt(4.0 * GRAVITY * 898.8 * 0.05 / (3.0 * 0.5 * 1.2)),
        0.01,
    ),
    # sand, silt and clay
    ("capillary_rise", {"radius": 1e-4}, 0.149, 0.01),
    ("capillary_rise", {"radius": 5e-6}, 2.98, 0.01),
    ("capillary_rise", {"radius": 5e-7}, 29.8, 0.01),
    # 100 km down in a plate 100 million years old
    (
        "cooling_half_space",
        {"depth": np.array([0.0, 1e5]), "age": 1e8 * YEAR},
        [273.0, 273.0 + 1300.0 * 0.7918],
        0.01,
    ),
    # a dyke 2 m wide has lost half the heat of its middle after 13 days
    (
        "cooling_slab",
        {"distance": np.array([0.0]), "half_width": 1.0, "time": 12.72 * 86400.0},
        [0.5],
        0.01,
    ),
    # Kelvin's Earth
    (
        "age_from_a_surface_gradient",
        {"gradient": 0.0365, "starting_excess": 3870.0},
        96.1e6 * YEAR,
        0.01,
    ),
    # half the free sag at 359 km
    (
        "sag_of_a_plate_under_ridges",
        {"wavelength": 359e3, "rigidity": 2.4e23, "density_contrast": 2300.0},
        0.5,
        0.01,
    ),
    # a kilometre of rock of 2,670 kg/m³ pulls by 112 mGal
    ("gravity_of_a_slab", {"thickness": 1000.0, "density": 2670.0}, 1.1197e-3, 0.001),
    # half the air is below 5.07 km at 250 K; Everest keeps 30 %
    (
        "pressure_in_still_air",
        {"height": np.array([5072.0, 8849.0]), "air_temperature": 250.0},
        [50662.5, 0.2984 * 101325.0],
        0.002,
    ),
    # 10 km of water of one density, the surface included
    (
        "pressure_down_a_column",
        {"depth": np.array([0.0, 1e4]), "density": np.array([1030.0, 1030.0])},
        [101325.0, 101325.0 + 1030.0 * GRAVITY * 1e4],
        1e-9,
    ),
    # nitrogen by day on the Moon, and hydrogen at the top of the air
    (
        "thermal_over_escape_speed",
        {
            "planet_mass": 7.342e22,
            "planet_radius": 1.7374e6,
            "gas_temperature": 390.0,
            "molar_mass": 0.028,
        },
        0.248,
        0.01,
    ),
    (
        "thermal_over_escape_speed",
        {
            "planet_mass": 5.972e24,
            "planet_radius": 6.371e6,
            "gas_temperature": 1000.0,
            "molar_mass": 0.002,
        },
        0.316,
        0.01,
    ),
    # a uniform ball
    (
        "inertia_of_nested_shells",
        {"radius": np.array([0.0, 2.0, 5.0]), "shell_density": np.array([3.0, 3.0])},
        0.4,
        1e-9,
    ),
    # 1 Hz and 10 Hz over 100 km at 6 km/s with Q = 200
    (
        "wave_left_after_a_path",
        {
            "frequency": np.array([1.0, 10.0]),
            "distance": 1e5,
            "wave_speed": 6000.0,
            "quality_factor": 200.0,
        },
        [0.7697, 0.0730],
        0.01,
    ),
    # basalt in a crack 1 m wide
    (
        "mean_speed_in_a_crack",
        {"density_deficit": 300.0, "width": 1.0, "viscosity": 100.0},
        2.45,
        0.01,
    ),
    # a stone that breaks at the reference stress in the reference volume
    (
        "chance_the_worst_flaw_breaks",
        {
            "stress": 2.0,
            "volume": 8.0,
            "reference_stress": 1.0,
            "reference_volume": 1.0,
        },
        1.0,
        1e-9,
    ),
    (
        "chance_the_worst_flaw_breaks",
        {
            "stress": 1.0,
            "volume": 1.0,
            "reference_stress": 1.0,
            "reference_volume": 1.0,
        },
        1.0 - np.exp(-1.0),
        1e-9,
    ),
    # at rest the building follows the ground; in step it swings 1 / 2ζ as far
    (
        "shaking_amplified_by_resonance",
        {
            "shaking_frequency": np.array([0.0, 0.5]),
            "natural_frequency": 0.5,
            "damping_ratio": 0.05,
        },
        [1.0, 10.0],
        1e-9,
    ),
    # a tsunami 200 km long over 4 km of water
    (
        "speed_of_a_surface_wave",
        {"wavelength": 2e5, "water_depth": 4000.0},
        np.sqrt(GRAVITY * 4000.0),
        0.01,
    ),
    # deep water leaves a swell alone; in the shallows it grows as √(1 / 2kh)
    (
        "growth_of_a_shoaling_wave",
        {"local_wavelength": 100.0, "water_depth": 1000.0},
        1.0,
        1e-9,
    ),
    # a quarter turn about the vertical takes east to north
    (
        "quaternion_rotation",
        {
            "axis": np.array([0.0, 0.0, 2.0]),
            "angle": np.pi / 2.0,
            "vector": np.array([1.0, 0.0, 3.0]),
        },
        [0.0, 1.0, 3.0],
        1e-9,
    ),
    # a vent every 8 hours, seen once a day, looks as if it never changed
    (
        "frequency_seen_when_sampled",
        {"true_frequency": 3.0, "sampling_interval": 1.0},
        0.0,
        1e-9,
    ),
    # delays of 9, 12.5 and 6.25 s at 8 km/s
    (
        "position_from_distances",
        {
            "station": np.array([[0.0, 0.0], [120.0, 0.0], [0.0, 90.0]]),
            "distance": np.hypot([43.2, -76.8, 43.2], [57.6, 57.6, -32.4]),
        },
        [43.2, 57.6],
        1e-9,
    ),
    ("tries_until_almost_sure", {"chance": 0.3, "confidence": 0.95}, 9.0, 1e-9),
    # the mountain that wears down at 46, not 50
    (
        "one_sample_t_statistic",
        {
            "sample_mean": 46.0,
            "sample_spread": 6.0,
            "sample_count": 9.0,
            "claimed_value": 50.0,
        },
        -2.0,
        1e-9,
    ),
    ("chance_in_a_window", {"window": 30.0, "mean_interval": 150.0}, 0.1813, 0.001),
    # two equal trains in step, and half a beat later
    (
        "envelope_of_added_waves",
        {
            "amplitude": np.array([1.0, 1.0]),
            "frequency": np.array([0.10, 0.11]),
            "phase": np.zeros(2),
            "time": np.array([0.0, 50.0]),
        },
        [2.0, 0.0],
        1e-9,
    ),
    ("doubling_time", {"growth_share": 0.022}, 31.85, 0.001),
    # new floor, and floor of 100 million years if it never stopped sinking (the real
    # one, at 5.5 km, has)
    (
        "seafloor_depth_from_age",
        {"age": np.array([0.0, 1e8 * YEAR])},
        [2500.0, 6090.0],
        0.01,
    ),
    # a canyon with R = 1 m, a slope of 1 % and n = 0.05
    (
        "mannings_equation",
        {"hydraulic_radius": 1.0, "slope": 0.01, "roughness": 0.05},
        2.0,
        1e-9,
    ),
    # Greenland, 500 km from its edge
    (
        "ice_sheet_profile",
        {"distance_from_edge": np.array([0.0, 5e5])},
        [0.0, 3335.0],
        0.01,
    ),
    # crust of 6 km/s over mantle of 8 km/s, crossing at 170 km
    (
        "layer_depth_from_a_crossover",
        {"crossover_distance": 170.0, "upper_speed": 6.0, "lower_speed": 8.0},
        32.1,
        0.01,
    ),
    # ten magnitude 4 a decade: a magnitude 7 every thousand years
    (
        "rate_of_larger_quakes",
        {"known_rate": 1.0, "known_magnitude": 4.0, "magnitude": 7.0},
        1e-3,
        1e-9,
    ),
    # magnitude 7 is 4.0e19 N m
    ("moment_from_magnitude", {"moment_magnitude": 7.0}, 3.98e19, 0.01),
    (
        "stiffness_from_a_fold",
        {"fold_wavelength": 20.0, "bed_thickness": 1.0},
        194,
        0.01,
    ),
    # 1 cm a year with 4,000 years to go, now and one relaxation time later
    (
        "uplift_still_to_come",
        {
            "uplift_rate": 0.01,
            "relaxation_time": 4000.0,
            "wait": np.array([0.0, 4000.0]),
        },
        [40.0, 40.0 / np.e],
        1e-9,
    ),
    # the first and the second 1,000 ohm m of a Wenner spread: K = 2π a
    (
        "apparent_resistivity",
        {
            "voltage": 0.5,
            "current": 2.0,
            "separation": np.array([10.0, 20.0, 20.0, 10.0]),
        },
        2.0 * np.pi * 10.0 * 0.25,
        1e-9,
    ),
    # a cut at 30° to the level line of the beds
    (
        "true_dip_from_a_road_cut",
        {"seen_dip": np.arctan(0.5), "angle_to_strike": np.pi / 6.0},
        np.pi / 4.0,
        1e-9,
    ),
    (
        "velocity_that_closes_a_circuit",
        {"known_velocity": np.array([[10.0, 0.0], [-4.0, 15.0]])},
        [-6.0, -15.0],
        1e-9,
    ),
]


@pytest.mark.parametrize(
    ("method", "given", "expected", "within"),
    ANSWERS,
    ids=[f"{method}-{n}" for n, (method, *_) in enumerate(ANSWERS)],
)
def test_a_method_gives_the_answer_the_problem_expects(
    run, method, given, expected, within
):
    np.testing.assert_allclose(run(method, **given), expected, rtol=within, atol=1e-9)


def test_doubling_the_stress_on_ice_deforms_it_eight_times_as_fast(run):
    slow, fast = (run("power_law_creep", stress=stress) for stress in (5e4, 1e5))
    assert fast / slow == pytest.approx(8.0)


def test_twice_the_drainage_path_takes_four_times_as_long(run):
    given = {"consolidation_coefficient": 1e-7}
    short, long = (
        run("drainage_time_of_a_clay", drainage_path=path, **given)
        for path in (5.0, 10.0)
    )
    assert long / short == pytest.approx(4.0)


def test_water_under_pressure_brings_a_fault_nearer_to_slipping(run):
    given = {"shear_stress": 40e6, "normal_stress": 100e6}
    assert run("margin_before_a_fault_slips", pore_pressure=30e6, **given) > 0.0
    assert run("margin_before_a_fault_slips", pore_pressure=40e6, **given) < 0.0


def test_a_mole_of_gas_answers_its_own_equation_and_thins_to_the_ideal_one(run):
    volume = run(
        "volume_of_a_mole_of_real_gas", gas_pressure=3e7, gas_temperature=370.0
    )
    pressure = 8.314462618 * 370.0 / (volume - 4.306e-05) - 0.2303 / volume**2
    assert pressure == pytest.approx(3e7, rel=1e-6)
    thin = run("volume_of_a_mole_of_real_gas", gas_pressure=1e3, gas_temperature=300.0)
    assert thin == pytest.approx(8.314462618 * 300.0 / 1e3, rel=1e-3)


def test_newton_finds_the_wavelength_of_a_twelve_second_swell(run):
    omega, depth = 2.0 * np.pi / 12.0, 20.0
    root = run(
        "newton_raphson",
        guess=omega**2 / GRAVITY,
        function=lambda k: GRAVITY * k * np.tanh(k * depth) - omega**2,
        derivative=lambda k: (
            GRAVITY * (np.tanh(k * depth) + k * depth / np.cosh(k * depth) ** 2)
        ),
        steps=20,
    )
    assert GRAVITY * root * np.tanh(root * depth) == pytest.approx(omega**2)
    assert 2.0 * np.pi / root == pytest.approx(152.0, rel=0.01)


def test_a_cubic_background_comes_back_from_a_cubic_fit(run):
    position = np.linspace(1600.0, 1700.0, 40)
    value = 3.0 + 0.2 * (position - 1650.0) - 1e-4 * (position - 1650.0) ** 3
    baseline = run("chebyshev_baseline_fit", position=position, value=value)
    np.testing.assert_allclose(baseline, value, rtol=1e-9)


def test_wavelet_power_peaks_at_the_rhythm_and_when_it_plays(run):
    time = np.arange(1200) / 12.0
    # a four-year rhythm in the second half of a century
    value = np.where(time > 50.0, np.sin(2.0 * np.pi * time / 4.0), 0.0)
    scale = np.array([1.0, 2.0, 4.0, 8.0]) / 1.033
    power = run("wavelet_power", value=value, scale=scale, time_step=1.0 / 12.0)
    assert power[:, 900].argmax() == 2
    assert power[2, 900] > 100.0 * power[2, 300]


def test_the_pacific_moves_at_about_a_hundred_kilometres_a_million_years(run):
    speeds = np.array([180.0, 120.0, 80.0, 125.0]) / np.array([1.9, 1.27, 0.7, 1.0])
    mean, error = run("monte_carlo_estimate", draws=speeds)
    assert mean == pytest.approx(107.1, abs=0.1)
    assert error == pytest.approx(7.55, abs=0.01)


def test_one_grain_too_many_topples_the_pile(run):
    height = np.array([[0, 3, 0], [3, 3, 3], [0, 3, 0]])
    drop = np.array([[0, 0], [1, 1]])
    # the first grain stays; the second topples the middle, its four neighbours
    # and then the middle once more
    assert run("sandpile_avalanches", height=height, drop=drop).tolist() == [0, 6]


def test_a_flattened_sphere_shows_in_degree_two(run):
    rows, columns = 8, 16
    sine = np.polynomial.legendre.leggauss(rows)[0][::-1]
    east = 2.0 * np.pi * np.arange(columns) / columns
    # the normalised P̄₂₀ = √5 (3 s² − 1) / 2, a constant, and P̄₁₁ sin λ = √3 cos φ sin λ
    flat = np.sqrt(5.0) * (3.0 * sine**2 - 1.0) / 2.0
    field = (
        7.0
        - 0.5 * flat[:, None]
        + 0.25 * np.sqrt(3.0 * (1 - sine**2))[:, None] * np.sin(east)
    )
    cosine, sines = run("spherical_harmonic_analysis", field=field, max_degree=3)
    expected = np.zeros((4, 4))
    expected[0, 0], expected[2, 0] = 7.0, -0.5
    np.testing.assert_allclose(cosine, expected, atol=1e-12)
    assert sines[1, 1] == pytest.approx(0.25)
    assert np.abs(sines).sum() == pytest.approx(0.25)


def test_rain_runs_down_the_steepest_way_and_adds_up(run):
    # a valley down the middle column, falling to the bottom row
    elevation = np.array([[5.0, 3.0, 5.0], [4.0, 2.0, 4.0], [3.0, 1.0, 3.0]])
    after, drained = run("flow_to_the_steepest_neighbour", elevation=elevation)
    # the corner drains to the middle, the middle to the lowest cell, which is a pit
    assert after[0, 0] == 4
    assert after[1, 1] == after[2, 1] == 7
    assert drained[2, 1] == 9.0
    assert drained[0, 0] == 1.0


@pytest.mark.parametrize("temperature", [110.0, 150.0, 160.0, 190.6, 200.0, 370.0])
def test_the_gas_law_is_solved_on_either_side_of_its_turn(run, temperature):
    """Cold and squeezed, the only root lies below where the cubic turns."""
    for pressure in np.geomspace(1e4, 1e8, 41):
        volume = run(
            "volume_of_a_mole_of_real_gas",
            gas_pressure=pressure,
            gas_temperature=temperature,
        )
        square = pressure * 4.306e-05 + 8.314462618 * temperature
        roots = np.roots([pressure, -square, 0.2303, -0.2303 * 4.306e-05])
        largest = roots[np.abs(roots.imag) < 1e-9 * np.abs(roots)].real.max()
        assert volume == pytest.approx(largest, rel=1e-5)


def test_deep_water_does_not_overflow_the_shoaling_wave(run):
    """The hyperbolic sine of twelve thousand is past every float."""
    with np.errstate(over="raise", invalid="raise"):
        growth = run("growth_of_a_shoaling_wave", local_wavelength=1.0, water_depth=1e3)
    assert growth == pytest.approx(1.0)


def test_a_giant_planet_fits_in_single_precision(run):
    """The fifth power of Jupiter's radius does not, so it is never taken."""
    factor = run(
        "inertia_of_nested_shells",
        radius=np.array([0.0, 7e7], dtype=np.float32),
        shell_density=np.array([1300.0], dtype=np.float32),
    )
    assert factor == pytest.approx(0.4)


def test_echoes_give_the_speed_and_the_depth_of_a_layer(run):
    speed, depth = run(
        "layer_from_echo_times",
        offset=np.array([0.0, 1000.0, 2000.0]),
        echo_time=np.array([1.000, 1.118, 1.414]),
    )
    assert speed == pytest.approx(2000.0, rel=0.002)
    assert depth == pytest.approx(1000.0, rel=0.002)


def test_a_plume_twice_as_tall_takes_sixteen_times_the_heat(run):
    low, high = (run("heat_behind_a_plume", plume_height=h) for h in (5e3, 1e4))
    assert high / low == pytest.approx(16.0)


def test_three_kilometres_of_shale_were_five_of_mud(run):
    solid, fresh = run("thickness_before_burial", top_depth=0.0, bottom_depth=3000.0)
    assert solid == pytest.approx(2070.0, rel=0.005)
    assert fresh == pytest.approx(5170.0, rel=0.005)


def test_a_charging_ground_answers_late_and_most_at_its_own_rhythm(run):
    rhythm = 1.0 / (2.0 * np.pi * 0.1)
    impedance = run(
        "impedance_of_a_charging_ground",
        frequency=rhythm * np.array([1e-9, 1.0, 1e9]),
        steady_resistance=100.0,
        chargeability=0.5,
        charging_time=0.1,
        exponent=1.0,
    )
    np.testing.assert_allclose(np.abs(impedance[[0, 2]]), [100.0, 50.0], rtol=1e-6)
    assert np.angle(impedance[1]) < np.angle(impedance[[0, 2]]).min() < 0.0


def test_water_pressure_lets_a_sheet_be_ten_times_longer(run):
    dry, wet = (
        run(
            "longest_sheet_that_can_be_pushed",
            strength=3e8,
            rock_density=2700.0,
            pressure_ratio=ratio,
        )
        for ratio in (0.0, 0.9)
    )
    assert dry == pytest.approx(18.9e3, rel=0.01)
    assert wet == pytest.approx(10.0 * dry)
