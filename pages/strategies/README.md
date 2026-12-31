# Strategies

Every page here is written from the entries by `python -m geokb render`.

## accumulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`budget_residual`](budget_residual.md) | primitive | Add up everything that enters, leaves and is stored in a region, and see what is left over. |
| [`count_distinct_sketch`](count_distinct_sketch.md) | algorithm | Estimate how many different values a stream holds, in a few kilobytes, from the longest run of leading zeros seen among their hashes. |
| [`distributed_mean`](distributed_mean.md) | algorithm | A mean over more values than fit in memory: each worker reads its files and returns a sum and a count, and the pairs are added in any order. |
| [`envelope_of_added_waves`](envelope_of_added_waves.md) | primitive | The slowly changing height that the sum of several wave trains reaches at each moment: each train is an arrow turning at its own rate, and the height is the length of the arrows laid end to end. |
| [`exact_distinct_count`](exact_distinct_count.md) | primitive | Put every value in a hash set and count the set. |
| [`extent_along_direction`](extent_along_direction.md) | primitive | Length of a mask measured along one direction. |
| [`gauss_quadrature`](gauss_quadrature.md) | algorithm | Integrate a smooth function from its values at a few chosen points, placed so that polynomials of high degree come out exact. |
| [`gravity_of_a_slab`](gravity_of_a_slab.md) | primitive | The pull of a flat sheet of rock that reaches far past where you stand: 2πG times its density times its thickness, however high above it you are. |
| [`group_by_aggregate`](group_by_aggregate.md) | primitive | Split rows by a key and reduce each group to one row. |
| [`histogram`](histogram.md) | primitive | Count how many values fall in each of a set of bins. |
| [`inertia_of_nested_shells`](inertia_of_nested_shells.md) | algorithm | The moment of inertia of a ball made of shells of known density, over its mass times its radius squared: 0.4 when it is the same all through, and less the more of its mass lies near the middle. |
| [`map_reduce`](map_reduce.md) | algorithm | Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary. |
| [`masked_sum`](masked_sum.md) | primitive | Total of a field over the cells of a mask, times the cell area. |
| [`negative_log_likelihood`](negative_log_likelihood.md) | primitive | One number for how badly a set of parameters explains a sample, under a chosen distribution family. |
| [`prefix_sum`](prefix_sum.md) | primitive | The running total of a sequence: each output is the sum of everything up to it. |
| [`pressure_down_a_column`](pressure_down_a_column.md) | algorithm | The pressure at each level of a still column of fluid whose density changes on the way down: the pressure at the top plus the weight of everything above, added up layer by layer. |
| [`pressure_in_still_air`](pressure_in_still_air.md) | primitive | The pressure at each height in still air of one temperature: every layer holds up the air above it, so the pressure falls by the same share for every scale height climbed. |
| [`region_summary`](region_summary.md) | primitive | A few numbers that describe one group of elements, such as where it starts, how many it holds and its largest value. |
| [`running_window_by_prefix_sums`](running_window_by_prefix_sums.md) | algorithm | A reduction over a sliding window from one pass: take the running total once, and each window's value is the difference of two totals. |
| [`sample_maximum`](sample_maximum.md) | primitive | The largest value of a sample. |
| [`sample_mean`](sample_mean.md) | primitive | The average of a sample. |
| [`simpson_integration`](simpson_integration.md) | primitive | Integrate sampled values by laying a parabola through each three neighbours and adding the areas under them. |
| [`stitch_patches`](stitch_patches.md) | algorithm | Put processed patches back into one array, blending them where they overlap. |
| [`thickness_before_burial`](thickness_before_burial.md) | primitive | How thick a buried bed would be as solid grains with no gaps, and how thick it was as fresh mud, when the share of it that is gaps falls off with depth: the solid part is what stays, so it is added up and spread out again. |
| [`transect_integrals`](transect_integrals.md) | primitive | Integral of a field along each of several lines drawn across a direction. |
| [`trapezoid_integration`](trapezoid_integration.md) | primitive | Integrate sampled values by joining neighbours with straight lines and adding the areas under them. |
| [`weighted_misfit_cost`](weighted_misfit_cost.md) | primitive | One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance. |
| [`window_aggregate`](window_aggregate.md) | primitive | For each row, reduce the rows near it in some order, and keep every row. |

## classification

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`connected_excess_test`](connected_excess_test.md) | algorithm | A name for three steps: mark the cells above k background standard deviations, find the largest group of marked cells that touch, and say yes when it is larger than noise alone makes it in a share α of fields. |
| [`constant_suppression`](constant_suppression.md) | primitive | Keep the same share of people home from the first day, just enough that the peak fits the beds. |
| [`cusum_change_point`](cusum_change_point.md) | algorithm | Find when the level of a series shifted, by adding up its departures from a reference until the sum crosses a limit. |
| [`density_clustering`](density_clustering.md) | algorithm | Group the points that lie in crowded regions, and leave the points in sparse regions without a label. |
| [`exceeds_reference`](exceeds_reference.md) | primitive | Mark the elements whose value is above a reference value. |
| [`expected_loss_decision`](expected_loss_decision.md) | primitive | Choose the action whose loss, averaged over what might be true, is smallest. |
| [`first_crossing_of_a_level`](first_crossing_of_a_level.md) | primitive | The first place a series reaches a level, as the position between the last sample below it and the first sample at or above it, found by a straight line between the two. |
| [`fixed_threshold_decision`](fixed_threshold_decision.md) | primitive | Act wherever the probability of the event is above one half. |
| [`gain_beyond_spread`](gain_beyond_spread.md) | primitive | Call a win real only when it is larger than it wobbles. Score both methods on a few held-out parts, such as four separate years, take the gain in each, and ask that the average gain exceeds the spread between the parts. |
| [`global_mixture`](global_mixture.md) | primitive | Fit two Gaussians to the values of the whole scene, and give each pixel the posterior probability of the class it most likely belongs to. |
| [`hardest_week_within_the_fatigue_limit`](hardest_week_within_the_fatigue_limit.md) | algorithm | The hardest week this person may train and still be under their fatigue limit on race day: halve the range of weeks, from nothing to their hardest, keeping the lower end under the limit and the upper end over it, and answer with the lower end. |
| [`hottest_oven_within_the_browning_limit`](hottest_oven_within_the_browning_limit.md) | algorithm | The hottest oven setting whose crust is still inside the browning limit by the time the centre reaches the safe temperature, found by halving the range of settings: hotter is always sooner, and always browner, so the answer is where the limit is met. |
| [`k_means`](k_means.md) | algorithm | Split points into k groups by moving k centres until each point belongs to its nearest centre. |
| [`learned_scene_classifier`](learned_scene_classifier.md) | model | A fitted network that says whether a field holds a signal. |
| [`learned_segmentation`](learned_segmentation.md) | model | A fitted network that labels each cell from its neighbourhood. |
| [`longest_sheet_that_can_be_pushed`](longest_sheet_that_can_be_pushed.md) | primitive | How long a slab of rock can be and still slide when it is pushed from behind: past that, the push that would beat the friction under it crushes the rock first, and water that carries most of the weight makes the sheet ten times longer. |
| [`margin_before_a_fault_slips`](margin_before_a_fault_slips.md) | primitive | How much more shear stress a fault can take before it slips: its cohesion plus its friction times the clamping stress, less what the water in it holds up, minus the shear already on it. Below zero it slips. |
| [`mcnemar_test`](mcnemar_test.md) | primitive | Decide whether two classifiers scored on the same samples differ, from the samples where one is right and the other wrong. |
| [`peak_exceedance_test`](peak_exceedance_test.md) | algorithm | Say yes when the largest value of the field, in background standard deviations, is above a threshold set so that noise alone crosses it in a share α of fields. |
| [`pid_controller`](pid_controller.md) | primitive | An actuation from the error between what is wanted and what is measured: in proportion to the error, to its sum over time and to its rate of change. |
| [`residual_structure_test`](residual_structure_test.md) | algorithm | Decide whether the misfit of a model looks like noise or has a pattern left in it, by testing the residuals for correlation with their neighbours and with the inputs. |
| [`smallest_dose_in_the_window`](smallest_dose_in_the_window.md) | algorithm | Choose how much to give and how many hours apart, as little in total as possible, so that once the levels have settled the lowest of them still works and the highest does no harm. |
| [`split_based_mixture`](split_based_mixture.md) | algorithm | Cut the scene into tiles, keep the tiles whose histogram holds both classes, fit two Gaussians to their values, and give each pixel the posterior probability of the class it most likely belongs to. |
| [`standard_error_bound_test`](standard_error_bound_test.md) | primitive | Test code that draws random numbers by checking that a statistic of its output lies within a few standard errors of the value it should have. |
| [`suppression_at_the_limit`](suppression_at_the_limit.md) | algorithm | Do nothing until the beds are full, then keep just enough people home to hold them full, and a few less each day until so many have had it that it dies out alone. |
| [`thermal_over_escape_speed`](thermal_over_escape_speed.md) | primitive | How fast the molecules of a gas move at the top of an atmosphere as a share of the speed that would carry them off for good: a gas above about a sixth leaks away over the ages, one below it stays. |
| [`threshold_above_background`](threshold_above_background.md) | primitive | Mark the cells that stand more than k background standard deviations above the median. |
| [`threshold_mask`](threshold_mask.md) | algorithm | A name for three steps: mark the cells above a threshold, group the marked cells that touch and keep one group, then grow that group by n cells. |
| [`two_proportion_z_test`](two_proportion_z_test.md) | primitive | Decide whether two groups succeed at different rates, from the share of successes in each. |
| [`union_find`](union_find.md) | algorithm | Keep track of which elements belong together as pairs are joined one at a time, and say whether two are in the same group. |

## estimation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`auxiliary_kalman_sampler`](auxiliary_kalman_sampler.md) | algorithm | Draw whole hidden paths given readings that are not Gaussian, by replacing the readings with noisy copies of the current path, smoothing those exactly, and accepting or refusing the new path. |
| [`binned_detection_fraction`](binned_detection_fraction.md) | primitive | Cut the predictor into bins and give, for each bin, the share of outcomes that were yes. |
| [`blocked_cross_validation`](blocked_cross_validation.md) | algorithm | Estimate how a model will do on new data by holding out whole blocks, in space, in time or by site, and never single samples. |
| [`bootstrap_interval`](bootstrap_interval.md) | algorithm | A name for a loop: draw a new sample from the sample, fit it, and repeat; the spread of the fits is the error. |
| [`chance_the_worst_flaw_breaks`](chance_the_worst_flaw_breaks.md) | primitive | The chance that a brittle body breaks under a stress when it is as strong as its worst flaw: it grows with the stress to a high power and with the volume, since a bigger body holds more flaws. |
| [`chebyshev_baseline_fit`](chebyshev_baseline_fit.md) | algorithm | Fit the smooth background of a record with a sum of Chebyshev polynomials: between minus one and one each of them swings between the same two values, so none of them runs away at the ends as plain powers do. |
| [`cloud_shaped_holdout`](cloud_shaped_holdout.md) | algorithm | Hide observed values in the shapes real gaps take (the cloud mask of another day laid over a clear one), fill them again, and take the misfit there as the error of the gaps. |
| [`cohens_kappa`](cohens_kappa.md) | primitive | How far two raters agree beyond what they would by chance, given how often each uses each label, with an interval from resampling the scenes. |
| [`continuous_time_smoother`](continuous_time_smoother.md) | algorithm | Estimate a series from readings so frequent that they are treated as one unbroken signal, by stepping the equations of the estimate and its error forward and then back. |
| [`critical_success_index`](critical_success_index.md) | primitive | The share of the events either the forecast or the observation has that both have: hits over hits, misses and false alarms, leaving out the cases where neither has one. |
| [`cubic_spline_interpolation`](cubic_spline_interpolation.md) | algorithm | Draw a smooth curve through known values with a cubic piece between each pair, joined so that slope and curvature have no jumps. |
| [`difference_in_differences`](difference_in_differences.md) | algorithm | What a change did to the group it reached: each unit's change from before to after, then the average of those changes where the change arrived, less the average where it did not, with the standard error taken over units so that one group moving together is not counted as evidence. |
| [`effective_resolution_from_spectra`](effective_resolution_from_spectra.md) | algorithm | The shortest wavelength a map resolves: where the power spectrum of its error, along independent segments, reaches half that of the reference. |
| [`empirical_null_quantile`](empirical_null_quantile.md) | primitive | The value a statistic exceeds with probability α when there is no signal, from simulated draws without one. |
| [`empirical_quantile`](empirical_quantile.md) | primitive | The value that a fraction q of a sample lies below. |
| [`empirical_variogram`](empirical_variogram.md) | algorithm | Measure how unlike two values of a field are as a function of how far apart they were taken. |
| [`ensemble_covariance`](ensemble_covariance.md) | primitive | Error covariance of an analysis, from the spread of an ensemble of analyses. |
| [`eof_reconstruction`](eof_reconstruction.md) | algorithm | Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out. |
| [`equitable_threat_score`](equitable_threat_score.md) | primitive | The critical success index with the hits a random forecast of the same frequency would make taken away, so that flagging more cells is not rewarded for itself. |
| [`error_propagated_gaussian_process`](error_propagated_gaussian_process.md) | algorithm | A Gaussian process regression whose predictive variance adds the known noise of the inputs, carried through the slope of the fitted mean to first order. |
| [`expectation_propagation`](expectation_propagation.md) | algorithm | Map a hidden Gaussian field from readings that are not Gaussian, by replacing each reading with the Gaussian one that would move the rest of the field's estimate in the same way, one reading after another until they agree. |
| [`exponential_smoothing`](exponential_smoothing.md) | primitive | Follow a series with an average that gives each older value a fixed fraction less weight. |
| [`exponential_wait_from_censored_records`](exponential_wait_from_censored_records.md) | primitive | The share of a set of waits that will have ended by a deadline, from a record in which some have ended and the rest are still running: the rate is how many ended divided by all the waiting there has been, ended or not, and the share by the deadline follows from it. |
| [`gaussian_mutual_information`](gaussian_mutual_information.md) | primitive | How much two blocks of variables tell each other if together they are Gaussian: half the logarithm of the product of the blocks' covariance determinants over that of the whole. |
| [`gaussian_process_regression`](gaussian_process_regression.md) | algorithm | Predict a target from features as the mean of a Gaussian process conditioned on the training pairs, with a predictive variance at every query. |
| [`gaussian_total_correlation`](gaussian_total_correlation.md) | primitive | Fit one multivariate Gaussian and read the total correlation off its covariance: half the log of the product of the variances over the determinant. |
| [`grid_convergence_test`](grid_convergence_test.md) | algorithm | Measure the order of a numerical scheme by running it on finer and finer grids against a known answer, and reading the slope of the error. |
| [`hamiltonian_path_sampler`](hamiltonian_path_sampler.md) | algorithm | Draw whole hidden paths given readings that are not Gaussian, by sampling the independent kicks that drive the path with Hamiltonian Monte Carlo. |
| [`histogram_total_correlation`](histogram_total_correlation.md) | primitive | Count the samples in a grid of bins over the joint space and over each variable alone, and take the difference of the plug-in entropies. |
| [`importance_sampling`](importance_sampling.md) | algorithm | Estimate an average over one distribution from draws of another, by weighting each draw by how much more likely it is under the first. |
| [`inverse_distance_weighting`](inverse_distance_weighting.md) | primitive | Average of the observations, each weighted by a power of its inverse distance to the cell. |
| [`kalman_smoother`](kalman_smoother.md) | algorithm | Estimate a series at every time, gaps included, by a forward pass that corrects a forecast with each reading and a backward pass that brings in the later ones. |
| [`keeling_plot`](keeling_plot.md) | algorithm | The isotopic signature of the source that adds to a background: the intercept of the measured δ against the reciprocal of the concentration. |
| [`l_moments_fit`](l_moments_fit.md) | primitive | Parameters chosen so that the family's first few L-moments equal those of the sample. |
| [`laplace_covariance`](laplace_covariance.md) | primitive | Error covariance of an estimate, from the curvature of the cost at its minimum. |
| [`laplace_latent_field`](laplace_latent_field.md) | algorithm | Map a hidden Gaussian field from readings that are wet or dry, counts, yearly maxima or otherwise not Gaussian: find the most likely field, and read its uncertainty from how sharply the probability falls away around it. |
| [`learned_interpolator`](learned_interpolator.md) | model | A fitted network that maps sparse observations to a field and its uncertainty, such as 4DVarNet. |
| [`linear_error_propagation`](linear_error_propagation.md) | primitive | Carry the uncertainty of inputs to an output through the slope of the function that joins them. |
| [`linear_interpolation`](linear_interpolation.md) | primitive | Estimate a value between two known ones by drawing a straight line between them. |
| [`local_optimal_interpolation`](local_optimal_interpolation.md) | algorithm | Optimal interpolation of each cell from its m nearest observations only. |
| [`logistic_regression`](logistic_regression.md) | algorithm | Fit the probability of a yes-or-no outcome as an S-shaped function of one predictor, from many outcomes at known values of it. |
| [`maximum_likelihood`](maximum_likelihood.md) | algorithm | A name for a loop and one last step: move the parameters downhill on the negative log-likelihood until it stops falling, then read their error from its curvature. |
| [`median_and_mad`](median_and_mad.md) | primitive | The middle value of a sample, and a spread taken from the middle of the distances to it, which a few extreme members cannot move. |
| [`median_filter`](median_filter.md) | algorithm | Replace each cell by the middle value of its neighbourhood. |
| [`michaelis_menten_fit`](michaelis_menten_fit.md) | algorithm | Fit the maximum rate and the half-saturation concentration of an uptake that rises with the substrate and saturates, by nonlinear least squares on the rates measured at several concentrations. |
| [`monte_carlo_estimate`](monte_carlo_estimate.md) | algorithm | Estimate an average over a distribution by averaging over random draws from it. |
| [`monte_carlo_propagation`](monte_carlo_propagation.md) | algorithm | Carry the uncertainty of inputs to an output by drawing inputs, pushing each draw through the function, and taking the spread of the outputs. |
| [`multilayer_perceptron_regression`](multilayer_perceptron_regression.md) | model | Fit a network of a few dense layers to pairs of inputs and outputs by gradient descent on their misfit, then run it on new inputs. |
| [`noise_from_misfits`](noise_from_misfits.md) | algorithm | Learn how unpredictable each part of a system is from the misfits of a Kalman filter. Run the filter over the record with a guess of the noise, score every forecast against the data before using them, and move the guess until the data were as probable as they can be. |
| [`one_sample_t_statistic`](one_sample_t_statistic.md) | primitive | How far the mean of some samples lies from a claimed value, counted in standard errors of the mean: past about two and a third for nine samples, chance alone would give so wide a gap less than one time in twenty. |
| [`optimal_interpolation`](optimal_interpolation.md) | primitive | Best linear unbiased estimate of a zero-mean field from noisy point observations, with its error variance. |
| [`ordinary_least_squares`](ordinary_least_squares.md) | algorithm | Fit the weights of a linear model by making the sum of squared misfits as small as it can be. |
| [`percent_agreement`](percent_agreement.md) | primitive | The share of elements two raters label the same, with an interval from resampling the scenes. |
| [`periodogram`](periodogram.md) | algorithm | Estimate how the variance of a series is spread over frequencies, by averaging the squared Fourier amplitudes of overlapping, tapered segments. |
| [`persistence_weighted_mean`](persistence_weighted_mean.md) | primitive | Multiply the mean of the rates seen by the share of overpasses that saw the source: how often it is on, times how strongly. |
| [`population_prior_fit`](population_prior_fit.md) | algorithm | Fit a model's parameters to a few readings of one case by balancing the misfit against the mean and spread of the parameters the other cases turned out to have. |
| [`position_from_distances`](position_from_distances.md) | algorithm | Find a point from its distances to known places: taking one circle from each of the others leaves straight lines, and the point is where the lines meet, or come nearest to meeting when the distances are not exact. |
| [`posterior_sampling`](posterior_sampling.md) | algorithm | Draw many sets of parameters, each in proportion to how well it explains the sample and how plausible it was beforehand; their spread is the error. |
| [`random_holdout`](random_holdout.md) | algorithm | Hide observed values picked at random, fill them again, and take the misfit there as the error of the gaps. |
| [`rank_histogram`](rank_histogram.md) | primitive | How often the observation falls at each rank among the sorted members: flat for an ensemble drawn from the same distribution as the truth, U-shaped for one too narrow, humped for one too wide. |
| [`rbig_mutual_information`](rbig_mutual_information.md) | algorithm | How much two blocks of variables tell each other, as the total correlation of all of them less that of each block, each measured by Gaussianizing in many small rotations and marginal steps. |
| [`rbig_total_correlation`](rbig_total_correlation.md) | algorithm | Measure how much a set of variables share (their total correlation) by turning them into independent Gaussian ones in many small steps, each a Gaussianization of every variable alone followed by a rotation, and adding up what each step removed. |
| [`residual_block_bootstrap`](residual_block_bootstrap.md) | algorithm | A name for a loop around a fit: take the misfits of the fit, draw them again in runs of neighbours, add them back to the fitted values, and fit again; the spread of the fits is the error of the weights. |
| [`running_statistics`](running_statistics.md) | primitive | Update a mean and a variance one value at a time, keeping three numbers and never the data. |
| [`sample_mean_covariance`](sample_mean_covariance.md) | primitive | Mean and covariance of a set of samples, taken as an estimate of the population they come from. |
| [`shrinkage_covariance`](shrinkage_covariance.md) | algorithm | Estimate a covariance from few samples by pulling the sample covariance part of the way towards a scaled identity, by an amount estimated from the same samples. |
| [`sine_activated_neural_field`](sine_activated_neural_field.md) | model | Fit a network with sine activations that maps coordinates (space and time) to the field, on the observations alone, then evaluate it anywhere; its derivatives are smooth and exact, so gradients of the map are usable. |
| [`sparse_precision_mapping`](sparse_precision_mapping.md) | algorithm | Map a field from tens of thousands of scattered readings, by writing a Matérn covariance as the equation it solves on a lattice, where each cell depends only on its neighbours, so the matrix to solve is almost all zeros. |
| [`split_conformal_interval`](split_conformal_interval.md) | algorithm | Wrap any predictor in an interval that covers the truth with a chosen frequency, sized from the predictor's errors on held-out data. |
| [`stochastic_gradient_descent`](stochastic_gradient_descent.md) | algorithm | Fit the parameters of a model to a large dataset by stepping downhill on the loss of a small random batch at a time. |
| [`thinned_marked_point_process`](thinned_marked_point_process.md) | model | Model the emissions as events in time, each with a rate (its mark), seen only with the probability the detection curve gives for that rate; the posterior of how often events happen and how strong they are gives the total with an interval. |
| [`tries_until_almost_sure`](tries_until_almost_sure.md) | primitive | How many tries it takes before at least one of them succeeds with a wanted confidence, when each succeeds with the same chance: the first count at which a run of nothing but failures is rare enough. |
| [`twin_experiment`](twin_experiment.md) | algorithm | Test a method where the truth is known: make a truth with a model, make observations of it, run the method on those, and compare with the truth. |
| [`two_state_markov_chain`](two_state_markov_chain.md) | algorithm | Fit how the chance of seeing a thing again falls with the time since it was last seen, for a thing that switches on and off at random: from the chance of seeing it while it is on, down to that chance times the share of the time it is on. |
| [`variance_based_sensitivity`](variance_based_sensitivity.md) | algorithm | Say what share of an output's variance each uncertain input accounts for, alone and together with the others. |
| [`variational_inference`](variational_inference.md) | algorithm | Approximate a posterior by the member of a simple family that is closest to it, found by optimisation. |

## filtering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`bloom_filter_membership`](bloom_filter_membership.md) | algorithm | Test whether a value may be in a set, using a few bits per stored value: it can say yes wrongly, and never no wrongly. |
| [`deduplicate_by_key`](deduplicate_by_key.md) | primitive | Keep one row for each key and drop the repeats. |
| [`distance_anti_join`](distance_anti_join.md) | primitive | Keep the points of one set that have no point of a second set within a radius. |
| [`exact_membership`](exact_membership.md) | primitive | Put every stored key in a hash set, and answer each query exactly. |
| [`flag_predicate`](flag_predicate.md) | primitive | Keep the elements whose quality flag passes. |
| [`index_range_scan`](index_range_scan.md) | algorithm | Fetch the rows whose key lies in a range by walking an ordered index, without reading the rest of the table. |
| [`minimum_run_length`](minimum_run_length.md) | primitive | Keep the marked steps of a sequence that sit in a run of at least L marked steps in a row. |
| [`mixed_layer_depth_density_threshold`](mixed_layer_depth_density_threshold.md) | primitive | The depth of the mixed layer as the first depth below 10 m where density exceeds its value at 10 m by 0.03 kg m⁻³, read linearly between the levels. |
| [`mixed_layer_depth_temperature_threshold`](mixed_layer_depth_temperature_threshold.md) | primitive | The depth of the mixed layer as the first depth below 10 m where temperature falls 0.2 K below its value at 10 m, for profiles with no salinity. |
| [`morphological_opening`](morphological_opening.md) | algorithm | Remove from a mask every piece too small to hold a given shape, by eroding it and then dilating what is left. |
| [`nearest_observations`](nearest_observations.md) | primitive | The few points of a set that lie closest to a given location. |
| [`pareto_front`](pareto_front.md) | algorithm | Keep the designs no other design beats on every objective at once: the ones where improving one objective costs another. |
| [`pruned_scan`](pruned_scan.md) | algorithm | A name for two steps on a table kept in pieces with no index: skip every piece whose stored smallest and largest key lie outside the range, then test each row of the pieces that are left. |
| [`range_pruning`](range_pruning.md) | primitive | Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for. |
| [`reservoir_sampling`](reservoir_sampling.md) | primitive | Keep a fair sample of fixed size from a stream whose length is not known beforehand. |
| [`runs_declustering`](runs_declustering.md) | primitive | From each run of marked steps, keep the one with the largest value. |
| [`take_at_positions`](take_at_positions.md) | primitive | The values at a list of places: for each place given, the value that sits there, in the order the places were given. |
| [`uncertainty_sampling`](uncertainty_sampling.md) | primitive | Pick for labelling the samples the current model is least sure about, as many as the labelling budget allows. |
| [`visits_that_shrink_the_error`](visits_that_shrink_the_error.md) | algorithm | Choose where to look next from the error map of a filter: take the cell whose reading would shrink the total error variance the most, update the map as if it had been read, and choose again until the visits run out. |

## flow

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`capillary_rise`](capillary_rise.md) | primitive | How high a liquid stands in a narrow gap above its free surface: the height at which the weight of the column equals what the surface tension round the gap can hold. |
| [`flow_to_the_steepest_neighbour`](flow_to_the_steepest_neighbour.md) | algorithm | Send the rain on each cell of an elevation map to whichever of its eight neighbours lies most steeply below it, and count, from the highest cell down, how many cells drain through each: followed downhill, the first says which valley a drop ends up in, and the high counts draw the rivers. |
| [`growth_of_a_shoaling_wave`](growth_of_a_shoaling_wave.md) | primitive | How high a swell stands over water of some depth compared with how high it stood in deep water: its energy goes on arriving at the same rate while it travels ever more slowly, so it piles up. |
| [`ice_sheet_profile`](ice_sheet_profile.md) | primitive | How thick an ice sheet is at each distance in from its edge, taking ice as something that gives way at one stress: its surface is a parabola, steep at the edge and almost flat in the middle. |
| [`mannings_equation`](mannings_equation.md) | primitive | The mean speed of water in an open channel from its shape, its slope and how rough it is: the speed goes as the two-thirds power of the flow's area over its wetted edge, and as the root of the slope. |
| [`max_flow`](max_flow.md) | algorithm | The most that can be sent from a source to a sink through a network whose edges have capacities. |
| [`mean_speed_in_a_crack`](mean_speed_in_a_crack.md) | primitive | The mean speed of a fluid rising through a crack because it is lighter than the walls: the drag of the two walls against its lift, averaged across the width, which makes the speed go as the width squared. |
| [`min_cost_flow`](min_cost_flow.md) | algorithm | Send a required amount through a network at the least total cost, within the capacity of each edge. |
| [`power_law_creep`](power_law_creep.md) | primitive | How fast a solid that creeps deforms under a stress: the rate goes as the stress to a power, about three for ice, so twice the stress deforms it eight times as fast. |
| [`seafloor_depth_from_age`](seafloor_depth_from_age.md) | primitive | How deep the ocean floor lies from its age: as the plate cools it shrinks and grows heavier, the water above presses it further down, and the floor sinks below the ridge as the root of the time since it formed. |
| [`speed_of_a_surface_wave`](speed_of_a_surface_wave.md) | primitive | How fast the crest of a wave on water travels, from its length and the depth: the root of gravity times depth when the wave is long beside the depth, as a tsunami is, and set by its length alone when it is short. |
| [`stokes_settling_speed`](stokes_settling_speed.md) | primitive | The steady speed of a small sphere sinking, or a bubble rising, through a thick fluid: the speed at which the drag of slow flow round it equals its weight less the weight of the fluid it pushes aside. |

## inversion

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`age_from_a_surface_gradient`](age_from_a_surface_gradient.md) | primitive | How long a body has been cooling through its surface, from how steeply it warms with depth there: the gradient of a cooling half-space falls as one over the root of time, solved for the time. |
| [`analytical_bayesian_inversion`](analytical_bayesian_inversion.md) | model | Combine a prior estimate of the unknowns with observations through a linear forward model, in closed form: the posterior mean, its error variance, and the averaging kernel that says how much of each unknown the observations set. |
| [`apparent_resistivity`](apparent_resistivity.md) | primitive | The resistivity an even ground would need to give the voltage read between two electrodes while current goes in at a third and out at a fourth: low over something that conducts, such as an ore body. |
| [`band_ratio_index`](band_ratio_index.md) | primitive | Ratio of an absorbing channel to a reference channel, as a unitless indicator of the absorber. |
| [`bisection`](bisection.md) | algorithm | Find where a function crosses zero between two ends of opposite sign, by halving the range and keeping the half where the sign still changes. |
| [`carbonate_system_from_alkalinity`](carbonate_system_from_alkalinity.md) | primitive | The acidity of a carbonate solution and the pressure of carbon dioxide it holds, from the carbon dissolved in it and the alkalinity that balances it: the charge balance and the two carbonate equilibria, solved together. |
| [`cholesky_solve`](cholesky_solve.md) | algorithm | Solve a linear system with a symmetric positive definite matrix by writing the matrix as a triangle times its transpose, once, and then solving two triangular systems. |
| [`conductivity_from_a_pumping_test`](conductivity_from_a_pumping_test.md) | primitive | How easily the ground passes water, from the funnel a steady pumped well leaves in it: the same flow crosses every ring around the well, so the conductivity follows from the water standing at two distances. |
| [`conjugate_gradient`](conjugate_gradient.md) | algorithm | Solve a linear system with a symmetric positive matrix using only products with that matrix, improving the answer at every step. |
| [`cross_sectional_flux`](cross_sectional_flux.md) | algorithm | A name for two steps: integrate the column mass along lines across the plume, then turn the mean mass per length into a source rate with the wind speed. |
| [`descent_update`](descent_update.md) | primitive | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |
| [`end_member_mixing`](end_member_mixing.md) | primitive | What share of a mixture each of its known sources supplied, from tracers that travel through the mixing unchanged: the shares that reproduce every tracer and add to one. |
| [`ensemble_adjustment_update`](ensemble_adjustment_update.md) | algorithm | Correct an ensemble of model runs with one new reading: move and squeeze their predictions of it, then move everything else that varies with those predictions. |
| [`fall_speed_with_both_drags`](fall_speed_with_both_drags.md) | primitive | The steady fall speed of a sphere of any size: the drag has a part that grows with the speed and a part that grows with its square, and the speed is the one positive root of the quadratic that sets their sum equal to the weight. |
| [`gauss_newton_update`](gauss_newton_update.md) | primitive | Solve the linearised least-squares problem for the next state. |
| [`heat_behind_a_plume`](heat_behind_a_plume.md) | primitive | How much heat an eruption pours out each second, from how high its plume stands: the height goes as the fourth root of the heat, so a plume twice as tall takes sixteen times the heat. |
| [`ime_flux`](ime_flux.md) | algorithm | A name for three steps: add up the plume's mass, measure the plume's length, and turn mass per length into a source rate with the wind speed. |
| [`iterative_least_squares`](iterative_least_squares.md) | algorithm | A name for a loop of three steps: compute what the instrument would see of the current state, compute how that changes with the state, and solve the linearised problem for the next state; repeat until the fit stops improving. |
| [`kalman_update`](kalman_update.md) | algorithm | Correct a forecast with a new observation, weighting each by how uncertain it is. |
| [`layer_depth_from_a_crossover`](layer_depth_from_a_crossover.md) | primitive | How deep a faster layer lies, from the distance at which the wave that dived into it and ran along its top begins to arrive before the one that came straight. |
| [`layer_from_echo_times`](layer_from_echo_times.md) | algorithm | How fast sound goes through a rock and how deep its lower face lies, from when the echo arrives at microphones further and further from the source: the squares of the times against the squares of the distances fall on a line, whose slope is one over the speed squared. |
| [`linear_amplitude_fit`](linear_amplitude_fit.md) | primitive | Amount of a known signature in each sample, by least squares weighted with a given background covariance. |
| [`magma_volume_from_uplift`](magma_volume_from_uplift.md) | primitive | The volume added to a body of magma at a known depth, from how far the stations above it have risen: each station's rise per cubic metre is a point source in an elastic half space, and the volume is the one number those rises fit best. |
| [`matched_filter`](matched_filter.md) | algorithm | A name for two steps: estimate the background's mean and covariance from the samples themselves, then fit the amount of a known signature against that background. |
| [`mean_delay_shift`](mean_delay_shift.md) | primitive | Move the whole series of counts back in time by the mean of the delay. |
| [`newton_raphson`](newton_raphson.md) | algorithm | Find where a function crosses zero from a guess and its slope: follow the tangent down to zero, start again from there, and near the root the number of right digits doubles with each step. |
| [`nowcast_from_a_local_level`](nowcast_from_a_local_level.md) | model | Where the rate stands this month, from the readings that were out: the rate is taken to wander, a level that moves by a small shock each month and a reading that misses it by some noise, and the filter carries that level to this month, whether or not a figure for it has been published. |
| [`pressure_from_carbon_and_acidity`](pressure_from_carbon_and_acidity.md) | primitive | The pressure of carbon dioxide a solution sits in equilibrium with, from its dissolved carbon and its measured acidity: the share of the carbon still in its unreacted form, divided by the solubility. |
| [`radiative_equilibrium_temperature`](radiative_equilibrium_temperature.md) | primitive | The temperature a body settles at when all it does with the light it takes in is glow: the absorbed power per square metre of surface set equal to the Stefan-Boltzmann law, solved for temperature. |
| [`richardson_lucy_deconvolution`](richardson_lucy_deconvolution.md) | algorithm | Find the daily causes behind daily counts that arrive after a random delay: guess the causes, delay them, compare with the counts, correct the guess by the ratio, repeat. |
| [`steady_mass_balance`](steady_mass_balance.md) | primitive | Rate of a steady source from the mass found per unit length downstream and the speed that carries it away. |
| [`stiffness_from_a_fold`](stiffness_from_a_fold.md) | primitive | How many times stiffer a folded bed was than the rock round it, from the length of its folds and its thickness: the fold that grew fastest is the one still seen, and its length goes as the cube root of the contrast. |
| [`tikhonov_regularisation`](tikhonov_regularisation.md) | algorithm | Invert a linear operator while penalising large answers, so that directions the data cannot see are pulled to zero and not blown up. |
| [`truncated_svd_solve`](truncated_svd_solve.md) | algorithm | Invert a linear operator using only the directions it stretches enough to rise above the noise, and leave the rest at zero. |
| [`variational_assimilation`](variational_assimilation.md) | algorithm | A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling. |
| [`variational_assimilation_laplace`](variational_assimilation_laplace.md) | algorithm | A name for two steps: find the best initial state by variational assimilation, then read its error from the curvature of the misfit at that state. |
| [`volume_of_a_mole_of_real_gas`](volume_of_a_mole_of_real_gas.md) | algorithm | The volume a mole of gas takes at a pressure and a temperature when its molecules have a size and pull on one another: the largest root of the Van der Waals cubic, found by Newton's steps from a side of it where they cannot overshoot. |
| [`widest_scan_within_the_pixel_limit`](widest_scan_within_the_pixel_limit.md) | algorithm | The widest the mirror may sweep either side of straight down while every pixel stays within the width the instrument's requirement allows: halve the range of angles until the growth at the lower end is within the limit and the upper end is over it. |

## matching

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`as_of_join`](as_of_join.md) | algorithm | Pair each row with the latest row of another table at or before its time. |
| [`ball_tree_radius_query`](ball_tree_radius_query.md) | algorithm | Build a tree that splits the stored points into nested regions, then for each query visit only the regions that reach within the radius. |
| [`binary_search`](binary_search.md) | primitive | Find where a value belongs in a sorted list by halving the range that can hold it. |
| [`containment_join`](containment_join.md) | primitive | Pair each point with the outline it falls inside, or with none. |
| [`content_addressed_cache`](content_addressed_cache.md) | primitive | Skip a computation when its result for the same inputs is already stored, by looking it up under a hash of those inputs. |
| [`dynamic_time_warping`](dynamic_time_warping.md) | algorithm | Align two series that show the same shape at different speeds, by stretching each in time until they differ least. |
| [`grid_index_search`](grid_index_search.md) | algorithm | Find the stored points near each query by looking only in the query's grid cell and the cells around it. |
| [`hash_lookup`](hash_lookup.md) | primitive | Find the record stored under a key by computing where it must be; done for every row of one table against another, it is a join on equal keys. |
| [`interval_tree_query`](interval_tree_query.md) | algorithm | Find every stored interval that overlaps a given one, without checking them all. |
| [`kd_tree_search`](kd_tree_search.md) | algorithm | Find the stored points nearest to each query by descending a tree that halves space along one coordinate at a time. |
| [`nearest_centroid_tracking`](nearest_centroid_tracking.md) | algorithm | Give a feature on one frame the label of the nearest feature on the frame before, within a search radius, and a new label otherwise. |
| [`nearest_neighbour_match`](nearest_neighbour_match.md) | algorithm | Pair each element of one collection with the closest element of another, or with none if the closest is too far. |
| [`overlap_tracking`](overlap_tracking.md) | algorithm | Give a feature on one frame the label of the feature it overlaps most on the frame before, and a new label when it overlaps none. |
| [`predecessor_search`](predecessor_search.md) | primitive | Find, for each query, the last value of a sorted list at or before it, by a binary search that lands after any run of equal values and steps back one. |
| [`r_tree_search`](r_tree_search.md) | algorithm | Find the stored shapes whose bounding boxes meet a query box, by descending a tree of nested boxes. |
| [`recompute_on_request`](recompute_on_request.md) | primitive | Run the step again for every request, and keep nothing. |
| [`sort_merge_join`](sort_merge_join.md) | algorithm | Pair the rows of two tables that share a key, by sorting both on the key and walking down them together. |
| [`upwind_weighted_match`](upwind_weighted_match.md) | algorithm | Pair each element with the candidate that best explains it, scoring every nearby candidate by how far it is and how well it lines up with a given direction of travel. |

## ordering

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`heap_select`](heap_select.md) | primitive | Keep a collection so that its smallest element can always be taken next, while new elements keep arriving. |
| [`quickselect`](quickselect.md) | algorithm | Find the k-th smallest value of a collection without sorting the rest. |
| [`radix_sort`](radix_sort.md) | algorithm | Put integer keys in order by sorting on one digit at a time, never comparing two keys. |
| [`sort_by_key`](sort_by_key.md) | primitive | Put the elements of a collection in order of a value each one carries, largest first. |
| [`top_k_selection`](top_k_selection.md) | primitive | The k elements of a collection with the largest value, in order. |
| [`topological_sort`](topological_sort.md) | algorithm | Put the tasks of a workflow in an order in which every task comes after the tasks it needs. |

## simulation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`chance_in_a_window`](chance_in_a_window.md) | primitive | The chance of at least one event in the time ahead when events come at a steady rate and without a memory: one less the chance of none. |
| [`conduction_to_the_centre`](conduction_to_the_centre.md) | model | The temperature at the centre of a round piece of food at each time after it went in: the distance from the oven's temperature falls as a sum of fading modes, the slowest of which takes the square of the size over how fast heat spreads through it. |
| [`cooling_half_space`](cooling_half_space.md) | primitive | The temperature at each depth in a body that began hot all through and has been kept cold at its surface since: the cold spreads down as the error function of the depth over twice the root of diffusivity times time. |
| [`cooling_slab`](cooling_slab.md) | primitive | The share of a hot sheet's extra heat found at each distance from its middle after a time, inside the sheet and out in the rock beside it: two error functions, one for each wall. |
| [`crank_nicolson_step`](crank_nicolson_step.md) | algorithm | Advance a state by one step using the average of its rates of change at the start and at the end of the step, which means solving a system at every step. |
| [`doubling_time`](doubling_time.md) | primitive | How many steps an amount takes to double when it grows by the same share at each: the log of two over the log of one plus the share, close to seventy over the growth in percent. |
| [`drainage_time_of_a_clay`](drainage_time_of_a_clay.md) | primitive | How long the extra pressure in a squeezed layer takes to fall to about a third: the longest way the water has to go squared, over how readily it goes, since pressure spreads through the gaps as heat does through rock. |
| [`epidemic_ensemble_forecast`](epidemic_ensemble_forecast.md) | model | Run many copies of the epidemic model, each with its own rates, pull them towards every new reading, and let them run on from the last one. |
| [`euler_maruyama_step`](euler_maruyama_step.md) | primitive | Advance a state that is pushed by noise: one deterministic step, plus a random kick that grows with the square root of the step. |
| [`explicit_euler_step`](explicit_euler_step.md) | primitive | Advance a state by one step using its rate of change now. |
| [`fitness_fatigue_model`](fitness_fatigue_model.md) | model | The power this person can hold on a chosen day: every session so far leaves a gain that fades over weeks and a tiredness that fades over days, and the power is their baseline plus the one less the other. |
| [`fourier_neural_operator`](fourier_neural_operator.md) | model | Map a field to the field some time later with a network whose layers multiply the field's lowest Fourier modes by learned weights, trained on pairs from a model. |
| [`gillespie_simulation`](gillespie_simulation.md) | algorithm | Simulate a network of reactions one event at a time, drawing when the next reaction happens and which one it is from their propensities, for counts too small for rate equations. |
| [`gut_and_blood_model`](gut_and_blood_model.md) | model | The level of a drug in the blood at any hour after one dose by mouth: the dose leaves the gut at a fixed share an hour, and the blood is cleared at a fixed share an hour. |
| [`implicit_euler_step`](implicit_euler_step.md) | algorithm | Advance a state by one step using its rate of change at the end of the step, which means solving a system at every step. |
| [`lie_trotter_step`](lie_trotter_step.md) | algorithm | Advance a model with two processes by a full step of one and then a full step of the other, over and over. |
| [`linear_inverse_model`](linear_inverse_model.md) | model | Fit a linear operator that carries the leading patterns of the field from one day to the next, from the record itself, and apply it for as many days as the lead. |
| [`magma_refill_at_a_steady_rate`](magma_refill_at_a_steady_rate.md) | model | The volume a magma body will hold at each day ahead, if magma keeps arriving from below as fast as it has been: what it holds now, plus the rate times the time. |
| [`model_trajectory`](model_trajectory.md) | model | The states a dynamical model passes through when started from a given initial state. |
| [`one_box_energy_balance`](one_box_energy_balance.md) | model | The planet as one heat store: the heat it is gaining is the forcing less what the warming itself radiates away, and the warming is whatever that gain has filled the store with. |
| [`one_box_model`](one_box_model.md) | model | Carry the burden of a well-mixed reservoir forward in time: what enters, minus the burden over its lifetime. |
| [`operator_splitting_step`](operator_splitting_step.md) | algorithm | Advance a model with several processes by stepping each process alone, one after another, each with the method that suits it. |
| [`parallel_newton_integration`](parallel_newton_integration.md) | algorithm | Guess every step of a run at once and correct all of them together until each follows from the one before, so that the work of a run can be spread over time. |
| [`particle_advection`](particle_advection.md) | algorithm | Follow parcels through a velocity field by moving each one with the velocity where it is. |
| [`persistence_forecast`](persistence_forecast.md) | primitive | Forecast that the field at the lead is the field today. |
| [`rate_of_larger_quakes`](rate_of_larger_quakes.md) | primitive | How often earthquakes of at least some magnitude come, from how often smaller ones do: each step up in magnitude is about ten times rarer. |
| [`resample_with_replacement`](resample_with_replacement.md) | primitive | A new sample of the same size, drawn from the members of the sample with repeats allowed. |
| [`runge_kutta_step`](runge_kutta_step.md) | algorithm | Advance a state by one step using four evaluations of its rate of change, combined so that the error falls with the fourth power of the step. |
| [`sag_of_a_plate_under_ridges`](sag_of_a_plate_under_ridges.md) | primitive | How far a stiff plate afloat on a fluid sinks under a load of evenly spaced ridges and valleys, as a share of how far the same load would sink with no plate: near one for wide loads, which float, and near zero for narrow ones, which the plate carries. |
| [`sandpile_avalanches`](sandpile_avalanches.md) | model | Drop grains one at a time on a grid where a cell that holds four or more sends one to each neighbour, and count how many cells topple after each: small slides are common, large ones rare, and no size is the usual one. |
| [`semi_lagrangian_advection`](semi_lagrangian_advection.md) | algorithm | Advect a field by asking, for each grid point, where the air there came from, and interpolating the old field at that place. |
| [`shaking_amplified_by_resonance`](shaking_amplified_by_resonance.md) | primitive | How far a thing that sways at its own rhythm moves when it is shaken at another, over how far a steady push of the same size would move it: near one when shaken slowly, many times that when the two rhythms meet, and near nothing when shaken fast. |
| [`slab_ocean_temperature_model`](slab_ocean_temperature_model.md) | model | The upper ocean at one place as a single well-mixed layer: the weather's heat pushes its temperature away from the season's normal, and the loss of heat to the air pulls it back. |
| [`spreading_cone_around_a_well`](spreading_cone_around_a_well.md) | model | How far the water table has fallen at a distance from a pumped well, at each time since the pump was switched on: the funnel spreads outwards as the ground gives up its water, so a well twice as far away feels the pump four times as late. |
| [`steady_cone_around_a_well`](steady_cone_around_a_well.md) | model | Where the water table stands around a well that has been pumped long enough to settle: the same flow crosses every ring, so the squared thickness falls as the logarithm of the distance inwards from the edge of the funnel. |
| [`susceptible_infected_recovered_model`](susceptible_infected_recovered_model.md) | model | Three boxes of people, those who can still catch it, those who have it and those who had it, and how fast people move from each box to the next. |
| [`thaw_depth_from_the_summers_warmth`](thaw_depth_from_the_summers_warmth.md) | model | How far down the thaw has reached by each day, as the square root of the warmth the surface has handed down divided by the heat it takes to melt the ice in the ground. |
| [`two_step_decay_chain`](two_step_decay_chain.md) | primitive | How much is in the second of two stores at any time, when all of it starts in the first and each store empties at a fixed share of itself per unit of time. |
| [`uplift_still_to_come`](uplift_still_to_come.md) | primitive | How much the land has still to rise after its ice has gone, from how fast it rises now: the rate falls away with a fixed time, so what is left is the rate times that time, and it shrinks by the same share in every one of them. |
| [`yearly_wave_in_the_ground`](yearly_wave_in_the_ground.md) | model | How far the warmest day of the year falls short of freezing at each depth, from the yearly swing at the surface shrinking by a factor e for every damping depth down. |

## transformation

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`adjoint_gradient`](adjoint_gradient.md) | primitive | The gradient of the misfit with respect to the initial state, carried back through the model. |
| [`affine_georeference`](affine_georeference.md) | primitive | Go between the row and column of a raster cell and its map coordinates with six numbers. |
| [`arrhenius_rate`](arrhenius_rate.md) | primitive | The rate constant of a reaction at a temperature, from the height of its energy barrier: a prefactor times the fraction of collisions energetic enough to cross it. |
| [`backward_footprint`](backward_footprint.md) | algorithm | Build the matrix of how each observation responds to each unknown one observation at a time: run the model backwards from the observation, by its adjoint or by releasing particles back in time, and read off its sensitivity to every unknown at once. |
| [`bayesian_fourier_features`](bayesian_fourier_features.md) | algorithm | Write a stationary covariance as a sum of cosines and sines at chosen frequencies, with weights from a Gaussian process fitted to the integrand of its Fourier integral. |
| [`beer_lambert_transmittance`](beer_lambert_transmittance.md) | primitive | The fraction of light that crosses a medium without being absorbed: the exponential of minus the optical depth summed along the path. |
| [`binary_dilation`](binary_dilation.md) | primitive | Grow a mask by n cells in every direction. |
| [`bit_packed_mask`](bit_packed_mask.md) | primitive | Store a yes-or-no mask as one bit per cell, eight cells to a byte. |
| [`blended_beta_plane_geostrophy`](blended_beta_plane_geostrophy.md) | algorithm | Geostrophy that holds across the equator: the f-plane form away from it, a form with the second derivative of height and the latitudinal change of f at it, blended with a weight that falls off over about two degrees. |
| [`buoyancy_frequency_squared`](buoyancy_frequency_squared.md) | primitive | How strongly a column resists being stirred vertically, at every level: gravity times how fast density grows with depth, over a reference density. |
| [`carbon_sinking_out_of_the_lit_column`](carbon_sinking_out_of_the_lit_column.md) | primitive | The carbon that sinks out of the lit water in a day, from what the water fixes, how warm it is and how deep the light reaches: cold, fast-growing water lets go of up to half of what it makes, and warm, slow water keeps nearly all of it going round. |
| [`colour_mapping`](colour_mapping.md) | primitive | Turn each value of a field into a colour through a scale: limits, a normalisation, and a ramp of colours. |
| [`continuous_ranked_probability_score`](continuous_ranked_probability_score.md) | primitive | Score a probabilistic forecast against what happened with one number that rewards being both sharp and right, in the units of the variable. |
| [`convolution`](convolution.md) | primitive | Replace each value by a weighted sum of its neighbourhood, with the same weights everywhere. |
| [`datum_shift`](datum_shift.md) | algorithm | Move coordinates from one geodetic datum to another with three shifts, three small rotations and a scale. |
| [`depth_integrated_production`](depth_integrated_production.md) | primitive | The carbon a column of sea fixes in a day, from the chlorophyll at its surface, how warm it is, how much light falls on it and how deep the light reaches: a rate per unit of chlorophyll that depends on temperature alone, spread over the lit column. |
| [`detector_signal_to_noise`](detector_signal_to_noise.md) | primitive | The signal of a pixel over its noise, with the shot noise of the signal and of the dark current added in quadrature to the read noise. |
| [`dynamic_mode_decomposition`](dynamic_mode_decomposition.md) | algorithm | Find the patterns of a record that each oscillate at one frequency and grow or decay at one rate, from the best linear map that carries each snapshot to the next. |
| [`ecef_to_enu`](ecef_to_enu.md) | primitive | Express a position as east, north and up from a reference point, by a shift and a rotation. |
| [`eigen_decomposition`](eigen_decomposition.md) | algorithm | Find the directions a symmetric matrix only stretches, and by how much. |
| [`elementwise_difference`](elementwise_difference.md) | primitive | Subtract one collection from another, element by element. |
| [`elementwise_ratio`](elementwise_ratio.md) | primitive | Divide one collection by another, element by element, to get the ratio an outcome depends on. |
| [`f_plane_geostrophy`](f_plane_geostrophy.md) | primitive | Turn the slope of the sea surface into the surface current that balances it, with gravity and the Coriolis parameter at each latitude, and carry the error of the height through the same slope. |
| [`fast_fourier_transform`](fast_fourier_transform.md) | algorithm | Write evenly spaced samples as a sum of waves, and get the amplitude and phase of each. |
| [`fft_convolution`](fft_convolution.md) | algorithm | Convolve by going to Fourier space: transform the field and the kernel, multiply them wave by wave, and transform back. |
| [`finite_difference_derivative`](finite_difference_derivative.md) | primitive | Estimate a derivative on a grid from the difference between neighbouring values. |
| [`finite_time_lyapunov_exponent`](finite_time_lyapunov_exponent.md) | algorithm | How fast two parcels released side by side at each point separate over a fixed time: the logarithm of the largest stretching of the flow map, over the time. |
| [`first_order_decay_of_a_buried_stock`](first_order_decay_of_a_buried_stock.md) | primitive | The gas a buried stock of organic matter gives off in a year, and how much of it reaches the air: each deposit decays at a first-order rate, so the gas made is that rate times what each deposit still holds, summed over the deposits, and what escapes is what the cover does not eat. |
| [`flux_divergence`](flux_divergence.md) | algorithm | Change each cell by what crosses its faces, using one flux per face for the two cells that share it. |
| [`footprint_emulator`](footprint_emulator.md) | model | Predict each observation's row of the Jacobian from the meteorology and where the observation is, with a network trained on rows that the transport model computed. |
| [`forcing_from_carbon_dioxide`](forcing_from_carbon_dioxide.md) | primitive | The heat carbon dioxide holds back, per square metre of the whole planet, as a logarithm of how much of it the air holds against how much it held before industry. |
| [`forward_jacobian`](forward_jacobian.md) | primitive | How much each predicted measurement changes per unit change of each state element. |
| [`frequency_seen_when_sampled`](frequency_seen_when_sampled.md) | primitive | The rhythm a repeating signal seems to have when it is looked at only once in a while: its true one less the nearest whole number of cycles per look, which is nothing at all when a look comes round after a whole number of cycles. |
| [`front_displacement`](front_displacement.md) | primitive | How far a predicted front lies from the true one, in kilometres: slide the predicted map of slopes over the true one until they line up best, and read off how far it had to slide. The middle value over many days is the score, and 0 is right. |
| [`gas_transfer_with_the_wind`](gas_transfer_with_the_wind.md) | primitive | The carbon dioxide crossing the sea surface, from the pressure difference across it and the wind: a transfer velocity that goes as the square of the wind speed, times the solubility, times the difference. |
| [`geodesic_distance`](geodesic_distance.md) | algorithm | The length of the shortest path between two points on the ellipsoid, and the direction it leaves in. |
| [`geodetic_to_ecef`](geodetic_to_ecef.md) | primitive | Turn longitude, latitude and height into Cartesian coordinates with their origin at the Earth's centre. |
| [`geoid_height_correction`](geoid_height_correction.md) | primitive | Turn a height above the ellipsoid, as a satellite positioning system gives it, into a height above mean sea level by subtracting the geoid's height there. |
| [`gev_probability_ratio`](gev_probability_ratio.md) | primitive | How many times more likely a block maximum above a level is at one value of the covariate than at another, from the parameters of a generalised extreme value distribution whose location moves with the covariate. |
| [`gev_return_period`](gev_return_period.md) | primitive | How many blocks pass on average between two block maxima above a level, from the parameters of a generalised extreme value distribution. |
| [`gpd_poisson_return_period`](gpd_poisson_return_period.md) | primitive | How long passes on average between two peaks above a level, from the rate of peaks over a threshold and a generalised Pareto distribution of their excess. |
| [`green_function_superposition`](green_function_superposition.md) | algorithm | Get the response to many sources by adding up the response to each, when the response to one unit source is known. |
| [`hilbert_space_features`](hilbert_space_features.md) | algorithm | Write a stationary covariance as a sum of sine waves that vanish at the ends of a box drawn wider than the data, each weighted by the covariance's spectral density. |
| [`hillshade`](hillshade.md) | primitive | Shade a terrain as if lit from one side, from the slope and aspect of each cell. |
| [`impedance_of_a_charging_ground`](impedance_of_a_charging_ground.md) | primitive | What a ground that holds a charge for a moment does to a current of each frequency, as one complex number: its length says how much voltage comes back and its angle how late, and the angle peaks at the rhythm the ore grains charge at. |
| [`implicit_differentiation`](implicit_differentiation.md) | algorithm | Differentiate the minimiser of an inner cost with respect to its parameters from the condition that its gradient vanishes there, with one linear solve and no memory of the iterations. |
| [`map_projection`](map_projection.md) | algorithm | Turn longitude and latitude on the ellipsoid into flat coordinates in metres. |
| [`marching_squares_contours`](marching_squares_contours.md) | algorithm | Draw the lines along which a gridded field equals a given value, by finding where each cell edge crosses it. |
| [`methane_from_a_wetland`](methane_from_a_wetland.md) | primitive | The methane flooded ground gives off: a share of the carbon that microbes breathe out of the soil, over the part of the ground that is under water, growing by a constant factor for every ten degrees the ground warms. |
| [`methane_from_flooded_rice_fields`](methane_from_flooded_rice_fields.md) | primitive | The methane a flooded rice field gives off in a season: a daily rate measured on fields kept flooded and given no straw, multiplied by what the farmer does with the water and by what was ploughed in, over the area and the days the crop stands. |
| [`methane_from_what_a_herd_eats`](methane_from_what_a_herd_eats.md) | primitive | The methane a herd of ruminants gives off, from what its animals eat: a share of the energy they take in leaves as methane, and that share of energy divided by the energy a unit of methane carries is the mass they give off. |
| [`midpoint_fourier_features`](midpoint_fourier_features.md) | algorithm | Write a stationary covariance as a sum of cosines and sines at evenly spaced frequencies, each weighted by how much of the covariance's variance lies there. |
| [`mineral_saturation_state`](mineral_saturation_state.md) | primitive | How far a water is from dissolving a carbonate mineral: the calcium it holds times the carbonate its carbon leaves at this acidity, divided by the product of the two at which the mineral neither grows nor dissolves. |
| [`modal_analysis`](modal_analysis.md) | algorithm | The natural angular frequencies and mode shapes of a structure: the square roots of the generalized eigenvalues of its stiffness against its mass, and their eigenvectors. |
| [`moment_from_magnitude`](moment_from_magnitude.md) | primitive | The seismic moment behind a moment magnitude, the area that slipped times how far times the rock's stiffness: each step in magnitude is about 32 times more of it, and two steps a thousand times. |
| [`mse_skill_score`](mse_skill_score.md) | primitive | Score a set of forecasts by how much smaller their squared error is than that of a reference forecast on the same cases, and say whether it is smaller at all. |
| [`nondimensionalise`](nondimensionalise.md) | primitive | Rewrite a problem in ratios that carry no units, so that fewer numbers describe it and their sizes say which terms matter. |
| [`observation_operator`](observation_operator.md) | primitive | What the instruments would have measured if the state were the model's. |
| [`perturbation_jacobian`](perturbation_jacobian.md) | algorithm | Build the matrix of how each observation responds to each unknown by running the forward model once with each unknown raised by a unit, and once without. |
| [`planck_brightness_temperature`](planck_brightness_temperature.md) | primitive | The temperature a black body would need to emit a given radiance at a given wavenumber: the Planck function solved for temperature. |
| [`potential_temperature`](potential_temperature.md) | primitive | The temperature a parcel of dry air would have if brought adiabatically to a reference pressure, so that parcels at different heights can be compared. |
| [`principal_components`](principal_components.md) | algorithm | Find the few patterns that hold most of the variance of a dataset, and describe each sample by how much of each pattern it has. |
| [`pyramid_downsample`](pyramid_downsample.md) | algorithm | Build coarser copies of a grid by averaging blocks of cells, each level at half the resolution of the one below. |
| [`quaternion_rotation`](quaternion_rotation.md) | primitive | Turn a vector about any axis by any angle with a quaternion, four numbers holding half the turn: it has no pair of angles that can line up and lock, as three angles in a row do. |
| [`reproject_resample`](reproject_resample.md) | algorithm | Put a field on another grid: for each cell of the new grid, find where it falls on the old one and estimate a value there. |
| [`run_length_encoding`](run_length_encoding.md) | primitive | Store a sequence as its values and how many times each repeats in a row. |
| [`saturation_vapour_pressure`](saturation_vapour_pressure.md) | primitive | The pressure of water vapour in equilibrium with liquid water at a temperature, from an empirical fit to the Clausius–Clapeyron relation, about 7 % more per kelvin. |
| [`scale_by_constant`](scale_by_constant.md) | primitive | Multiply every value by one conversion factor. |
| [`sharpness_ratio`](sharpness_ratio.md) | primitive | How steep a predicted front is beside the true one: the slope that only one cell in ten exceeds in the predicted maps, over the same slope in the true maps. 1 is right, 0.7 means the forecast kept 70 % of the slope, and more than 1 means too rough. |
| [`singular_value_decomposition`](singular_value_decomposition.md) | algorithm | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |
| [`sinking_carbon_left_at_a_depth`](sinking_carbon_left_at_a_depth.md) | primitive | What is left of a rain of sinking carbon at some depth below the lit water: it thins as a power of the depth, fast at first, because what is easy to eat is eaten near the top. |
| [`solar_position`](solar_position.md) | algorithm | The Sun's zenith and azimuth angles at a place and an instant. |
| [`space_filling_key`](space_filling_key.md) | primitive | Turn a position in two or more dimensions into one number, so that places close together mostly get numbers close together. |
| [`sparse_matvec`](sparse_matvec.md) | primitive | Multiply a mostly-zero matrix by a vector, touching only the entries that are stored. |
| [`spectral_derivative`](spectral_derivative.md) | algorithm | Differentiate a periodic field by multiplying each of its waves by its wavenumber. |
| [`spherical_harmonic_analysis`](spherical_harmonic_analysis.md) | algorithm | Write a field on a globe as a sum of patterns from broad to fine: along each circle of latitude by waves in longitude, and from pole to pole by weighing each latitude against a Legendre function. |
| [`split_into_patches`](split_into_patches.md) | primitive | Cut a large array into pieces that fit in memory, each with a margin of its neighbours' cells. |
| [`spread_skill_ratio`](spread_skill_ratio.md) | primitive | The spread of an ensemble over the error of its mean, both as root mean squares over many cases, corrected for the size of the ensemble so that a reliable one scores 1. |
| [`stoichiometric_conservation_laws`](stoichiometric_conservation_laws.md) | algorithm | The combinations of species a network of reactions never changes, whatever the rates: a basis of the left nullspace of its stoichiometry matrix. |
| [`structural_similarity_index`](structural_similarity_index.md) | primitive | How alike two maps are in local mean, local contrast and local pattern, compared in a sliding window and averaged over the map, one number per map from −1 to 1. |
| [`terrain_parallax_correction`](terrain_parallax_correction.md) | algorithm | Move each pixel of a slant view to where its ground point really is, using the height of the terrain or of the cloud it shows. |
| [`time_scale_conversion`](time_scale_conversion.md) | primitive | Convert an instant between civil time (UTC) and a uniform time scale (TAI, GPS time) by adding the leap seconds in force at that date. |
| [`travel_time_through_the_pores`](travel_time_through_the_pores.md) | primitive | How long water takes to cross a distance underground: the seepage per square metre of rock divided by the share of the rock that is gaps, which is the speed the water itself moves at, into the distance. |
| [`true_dip_from_a_road_cut`](true_dip_from_a_road_cut.md) | primitive | How steeply rock layers really tilt, from the gentler tilt they show in a cut that crosses them at an angle: the tangent of what is seen, over the sine of the angle between the cut and the line along which the layers run level. |
| [`unrolled_differentiation`](unrolled_differentiation.md) | algorithm | Differentiate the result of an iterative solver with respect to its parameters by carrying the gradient back through every one of its K iterations. |
| [`velocity_that_closes_a_circuit`](velocity_that_closes_a_circuit.md) | primitive | The motion of one plate against its neighbour from the others round the point where they meet: going once round comes back to the start, so the motions add to nothing and the missing one is less the sum of the rest. |
| [`voigt_line_shape`](voigt_line_shape.md) | primitive | The shape of an absorption line broadened both by the motion of the molecules (Doppler, Gaussian) and by their collisions (pressure, Lorentzian): the convolution of the two, computed through the Faddeeva function. |
| [`wave_left_after_a_path`](wave_left_after_a_path.md) | primitive | The share of a wave's height left at each frequency after a path through a medium that absorbs it: each cycle loses the same share, so a high note, with more cycles on the way, dies first. |
| [`wavelet_power`](wavelet_power.md) | algorithm | How strong each rhythm in a record is at each moment: the record compared with a short wave packet of every length slid along it, so a rhythm that comes and goes shows when, which one spectrum of the whole record cannot. |
| [`whiskbroom_pixel_growth`](whiskbroom_pixel_growth.md) | primitive | How many times wider across the track a scanning instrument's footprint is at an angle away from straight down than the footprint straight below it, on a spherical Earth. |
| [`whiskbroom_sweep_model`](whiskbroom_sweep_model.md) | model | One sweep of the mirror as a model: the columns sit at angles evenly spaced either side of straight down, and each column's footprint is the one below the satellite grown by the geometry of a sphere. |

## traversal

| Strategy | Rung | What it does |
| --- | --- | --- |
| [`breadth_first_search`](breadth_first_search.md) | primitive | Visit the nodes of a graph in order of how many edges they are from the start; on a table of links it is a recursive query that finds everything reachable. |
| [`connected_components`](connected_components.md) | primitive | Group the marked elements that touch each other, by visiting neighbours from each unvisited element. |
| [`depth_first_search`](depth_first_search.md) | primitive | Visit the nodes of a graph by following one path as far as it goes before backing up. |
| [`dijkstra_shortest_path`](dijkstra_shortest_path.md) | algorithm | The cheapest route from one node to every other, when no edge has a negative cost. |
| [`distance_transform`](distance_transform.md) | algorithm | For every cell, the distance to the nearest cell of a mask. |
| [`incremental_recompute`](incremental_recompute.md) | algorithm | After a change, rerun only the steps that depend on what changed, and reuse everything else. |
