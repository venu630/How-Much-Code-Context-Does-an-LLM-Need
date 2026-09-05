# Qwen Two-Category Pair Errors: Simple Linear Regression from the 20% Executed Sample

Model: **Qwen3-Coder-Next Q8_0** (`qwen3-coder-next:q8_0`), 56-task common-solved benchmark,
task correct iff 5/5 tests pass, unablated baseline 56/56 = 0.0 pp error.

## Scope note

The experiment was designed to execute 8 additional pairs and fit on 19. **That execution was
not performed.** The regression below is fitted on the **11 pairs already executed** by the 20%
random-pair experiment, and predicts the remaining **44**. The 8-pair random sample drawn and
frozen in Stage 3 remains on disk as provenance, but those 8 pairs were **not executed** and are
therefore among the 44 predicted, exactly like any other unexecuted pair.

## Experiment

```
total possible pairs   = 55
previously measured    = 11
newly measured         = 0
total actual measured  = 11
measured percentage    = 20.000%
predicted remaining    = 44
new Qwen generations   = 0
```

## Simple regression

One ordinary-least-squares model, fitted in closed form. No ridge, no polynomial, no forest,
no category indicators, no model comparison, no beta.

```
E_hat(i,j) = a + b * (e_i + e_j)

x = e_i + e_j   (sum of the two single-category Qwen errors, pp)
y = actual measured Qwen pair error, 100(1 - correct/56)
```

### Fitted equation

```
E_hat(i,j) = -3.840011 + 1.024890 * (e_i + e_j)
```

| Quantity | Value |
|---|---:|
| intercept a | -3.840011 |
| slope b | +1.024890 |
| R^2 | 0.959005 |
| Pearson r | 0.979288 |
| MAE | 3.592172 pp |
| RMSE | 4.216691 pp |
| LOOCV MAE | 4.232841 pp |
| LOOCV RMSE | 4.897737 pp |
| n training pairs | 11 |

LOOCV was computed twice -- by refitting on each leave-one-out subset of 10, and through the
OLS leverage identity e_(i) = e_i / (1 - h_ii) -- and the two routes agree.

## Actual measurements (11 pairs, MEASURED)

| pair_id | categories | e_i | e_j | x | correct/56 | failed | actual error pp | fitted | residual | LOOCV resid |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01+03 | import_statements+function_class_signatures | 3.5714 | 23.2143 | 26.7857 | 39/56 | 17 | 30.3571 | 23.6124 | +6.7447 | +7.4432 |
| 01+08 | import_statements+assignment_expression_operations | 3.5714 | 60.7143 | 64.2857 | 20/56 | 36 | 64.2857 | 62.0458 | +2.2399 | +3.4737 |
| 01+09 | import_statements+comments | 3.5714 | 1.7857 | 5.3571 | 52/56 | 4 | 7.1429 | 1.6505 | +5.4924 | +7.1739 |
| 01+10 | import_statements+blank_lines | 3.5714 | 5.3571 | 8.9286 | 54/56 | 2 | 3.5714 | 5.3108 | -1.7394 | -2.1643 |
| 02+07 | global_declarations+return_control_transfer | 10.7143 | 19.6429 | 30.3571 | 43/56 | 13 | 23.2143 | 27.2727 | -4.0584 | -4.4643 |
| 02+08 | global_declarations+assignment_expression_operations | 10.7143 | 60.7143 | 71.4286 | 17/56 | 39 | 69.6429 | 69.3664 | +0.2764 | +0.5297 |
| 02+10 | global_declarations+blank_lines | 10.7143 | 5.3571 | 16.0714 | 50/56 | 6 | 10.7143 | 12.6314 | -1.9172 | -2.2235 |
| 05+06 | loop_headers+io_statements | 23.2143 | 12.5000 | 35.7143 | 41/56 | 15 | 26.7857 | 32.7632 | -5.9775 | -6.6232 |
| 06+07 | io_statements+return_control_transfer | 12.5000 | 19.6429 | 32.1429 | 40/56 | 16 | 28.5714 | 29.1029 | -0.5315 | -0.5851 |
| 06+10 | io_statements+blank_lines | 12.5000 | 5.3571 | 17.8571 | 51/56 | 5 | 8.9286 | 14.4616 | -5.5330 | -6.3364 |
| 07+10 | return_control_transfer+blank_lines | 19.6429 | 5.3571 | 25.0000 | 41/56 | 15 | 26.7857 | 21.7822 | +5.0035 | +5.5440 |

## Predicted measurements (44 pairs)

**REGRESSION_PREDICTED - NOT EXECUTED.** No Qwen call was made for any pair below.

| pair_id | categories | e_i | e_j | x | predicted pp | bounded pp |
|---|---|---:|---:|---:|---:|---:|
| 09+11 | comments+whitespace_formatting | 1.7857 | 3.5714 | 5.3571 | 1.6505 | 1.6505 |
| 01+11 | import_statements+whitespace_formatting | 3.5714 | 3.5714 | 7.1429 | 3.4806 | 3.4806 |
| 09+10 | comments+blank_lines | 1.7857 | 5.3571 | 7.1429 | 3.4806 | 3.4806 |
| 10+11 | blank_lines+whitespace_formatting | 5.3571 | 3.5714 | 8.9286 | 5.3108 | 5.3108 |
| 02+09 | global_declarations+comments | 10.7143 | 1.7857 | 12.5000 | 8.9711 | 8.9711 |
| 01+02 | import_statements+global_declarations | 3.5714 | 10.7143 | 14.2857 | 10.8013 | 10.8013 |
| 02+11 | global_declarations+whitespace_formatting | 10.7143 | 3.5714 | 14.2857 | 10.8013 | 10.8013 |
| 06+09 | io_statements+comments | 12.5000 | 1.7857 | 14.2857 | 10.8013 | 10.8013 |
| 01+06 | import_statements+io_statements | 3.5714 | 12.5000 | 16.0714 | 12.6314 | 12.6314 |
| 06+11 | io_statements+whitespace_formatting | 12.5000 | 3.5714 | 16.0714 | 12.6314 | 12.6314 |
| 07+09 | return_control_transfer+comments | 19.6429 | 1.7857 | 21.4286 | 18.1219 | 18.1219 |
| 01+07 | import_statements+return_control_transfer | 3.5714 | 19.6429 | 23.2143 | 19.9521 | 19.9521 |
| 02+06 | global_declarations+io_statements | 10.7143 | 12.5000 | 23.2143 | 19.9521 | 19.9521 |
| 07+11 | return_control_transfer+whitespace_formatting | 19.6429 | 3.5714 | 23.2143 | 19.9521 | 19.9521 |
| 03+09 | function_class_signatures+comments | 23.2143 | 1.7857 | 25.0000 | 21.7822 | 21.7822 |
| 05+09 | loop_headers+comments | 23.2143 | 1.7857 | 25.0000 | 21.7822 | 21.7822 |
| 01+05 | import_statements+loop_headers | 3.5714 | 23.2143 | 26.7857 | 23.6124 | 23.6124 |
| 03+11 | function_class_signatures+whitespace_formatting | 23.2143 | 3.5714 | 26.7857 | 23.6124 | 23.6124 |
| 05+11 | loop_headers+whitespace_formatting | 23.2143 | 3.5714 | 26.7857 | 23.6124 | 23.6124 |
| 03+10 | function_class_signatures+blank_lines | 23.2143 | 5.3571 | 28.5714 | 25.4426 | 25.4426 |
| 05+10 | loop_headers+blank_lines | 23.2143 | 5.3571 | 28.5714 | 25.4426 | 25.4426 |
| 04+09 | conditional_headers+comments | 26.7857 | 1.7857 | 28.5714 | 25.4426 | 25.4426 |
| 01+04 | import_statements+conditional_headers | 3.5714 | 26.7857 | 30.3571 | 27.2727 | 27.2727 |
| 04+11 | conditional_headers+whitespace_formatting | 26.7857 | 3.5714 | 30.3571 | 27.2727 | 27.2727 |
| 04+10 | conditional_headers+blank_lines | 26.7857 | 5.3571 | 32.1429 | 29.1029 | 29.1029 |
| 02+03 | global_declarations+function_class_signatures | 10.7143 | 23.2143 | 33.9286 | 30.9330 | 30.9330 |
| 02+05 | global_declarations+loop_headers | 10.7143 | 23.2143 | 33.9286 | 30.9330 | 30.9330 |
| 03+06 | function_class_signatures+io_statements | 23.2143 | 12.5000 | 35.7143 | 32.7632 | 32.7632 |
| 02+04 | global_declarations+conditional_headers | 10.7143 | 26.7857 | 37.5000 | 34.5934 | 34.5934 |
| 04+06 | conditional_headers+io_statements | 26.7857 | 12.5000 | 39.2857 | 36.4235 | 36.4235 |
| 03+07 | function_class_signatures+return_control_transfer | 23.2143 | 19.6429 | 42.8571 | 40.0839 | 40.0839 |
| 05+07 | loop_headers+return_control_transfer | 23.2143 | 19.6429 | 42.8571 | 40.0839 | 40.0839 |
| 03+05 | function_class_signatures+loop_headers | 23.2143 | 23.2143 | 46.4286 | 43.7442 | 43.7442 |
| 04+07 | conditional_headers+return_control_transfer | 26.7857 | 19.6429 | 46.4286 | 43.7442 | 43.7442 |
| 03+04 | function_class_signatures+conditional_headers | 23.2143 | 26.7857 | 50.0000 | 47.4045 | 47.4045 |
| 04+05 | conditional_headers+loop_headers | 26.7857 | 23.2143 | 50.0000 | 47.4045 | 47.4045 |
| 08+09 | assignment_expression_operations+comments | 60.7143 | 1.7857 | 62.5000 | 60.2156 | 60.2156 |
| 08+11 | assignment_expression_operations+whitespace_formatting | 60.7143 | 3.5714 | 64.2857 | 62.0458 | 62.0458 |
| 08+10 | assignment_expression_operations+blank_lines | 60.7143 | 5.3571 | 66.0714 | 63.8759 | 63.8759 |
| 06+08 | io_statements+assignment_expression_operations | 12.5000 | 60.7143 | 73.2143 | 71.1966 | 71.1966 |
| 07+08 | return_control_transfer+assignment_expression_operations | 19.6429 | 60.7143 | 80.3571 | 78.5172 | 78.5172 |
| 03+08 | function_class_signatures+assignment_expression_operations | 23.2143 | 60.7143 | 83.9286 | 82.1776 | 82.1776 |
| 05+08 | loop_headers+assignment_expression_operations | 23.2143 | 60.7143 | 83.9286 | 82.1776 | 82.1776 |
| 04+08 | conditional_headers+assignment_expression_operations | 26.7857 | 60.7143 | 87.5000 | 85.8379 | 85.8379 |

Predictions outside [0,100]: **0**. Raw predictions are retained regardless.

## Complete 55-pair table

| pair_id | categories | e_i | e_j | x | pair_error_pp | value_type |
|---|---|---:|---:|---:|---:|---|
| 01+02 | import_statements+global_declarations | 3.5714 | 10.7143 | 14.2857 | 10.8013 | REGRESSION_PREDICTED |
| 01+03 | import_statements+function_class_signatures | 3.5714 | 23.2143 | 26.7857 | 30.3571 | MEASURED |
| 01+04 | import_statements+conditional_headers | 3.5714 | 26.7857 | 30.3571 | 27.2727 | REGRESSION_PREDICTED |
| 01+05 | import_statements+loop_headers | 3.5714 | 23.2143 | 26.7857 | 23.6124 | REGRESSION_PREDICTED |
| 01+06 | import_statements+io_statements | 3.5714 | 12.5000 | 16.0714 | 12.6314 | REGRESSION_PREDICTED |
| 01+07 | import_statements+return_control_transfer | 3.5714 | 19.6429 | 23.2143 | 19.9521 | REGRESSION_PREDICTED |
| 01+08 | import_statements+assignment_expression_operations | 3.5714 | 60.7143 | 64.2857 | 64.2857 | MEASURED |
| 01+09 | import_statements+comments | 3.5714 | 1.7857 | 5.3571 | 7.1429 | MEASURED |
| 01+10 | import_statements+blank_lines | 3.5714 | 5.3571 | 8.9286 | 3.5714 | MEASURED |
| 01+11 | import_statements+whitespace_formatting | 3.5714 | 3.5714 | 7.1429 | 3.4806 | REGRESSION_PREDICTED |
| 02+03 | global_declarations+function_class_signatures | 10.7143 | 23.2143 | 33.9286 | 30.9330 | REGRESSION_PREDICTED |
| 02+04 | global_declarations+conditional_headers | 10.7143 | 26.7857 | 37.5000 | 34.5934 | REGRESSION_PREDICTED |
| 02+05 | global_declarations+loop_headers | 10.7143 | 23.2143 | 33.9286 | 30.9330 | REGRESSION_PREDICTED |
| 02+06 | global_declarations+io_statements | 10.7143 | 12.5000 | 23.2143 | 19.9521 | REGRESSION_PREDICTED |
| 02+07 | global_declarations+return_control_transfer | 10.7143 | 19.6429 | 30.3571 | 23.2143 | MEASURED |
| 02+08 | global_declarations+assignment_expression_operations | 10.7143 | 60.7143 | 71.4286 | 69.6429 | MEASURED |
| 02+09 | global_declarations+comments | 10.7143 | 1.7857 | 12.5000 | 8.9711 | REGRESSION_PREDICTED |
| 02+10 | global_declarations+blank_lines | 10.7143 | 5.3571 | 16.0714 | 10.7143 | MEASURED |
| 02+11 | global_declarations+whitespace_formatting | 10.7143 | 3.5714 | 14.2857 | 10.8013 | REGRESSION_PREDICTED |
| 03+04 | function_class_signatures+conditional_headers | 23.2143 | 26.7857 | 50.0000 | 47.4045 | REGRESSION_PREDICTED |
| 03+05 | function_class_signatures+loop_headers | 23.2143 | 23.2143 | 46.4286 | 43.7442 | REGRESSION_PREDICTED |
| 03+06 | function_class_signatures+io_statements | 23.2143 | 12.5000 | 35.7143 | 32.7632 | REGRESSION_PREDICTED |
| 03+07 | function_class_signatures+return_control_transfer | 23.2143 | 19.6429 | 42.8571 | 40.0839 | REGRESSION_PREDICTED |
| 03+08 | function_class_signatures+assignment_expression_operations | 23.2143 | 60.7143 | 83.9286 | 82.1776 | REGRESSION_PREDICTED |
| 03+09 | function_class_signatures+comments | 23.2143 | 1.7857 | 25.0000 | 21.7822 | REGRESSION_PREDICTED |
| 03+10 | function_class_signatures+blank_lines | 23.2143 | 5.3571 | 28.5714 | 25.4426 | REGRESSION_PREDICTED |
| 03+11 | function_class_signatures+whitespace_formatting | 23.2143 | 3.5714 | 26.7857 | 23.6124 | REGRESSION_PREDICTED |
| 04+05 | conditional_headers+loop_headers | 26.7857 | 23.2143 | 50.0000 | 47.4045 | REGRESSION_PREDICTED |
| 04+06 | conditional_headers+io_statements | 26.7857 | 12.5000 | 39.2857 | 36.4235 | REGRESSION_PREDICTED |
| 04+07 | conditional_headers+return_control_transfer | 26.7857 | 19.6429 | 46.4286 | 43.7442 | REGRESSION_PREDICTED |
| 04+08 | conditional_headers+assignment_expression_operations | 26.7857 | 60.7143 | 87.5000 | 85.8379 | REGRESSION_PREDICTED |
| 04+09 | conditional_headers+comments | 26.7857 | 1.7857 | 28.5714 | 25.4426 | REGRESSION_PREDICTED |
| 04+10 | conditional_headers+blank_lines | 26.7857 | 5.3571 | 32.1429 | 29.1029 | REGRESSION_PREDICTED |
| 04+11 | conditional_headers+whitespace_formatting | 26.7857 | 3.5714 | 30.3571 | 27.2727 | REGRESSION_PREDICTED |
| 05+06 | loop_headers+io_statements | 23.2143 | 12.5000 | 35.7143 | 26.7857 | MEASURED |
| 05+07 | loop_headers+return_control_transfer | 23.2143 | 19.6429 | 42.8571 | 40.0839 | REGRESSION_PREDICTED |
| 05+08 | loop_headers+assignment_expression_operations | 23.2143 | 60.7143 | 83.9286 | 82.1776 | REGRESSION_PREDICTED |
| 05+09 | loop_headers+comments | 23.2143 | 1.7857 | 25.0000 | 21.7822 | REGRESSION_PREDICTED |
| 05+10 | loop_headers+blank_lines | 23.2143 | 5.3571 | 28.5714 | 25.4426 | REGRESSION_PREDICTED |
| 05+11 | loop_headers+whitespace_formatting | 23.2143 | 3.5714 | 26.7857 | 23.6124 | REGRESSION_PREDICTED |
| 06+07 | io_statements+return_control_transfer | 12.5000 | 19.6429 | 32.1429 | 28.5714 | MEASURED |
| 06+08 | io_statements+assignment_expression_operations | 12.5000 | 60.7143 | 73.2143 | 71.1966 | REGRESSION_PREDICTED |
| 06+09 | io_statements+comments | 12.5000 | 1.7857 | 14.2857 | 10.8013 | REGRESSION_PREDICTED |
| 06+10 | io_statements+blank_lines | 12.5000 | 5.3571 | 17.8571 | 8.9286 | MEASURED |
| 06+11 | io_statements+whitespace_formatting | 12.5000 | 3.5714 | 16.0714 | 12.6314 | REGRESSION_PREDICTED |
| 07+08 | return_control_transfer+assignment_expression_operations | 19.6429 | 60.7143 | 80.3571 | 78.5172 | REGRESSION_PREDICTED |
| 07+09 | return_control_transfer+comments | 19.6429 | 1.7857 | 21.4286 | 18.1219 | REGRESSION_PREDICTED |
| 07+10 | return_control_transfer+blank_lines | 19.6429 | 5.3571 | 25.0000 | 26.7857 | MEASURED |
| 07+11 | return_control_transfer+whitespace_formatting | 19.6429 | 3.5714 | 23.2143 | 19.9521 | REGRESSION_PREDICTED |
| 08+09 | assignment_expression_operations+comments | 60.7143 | 1.7857 | 62.5000 | 60.2156 | REGRESSION_PREDICTED |
| 08+10 | assignment_expression_operations+blank_lines | 60.7143 | 5.3571 | 66.0714 | 63.8759 | REGRESSION_PREDICTED |
| 08+11 | assignment_expression_operations+whitespace_formatting | 60.7143 | 3.5714 | 64.2857 | 62.0458 | REGRESSION_PREDICTED |
| 09+10 | comments+blank_lines | 1.7857 | 5.3571 | 7.1429 | 3.4806 | REGRESSION_PREDICTED |
| 09+11 | comments+whitespace_formatting | 1.7857 | 3.5714 | 5.3571 | 1.6505 | REGRESSION_PREDICTED |
| 10+11 | blank_lines+whitespace_formatting | 5.3571 | 3.5714 | 8.9286 | 5.3108 | REGRESSION_PREDICTED |

## Audit

```
total_pairs                  = 55
previously_measured          = 11
newly_measured               = 0
total_measured               = 11
regression_predicted         = 44
measured_plus_predicted      = 55
new_qwen_generations         = 0
previous_11_rerun            = 0
unexecuted_pairs_executed    = 0
duplicate_pairs              = 0
missing_pairs                = 0
beta_calculations            = 0
models_fitted                = 1
predictions_out_of_range     = 0
measured_values_overwritten  = 0
raw_predictions_retained     = True
```

## Final answer

1. **11/55** pairs (20.000%) were actually measured, on the executed 56-task benchmark.
2. **44/55** pairs were estimated with one simple linear regression and were never executed.
3. Regression equation: **E_hat(i,j) = -3.840011 + 1.024890 (e_i + e_j)**
4. R^2 = **0.959005**, MAE = **3.592172 pp**, RMSE = **4.216691 pp**
5. LOOCV MAE = **4.232841 pp**, LOOCV RMSE = **4.897737 pp**
6. Final 55-pair table: `/ourdisk/hpc/synergy/research6302/dont_archive/qwen_pair35_regression/predictions/qwen_all_55_pair_errors.csv`

FINAL QWEN PAIR SIMPLE LINEAR REGRESSION (20% MEASURED): PASS
