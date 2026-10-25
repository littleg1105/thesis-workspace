# Raw Results: qwen3.6 Cross-Model Sub-Test (COMPLETE, N=10, all 10 projects)

**Status update 2026-05-17: the qwen3.6 sub-test is now complete across all 10 hand-curated projects at N=10.**

Run timestamps: all reports were generated between 2026-05-15 and 2026-05-16 (the 7 newly added projects). Compare to the qwen3 N=20 baseline reports in `60_results_path_a_reports.md` (executed 2026-05-04 / 2026-05-05).

**Headline finding:** 6 of 10 per-project verdicts shifted under the model swap. See `62_qwen36_subtest_results_synthesis.md` for the full cross-model comparison and interpretation.

Quick comparison table (per-run sensitivity test verdict at p<0.05):

| Project | qwen3 N=20 | qwen3.6 N=10 | Shift |
|---|---|---|---|
| mastodon | ⭐+++ d_z=+1.69, p=0.0002 | ns d_z=+0.30, p=0.375 | ✗ verdict lost |
| keycloak | ⭐+++ d_z=+1.54, p=0.0002 | ns d_z=-0.01, p=0.922 | ✗ verdict lost (the anchor!) |
| gitlab | ⭐++ d_z=+1.10, p=0.0019 | ⭐+++ d_z=+1.16, p=0.037 | ✓ survived (strengthened) |
| nextcloud | ⭐++ d_z=+0.90, p=0.0028 | ⭐+++ d_z=+1.28, p=0.002 | ✓ survived (strengthened) |
| discourse | ns | ns | ✓ unchanged |
| grafana | ns | ns | ✓ unchanged |
| bitwarden | ns | ns | ✓ unchanged |
| joomla | ns | ns | ✓ unchanged |
| strapi | ⭐− d_z=-0.71, p=0.036 | ns d_z=+0.13, p=0.875 | ✗ verdict lost (sign-flipped) |
| mattermost | ⭐−− d_z=-0.99, p=0.0007 | ns d_z=+0.16, p=0.688 | ✗ verdict lost (sign-flipped) |

---

## bitwarden/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_06-22-29/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T06:22:29.967297",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/bitwarden/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.05026406735208999,
      "std": 0.025969814327102363,
      "min": 0.0,
      "max": 0.09090909090909091,
      "values": [
        0.06896551724137931,
        0.0,
        0.0625,
        0.03571428571428571,
        0.06060606060606061,
        0.06451612903225806,
        0.09090909090909091,
        0.030303030303030304,
        0.030303030303030304,
        0.058823529411764705
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.09666666666666665,
      "std": 0.04969988808006983,
      "min": 0.0,
      "max": 0.16666666666666666,
      "values": [
        0.1111111111111111,
        0.0,
        0.13333333333333333,
        0.05555555555555555,
        0.125,
        0.125,
        0.16666666666666666,
        0.0625,
        0.0625,
        0.125
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.06597097747517139,
      "std": 0.03388643659777962,
      "min": 0.0,
      "max": 0.11764705882352942,
      "values": [
        0.0851063829787234,
        0.0,
        0.0851063829787234,
        0.043478260869565216,
        0.0816326530612245,
        0.0851063829787234,
        0.11764705882352942,
        0.04081632653061225,
        0.04081632653061225,
        0.07999999999999999
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7141224198812939,
      "std": 0.018884808041926052,
      "min": 0.6818181818181818,
      "max": 0.7441860465116279,
      "values": [
        0.7105263157894737,
        0.7441860465116279,
        0.6818181818181818,
        0.7297297297297297,
        0.7045454545454546,
        0.6904761904761905,
        0.7142857142857143,
        0.7272727272727273,
        0.7272727272727273,
        0.7111111111111111
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.07339838322596944,
      "std": 0.03277531520391184,
      "min": 0.037037037037037035,
      "max": 0.14814814814814814,
      "values": [
        0.1,
        0.07407407407407407,
        0.041666666666666664,
        0.041666666666666664,
        0.037037037037037035,
        0.14814814814814814,
        0.06896551724137931,
        0.07692307692307693,
        0.07407407407407407,
        0.07142857142857142
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.15567765567765565,
      "std": 0.06728857857126337,
      "min": 0.07142857142857142,
      "max": 0.3076923076923077,
      "values": [
        0.21428571428571427,
        0.16666666666666666,
        0.1,
        0.1,
        0.07142857142857142,
        0.3076923076923077,
        0.13333333333333333,
        0.16666666666666666,
        0.14285714285714285,
        0.15384615384615385
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.09966494855794863,
      "std": 0.044051045019320965,
      "min": 0.04878048780487805,
      "max": 0.2,
      "values": [
        0.13636363636363638,
        0.10256410256410256,
        0.058823529411764705,
        0.058823529411764705,
        0.04878048780487805,
        0.2,
        0.09090909090909091,
        0.10526315789473684,
        0.0975609756097561,
        0.0975609756097561
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.6044021959322583,
      "std": 0.03697580703987059,
      "min": 0.5609756097560976,
      "max": 0.6585365853658537,
      "values": [
        0.627906976744186,
        0.5952380952380952,
        0.5609756097560976,
        0.5609756097560976,
        0.65,
        0.5609756097560976,
        0.6585365853658537,
        0.5853658536585366,
        0.625,
        0.6190476190476191
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 7.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.7583212889841071,
    "sensitivity_p_value": 0.47301215416013553,
    "shapiro_wilk_p": 0.002810410255127965,
    "d_z": 0.2681070628793929,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 7.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.7988593166769286,
    "sensitivity_p_value": 0.450621958470812,
    "shapiro_wilk_p": 0.00016109440782730171,
    "d_z": 0.2824394200181539,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 6.0,
    "primary_p_value": 0.8125,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.749147059716763,
    "sensitivity_p_value": 0.478182165445297,
    "shapiro_wilk_p": 0.021721831722833183,
    "d_z": 0.2648634830158433,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 12.0,
    "primary_p_value": 0.130859375,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 2.0057911712918175,
    "sensitivity_p_value": 0.07584123507689958,
    "shapiro_wilk_p": 0.3909781753817468,
    "d_z": 0.6342868611939082,
    "d_z_interpretation": "medium",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "BW-US-001": [
        0.2222222222222222,
        0.0,
        0.0,
        0.0,
        0.28571428571428575,
        0.2222222222222222,
        0.25,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-002": [
        0.28571428571428575,
        0.0,
        0.22222222222222224,
        0.22222222222222224,
        0.0,
        0.22222222222222224,
        0.22222222222222224,
        0.22222222222222224,
        0.25,
        0.28571428571428575
      ],
      "BW-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.33333333333333337,
        0.0,
        0.3333333333333333,
        0.0,
        0.0,
        0.28571428571428575
      ],
      "BW-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-008": [
        0.0,
        0.0,
        0.28571428571428575,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "BW-US-001": [
        0.0,
        0.4,
        0.0,
        0.0,
        0.0,
        0.5714285714285715,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-002": [
        0.28571428571428575,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.22222222222222224,
        0.22222222222222224,
        0.22222222222222224,
        0.22222222222222224
      ],
      "BW-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-004": [
        0.25,
        0.0,
        0.0,
        0.0,
        0.0,
        0.28571428571428575,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-005": [
        0.4,
        0.4,
        0.4,
        0.5,
        0.3333333333333333,
        0.4,
        0.28571428571428575,
        0.4,
        0.3333333333333333,
        0.4
      ],
      "BW-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "BW-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

## discourse/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_18-30-01/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T18:30:01.018667",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/discourse/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/discourse/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.07319138108611793,
      "std": 0.01299859642052575,
      "min": 0.05128205128205128,
      "max": 0.08571428571428572,
      "values": [
        0.08108108108108109,
        0.08108108108108109,
        0.07894736842105263,
        0.05714285714285714,
        0.08108108108108109,
        0.08108108108108109,
        0.07894736842105263,
        0.05128205128205128,
        0.05555555555555555,
        0.08571428571428572
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.16345588235294117,
      "std": 0.026573885132849286,
      "min": 0.11764705882352941,
      "max": 0.2,
      "values": [
        0.16666666666666666,
        0.17647058823529413,
        0.16666666666666666,
        0.13333333333333333,
        0.1875,
        0.17647058823529413,
        0.17647058823529413,
        0.11764705882352941,
        0.13333333333333333,
        0.2
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.10106143886943,
      "std": 0.017345919285870415,
      "min": 0.07142857142857141,
      "max": 0.12000000000000001,
      "values": [
        0.1090909090909091,
        0.11111111111111113,
        0.10714285714285714,
        0.08,
        0.11320754716981132,
        0.11111111111111113,
        0.10909090909090909,
        0.07142857142857141,
        0.0784313725490196,
        0.12000000000000001
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7532425083396406,
      "std": 0.023035391565818283,
      "min": 0.7111111111111111,
      "max": 0.7872340425531915,
      "values": [
        0.7727272727272727,
        0.7555555555555555,
        0.7777777777777778,
        0.7333333333333333,
        0.7391304347826086,
        0.7555555555555555,
        0.7608695652173914,
        0.7872340425531915,
        0.7391304347826086,
        0.7111111111111111
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.05787734221001576,
      "std": 0.025781144629537248,
      "min": 0.03225806451612903,
      "max": 0.10714285714285714,
      "values": [
        0.06451612903225806,
        0.03225806451612903,
        0.0625,
        0.10714285714285714,
        0.06451612903225806,
        0.06060606060606061,
        0.03225806451612903,
        0.03225806451612903,
        0.08823529411764706,
        0.034482758620689655
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.11491681692920083,
      "std": 0.052555631629039444,
      "min": 0.0625,
      "max": 0.23076923076923078,
      "values": [
        0.125,
        0.07142857142857142,
        0.125,
        0.23076923076923078,
        0.125,
        0.11764705882352941,
        0.0625,
        0.0625,
        0.15789473684210525,
        0.07142857142857142
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.07691575652053702,
      "std": 0.034419410408075925,
      "min": 0.0425531914893617,
      "max": 0.14634146341463414,
      "values": [
        0.0851063829787234,
        0.044444444444444446,
        0.08333333333333333,
        0.14634146341463414,
        0.0851063829787234,
        0.08,
        0.0425531914893617,
        0.0425531914893617,
        0.11320754716981131,
        0.046511627906976744
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7252090592334495,
      "std": 0.04150154650624247,
      "min": 0.625,
      "max": 0.775,
      "values": [
        0.725,
        0.7142857142857143,
        0.7317073170731707,
        0.625,
        0.725,
        0.7560975609756098,
        0.75,
        0.75,
        0.775,
        0.7
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.294973876756968,
    "sensitivity_p_value": 0.7765703987033704,
    "shapiro_wilk_p": 0.1590647209217234,
    "d_z": -0.10428901426386851,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.3955054753168234,
    "sensitivity_p_value": 0.7042464187275211,
    "shapiro_wilk_p": 0.01732071255360071,
    "d_z": -0.13983230179646727,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.012743823530054063,
    "sensitivity_p_value": 0.9901877773130259,
    "shapiro_wilk_p": 0.2372632633036375,
    "d_z": -0.004505622018172957,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 13.0,
    "primary_p_value": 0.16015625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -1.7175885819511074,
    "sensitivity_p_value": 0.11999819270302112,
    "shapiro_wilk_p": 0.07577508609483419,
    "d_z": -0.5431492002064272,
    "d_z_interpretation": "medium",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "DC-US-001": [
        0.4444444444444444,
        0.25,
        0.4,
        0.25,
        0.4,
        0.28571428571428575,
        0.4,
        0.25,
        0.25,
        0.4444444444444444
      ],
      "DC-US-002": [
        0.0,
        0.5,
        0.0,
        0.3333333333333333,
        0.0,
        0.3333333333333333,
        0.0,
        0.3333333333333333,
        0.0,
        0.0
      ],
      "DC-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-006": [
        0.2222222222222222,
        0.0,
        0.25,
        0.0,
        0.2222222222222222,
        0.2222222222222222,
        0.25,
        0.0,
        0.2222222222222222,
        0.25
      ],
      "DC-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "DC-US-001": [
        0.4,
        0.0,
        0.4,
        0.0,
        0.4,
        0.28571428571428575,
        0.0,
        0.28571428571428575,
        0.28571428571428575,
        0.4
      ],
      "DC-US-002": [
        0.0,
        0.5,
        0.0,
        0.5,
        0.0,
        0.3333333333333333,
        0.3333333333333333,
        0.0,
        0.3333333333333333,
        0.0
      ],
      "DC-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-006": [
        0.25,
        0.0,
        0.28571428571428575,
        0.3333333333333333,
        0.25,
        0.0,
        0.0,
        0.0,
        0.25,
        0.0
      ],
      "DC-US-007": [
        0.0,
        0.0,
        0.0,
        0.3333333333333333,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "DC-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

## gitlab/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_22-22-04/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T22:22:04.281177",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/gitlab/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/gitlab/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.00978494623655914,
      "std": 0.015757977997901282,
      "min": 0.0,
      "max": 0.03333333333333333,
      "values": [
        0.0,
        0.0,
        0.0,
        0.03225806451612903,
        0.0,
        0.0,
        0.0,
        0.0,
        0.03333333333333333,
        0.03225806451612903
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.025757575757575757,
      "std": 0.0415248581638272,
      "min": 0.0,
      "max": 0.09090909090909091,
      "values": [
        0.0,
        0.0,
        0.0,
        0.08333333333333333,
        0.0,
        0.0,
        0.0,
        0.0,
        0.09090909090909091,
        0.08333333333333333
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.014180374361883153,
      "std": 0.022840920591401644,
      "min": 0.0,
      "max": 0.04878048780487805,
      "values": [
        0.0,
        0.0,
        0.0,
        0.046511627906976744,
        0.0,
        0.0,
        0.0,
        0.0,
        0.04878048780487805,
        0.046511627906976744
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.6988571764153161,
      "std": 0.030764157537005638,
      "min": 0.6590909090909091,
      "max": 0.7727272727272727,
      "values": [
        0.7727272727272727,
        0.6976744186046512,
        0.6888888888888889,
        0.6976744186046512,
        0.6818181818181818,
        0.6976744186046512,
        0.7209302325581395,
        0.6590909090909091,
        0.6744186046511628,
        0.6976744186046512
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.04213734958034179,
      "std": 0.02224140433840258,
      "min": 0.0,
      "max": 0.06896551724137931,
      "values": [
        0.06060606060606061,
        0.03125,
        0.030303030303030304,
        0.0,
        0.034482758620689655,
        0.06896551724137931,
        0.03125,
        0.03333333333333333,
        0.06666666666666667,
        0.06451612903225806
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.08913784744667097,
      "std": 0.048136523738471416,
      "min": 0.0,
      "max": 0.15384615384615385,
      "values": [
        0.125,
        0.0625,
        0.058823529411764705,
        0.0,
        0.07692307692307693,
        0.15384615384615385,
        0.06666666666666667,
        0.07142857142857142,
        0.14285714285714285,
        0.13333333333333333
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.057202981217716255,
      "std": 0.03040257358806952,
      "min": 0.0,
      "max": 0.09523809523809525,
      "values": [
        0.0816326530612245,
        0.041666666666666664,
        0.04,
        0.0,
        0.04761904761904762,
        0.09523809523809525,
        0.0425531914893617,
        0.045454545454545456,
        0.09090909090909091,
        0.08695652173913043
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7295121951219512,
      "std": 0.04133288876709486,
      "min": 0.675,
      "max": 0.8,
      "values": [
        0.7560975609756098,
        0.775,
        0.8,
        0.6829268292682927,
        0.7,
        0.675,
        0.7560975609756098,
        0.725,
        0.7,
        0.725
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 3.0,
    "primary_p_value": 0.625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.8621879501111511,
    "sensitivity_p_value": 0.41713988993485995,
    "shapiro_wilk_p": 0.031150358007138453,
    "d_z": 0.3048294730904618,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 3.0,
    "primary_p_value": 0.625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.7045800646923647,
    "sensitivity_p_value": 0.5038317575722006,
    "shapiro_wilk_p": 0.08562201556580774,
    "d_z": 0.24910667081641372,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 3.0,
    "primary_p_value": 0.625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.9153264819640966,
    "sensitivity_p_value": 0.39046157736173104,
    "shapiro_wilk_p": 0.02072092957372734,
    "d_z": 0.32361678119821935,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 7.0,
    "primary_p_value": 0.037109375,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 3.6832568889363704,
    "sensitivity_p_value": 0.005049898669590557,
    "shapiro_wilk_p": 0.005729601524170915,
    "d_z": 1.1647480976544768,
    "d_z_interpretation": "large",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "GL-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.4
      ],
      "GL-US-004": [
        0.0,
        0.0,
        0.0,
        0.5,
        0.0,
        0.0,
        0.0,
        0.0,
        0.5,
        0.0
      ],
      "GL-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "GL-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-005": [
        0.3333333333333333,
        0.3333333333333333,
        0.3333333333333333,
        0.0,
        0.3333333333333333,
        0.3333333333333333,
        0.3333333333333333,
        0.3333333333333333,
        0.3333333333333333,
        0.5
      ],
      "GL-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GL-US-007": [
        0.3333333333333333,
        0.0,
        0.0,
        0.0,
        0.0,
        0.5,
        0.0,
        0.0,
        0.3333333333333333,
        0.25
      ],
      "GL-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

## grafana/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_12-06-59/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T12:06:59.224003",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/grafana/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/grafana/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.05897435572358173,
      "std": 0.015978721698755312,
      "min": 0.02702702702702703,
      "max": 0.08333333333333333,
      "values": [
        0.08333333333333333,
        0.08333333333333333,
        0.05405405405405406,
        0.05263157894736842,
        0.058823529411764705,
        0.05555555555555555,
        0.02702702702702703,
        0.06060606060606061,
        0.05555555555555555,
        0.058823529411764705
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.15086726998491704,
      "std": 0.04071790005284862,
      "min": 0.0625,
      "max": 0.21428571428571427,
      "values": [
        0.21428571428571427,
        0.1875,
        0.14285714285714285,
        0.11764705882352941,
        0.15384615384615385,
        0.15384615384615385,
        0.0625,
        0.16666666666666666,
        0.16666666666666666,
        0.14285714285714285
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.08465737013130151,
      "std": 0.022624340188273,
      "min": 0.03773584905660377,
      "max": 0.12,
      "values": [
        0.12,
        0.11538461538461539,
        0.0784313725490196,
        0.07272727272727272,
        0.0851063829787234,
        0.0816326530612245,
        0.03773584905660377,
        0.08888888888888888,
        0.08333333333333333,
        0.08333333333333333
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7371082471336866,
      "std": 0.03747078077943924,
      "min": 0.6888888888888889,
      "max": 0.8,
      "values": [
        0.717391304347826,
        0.75,
        0.7446808510638298,
        0.8,
        0.7111111111111111,
        0.723404255319149,
        0.8,
        0.6888888888888889,
        0.7083333333333334,
        0.7272727272727273
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.08282778052064185,
      "std": 0.0442296773357312,
      "min": 0.03225806451612903,
      "max": 0.16129032258064516,
      "values": [
        0.16129032258064516,
        0.06666666666666667,
        0.058823529411764705,
        0.15151515151515152,
        0.03333333333333333,
        0.1,
        0.09090909090909091,
        0.06896551724137931,
        0.03225806451612903,
        0.06451612903225806
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.17084796739208502,
      "std": 0.08853585809581087,
      "min": 0.06666666666666667,
      "max": 0.3333333333333333,
      "values": [
        0.3333333333333333,
        0.14285714285714285,
        0.1111111111111111,
        0.29411764705882354,
        0.07142857142857142,
        0.21428571428571427,
        0.1875,
        0.15384615384615385,
        0.06666666666666667,
        0.13333333333333333
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.11151635114368033,
      "std": 0.05893370692654938,
      "min": 0.043478260869565216,
      "max": 0.21739130434782605,
      "values": [
        0.21739130434782605,
        0.09090909090909091,
        0.07692307692307691,
        0.19999999999999998,
        0.045454545454545456,
        0.13636363636363638,
        0.12244897959183672,
        0.09523809523809525,
        0.043478260869565216,
        0.08695652173913043
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.713170731707317,
      "std": 0.043167210059536464,
      "min": 0.65,
      "max": 0.8,
      "values": [
        0.65,
        0.7,
        0.8,
        0.7,
        0.725,
        0.675,
        0.7317073170731707,
        0.675,
        0.75,
        0.725
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 0.3125,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 1.0354409637153572,
    "sensitivity_p_value": 0.3349029592471898,
    "shapiro_wilk_p": 0.410085631191155,
    "d_z": 0.3660836634807315,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 6.0,
    "primary_p_value": 0.4375,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.8113225834784213,
    "sensitivity_p_value": 0.4438879411720814,
    "shapiro_wilk_p": 0.9679683694166806,
    "d_z": 0.28684585025369025,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 6.0,
    "primary_p_value": 0.4375,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 1.0534191184527286,
    "sensitivity_p_value": 0.3271467916992222,
    "shapiro_wilk_p": 0.2821505464344712,
    "d_z": 0.37243990104473973,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 16.0,
    "primary_p_value": 0.275390625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 1.4143572978350414,
    "sensitivity_p_value": 0.1909062218397806,
    "shapiro_wilk_p": 0.24837696524633718,
    "d_z": 0.44725904864398663,
    "d_z_interpretation": "small",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "GR-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-002": [
        0.4,
        0.5,
        0.4,
        0.5,
        0.0,
        0.5,
        0.0,
        0.4,
        0.4,
        0.0
      ],
      "GR-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-005": [
        0.25,
        0.0,
        0.0,
        0.0,
        0.2222222222222222,
        0.0,
        0.0,
        0.0,
        0.0,
        0.28571428571428575
      ],
      "GR-US-006": [
        0.0,
        0.2222222222222222,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.2222222222222222
      ],
      "GR-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-008": [
        0.25,
        0.25,
        0.2222222222222222,
        0.2222222222222222,
        0.25,
        0.25,
        0.25,
        0.25,
        0.2222222222222222,
        0.0
      ]
    },
    "rag": {
      "GR-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-002": [
        0.6666666666666666,
        0.5,
        0.3333333333333333,
        0.5,
        0.0,
        0.5,
        0.0,
        0.5,
        0.0,
        0.5
      ],
      "GR-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-004": [
        0.0,
        0.25,
        0.0,
        0.0,
        0.0,
        0.0,
        0.25,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-005": [
        0.5,
        0.0,
        0.0,
        0.6666666666666666,
        0.5,
        0.0,
        0.5714285714285715,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-006": [
        0.25,
        0.0,
        0.25,
        0.25,
        0.0,
        0.25,
        0.0,
        0.25,
        0.25,
        0.0
      ],
      "GR-US-007": [
        0.5,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "GR-US-008": [
        0.0,
        0.0,
        0.0,
        0.25,
        0.0,
        0.25,
        0.0,
        0.0,
        0.0,
        0.25
      ]
    }
  }
}
```

---

## joomla/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_14-14-32/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T14:14:32.904853",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/joomla/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/joomla/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.07740643378640812,
      "std": 0.01838584252683804,
      "min": 0.05,
      "max": 0.10526315789473684,
      "values": [
        0.07692307692307693,
        0.08108108108108109,
        0.07317073170731707,
        0.075,
        0.05,
        0.075,
        0.10526315789473684,
        0.05128205128205128,
        0.08108108108108109,
        0.10526315789473684
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.16245184038527694,
      "std": 0.03279722734536991,
      "min": 0.11764705882352941,
      "max": 0.2222222222222222,
      "values": [
        0.15,
        0.16666666666666666,
        0.15789473684210525,
        0.16666666666666666,
        0.11764705882352941,
        0.15,
        0.2222222222222222,
        0.125,
        0.15789473684210525,
        0.21052631578947367
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.10474876887239618,
      "std": 0.02362003486283285,
      "min": 0.07017543859649122,
      "max": 0.14285714285714285,
      "values": [
        0.1016949152542373,
        0.1090909090909091,
        0.09999999999999999,
        0.10344827586206896,
        0.07017543859649122,
        0.1,
        0.14285714285714285,
        0.07272727272727274,
        0.10714285714285714,
        0.14035087719298245
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7720428889605907,
      "std": 0.021442796390635597,
      "min": 0.7391304347826086,
      "max": 0.8043478260869565,
      "values": [
        0.8,
        0.7555555555555555,
        0.7916666666666666,
        0.7708333333333334,
        0.7755102040816326,
        0.8043478260869565,
        0.7391304347826086,
        0.7551020408163265,
        0.7727272727272727,
        0.7555555555555555
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.07194339025932953,
      "std": 0.01359707110983713,
      "min": 0.058823529411764705,
      "max": 0.0967741935483871,
      "values": [
        0.06666666666666667,
        0.08823529411764706,
        0.0967741935483871,
        0.08823529411764706,
        0.058823529411764705,
        0.0625,
        0.06666666666666667,
        0.0625,
        0.06451612903225806,
        0.06451612903225806
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.14592849960497017,
      "std": 0.02797545636405571,
      "min": 0.1111111111111111,
      "max": 0.2,
      "values": [
        0.15384615384615385,
        0.16666666666666666,
        0.2,
        0.17647058823529413,
        0.125,
        0.125,
        0.125,
        0.1111111111111111,
        0.14285714285714285,
        0.13333333333333333
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.09626249783312771,
      "std": 0.018027343494569543,
      "min": 0.07999999999999999,
      "max": 0.13043478260869568,
      "values": [
        0.09302325581395349,
        0.11538461538461539,
        0.13043478260869568,
        0.11764705882352942,
        0.07999999999999999,
        0.08333333333333333,
        0.08695652173913045,
        0.08,
        0.08888888888888889,
        0.08695652173913043
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7033308164703513,
      "std": 0.03243378992795126,
      "min": 0.6511627906976745,
      "max": 0.75,
      "values": [
        0.6511627906976745,
        0.7380952380952381,
        0.6666666666666666,
        0.7209302325581395,
        0.7272727272727273,
        0.7142857142857143,
        0.7,
        0.75,
        0.6744186046511628,
        0.6904761904761905
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 0.625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.5564932395945656,
    "sensitivity_p_value": 0.5952079797352652,
    "shapiro_wilk_p": 0.44489494780372124,
    "d_z": -0.19675007170089376,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 0.625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.8591550854023591,
    "sensitivity_p_value": 0.41870157292528787,
    "shapiro_wilk_p": 0.5953538773588933,
    "d_z": -0.30375719348945773,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 6.0,
    "primary_p_value": 0.8125,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.46389110815780604,
    "sensitivity_p_value": 0.6568060665391122,
    "shapiro_wilk_p": 0.32369787798637384,
    "d_z": -0.16401027415526345,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 20.0,
    "primary_p_value": 0.4921875,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.9449459925843582,
    "sensitivity_p_value": 0.3693622135654562,
    "shapiro_wilk_p": 0.28909577918293655,
    "d_z": -0.2988181602415151,
    "d_z_interpretation": "small",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "JM-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-002": [
        0.0,
        0.25,
        0.2222222222222222,
        0.25,
        0.2222222222222222,
        0.0,
        0.25,
        0.0,
        0.0,
        0.25
      ],
      "JM-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-005": [
        0.28571428571428575,
        0.0,
        0.28571428571428575,
        0.0,
        0.0,
        0.28571428571428575,
        0.4,
        0.0,
        0.3333333333333333,
        0.3333333333333333
      ],
      "JM-US-006": [
        0.2222222222222222,
        0.4,
        0.4,
        0.33333333333333337,
        0.4,
        0.4,
        0.4,
        0.4,
        0.28571428571428575,
        0.4
      ],
      "JM-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-008": [
        0.2222222222222222,
        0.28571428571428575,
        0.0,
        0.33333333333333337,
        0.0,
        0.2222222222222222,
        0.28571428571428575,
        0.25,
        0.2222222222222222,
        0.2222222222222222
      ]
    },
    "rag": {
      "JM-US-001": [
        0.0,
        0.0,
        0.0,
        0.25,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-002": [
        0.0,
        0.25,
        0.25,
        0.0,
        0.0,
        0.25,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-006": [
        0.28571428571428575,
        0.2222222222222222,
        0.4,
        0.4,
        0.28571428571428575,
        0.28571428571428575,
        0.25,
        0.3333333333333333,
        0.4,
        0.4
      ],
      "JM-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "JM-US-008": [
        0.5,
        0.3333333333333333,
        0.3333333333333333,
        0.28571428571428575,
        0.4,
        0.0,
        0.3333333333333333,
        0.3333333333333333,
        0.5,
        0.3333333333333333
      ]
    }
  }
}
```

---

## keycloak/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_08-33-36/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T08:33:36.638848",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/keycloak/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.0332706965973095,
      "std": 0.021193659026357756,
      "min": 0.0,
      "max": 0.06060606060606061,
      "values": [
        0.06060606060606061,
        0.030303030303030304,
        0.0,
        0.0,
        0.03225806451612903,
        0.03333333333333333,
        0.05714285714285714,
        0.03225806451612903,
        0.05555555555555555,
        0.03125
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.07231532356532355,
      "std": 0.04543973882314691,
      "min": 0.0,
      "max": 0.13333333333333333,
      "values": [
        0.13333333333333333,
        0.0625,
        0.0,
        0.0,
        0.07142857142857142,
        0.07692307692307693,
        0.125,
        0.07142857142857142,
        0.1111111111111111,
        0.07142857142857142
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.04555338841524701,
      "std": 0.028871480790639826,
      "min": 0.0,
      "max": 0.08333333333333333,
      "values": [
        0.08333333333333333,
        0.04081632653061225,
        0.0,
        0.0,
        0.044444444444444446,
        0.046511627906976744,
        0.0784313725490196,
        0.044444444444444446,
        0.07407407407407407,
        0.043478260869565216
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7077997364953886,
      "std": 0.03223136146306343,
      "min": 0.6590909090909091,
      "max": 0.7555555555555555,
      "values": [
        0.6888888888888889,
        0.7272727272727273,
        0.75,
        0.7272727272727273,
        0.6818181818181818,
        0.6590909090909091,
        0.717391304347826,
        0.6818181818181818,
        0.7555555555555555,
        0.6888888888888889
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.03385582378421644,
      "std": 0.015800905222536497,
      "min": 0.0,
      "max": 0.06666666666666667,
      "values": [
        0.034482758620689655,
        0.06666666666666667,
        0.03333333333333333,
        0.03333333333333333,
        0.03125,
        0.037037037037037035,
        0.034482758620689655,
        0.03571428571428571,
        0.0,
        0.03225806451612903
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.06761177547942254,
      "std": 0.03420759652519817,
      "min": 0.0,
      "max": 0.14285714285714285,
      "values": [
        0.07692307692307693,
        0.14285714285714285,
        0.0625,
        0.06666666666666667,
        0.058823529411764705,
        0.07142857142857142,
        0.06666666666666667,
        0.07142857142857142,
        0.0,
        0.058823529411764705
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.04507879179178982,
      "std": 0.02158198485845537,
      "min": 0.0,
      "max": 0.09090909090909091,
      "values": [
        0.04761904761904762,
        0.09090909090909091,
        0.04347826086956522,
        0.04444444444444444,
        0.04081632653061224,
        0.04878048780487805,
        0.045454545454545456,
        0.047619047619047616,
        0.0,
        0.041666666666666664
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.687567052913054,
      "std": 0.0342214966001126,
      "min": 0.65,
      "max": 0.7380952380952381,
      "values": [
        0.6511627906976745,
        0.6511627906976745,
        0.7073170731707317,
        0.6904761904761905,
        0.7380952380952381,
        0.65,
        0.6829268292682927,
        0.6585365853658537,
        0.7142857142857143,
        0.7317073170731707
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 10.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.18612836736620025,
    "sensitivity_p_value": 0.8576230815270384,
    "shapiro_wilk_p": 0.9397766852792866,
    "d_z": 0.06580631536791054,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 10.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.43732920163315525,
    "sensitivity_p_value": 0.6750474050567228,
    "shapiro_wilk_p": 0.3363258562449061,
    "d_z": 0.15461922204285153,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 10.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.09582294891023567,
    "sensitivity_p_value": 0.9263467561155196,
    "shapiro_wilk_p": 0.8599881433604184,
    "d_z": 0.033878528483859874,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 26.0,
    "primary_p_value": 0.921875,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.03771139770827153,
    "sensitivity_p_value": 0.9707410279640715,
    "shapiro_wilk_p": 0.4254446095545013,
    "d_z": -0.01192539105065921,
    "d_z_interpretation": "negligible",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "KC-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-002": [
        0.28571428571428575,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.28571428571428575,
        0.4
      ],
      "KC-US-003": [
        0.3333333333333333,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.25,
        0.25,
        0.25,
        0.0
      ],
      "KC-US-004": [
        0.0,
        0.2222222222222222,
        0.0,
        0.0,
        0.25,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.4,
        0.3333333333333333,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "KC-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-002": [
        0.28571428571428575,
        0.0,
        0.4,
        0.28571428571428575,
        0.0,
        0.4,
        0.4,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-005": [
        0.0,
        0.4,
        0.0,
        0.0,
        0.4,
        0.0,
        0.0,
        0.0,
        0.0,
        0.5
      ],
      "KC-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "KC-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.25,
        0.0,
        0.0
      ],
      "KC-US-008": [
        0.0,
        0.3333333333333333,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

## mastodon/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_02-18-46/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T02:18:46.504725",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mastodon/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.043258281983314446,
      "std": 0.014793076447510085,
      "min": 0.027777777777777776,
      "max": 0.0625,
      "values": [
        0.058823529411764705,
        0.03225806451612903,
        0.05714285714285714,
        0.027777777777777776,
        0.0625,
        0.029411764705882353,
        0.029411764705882353,
        0.05405405405405406,
        0.02857142857142857,
        0.05263157894736842
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.10474358974358973,
      "std": 0.03604086618281769,
      "min": 0.06666666666666667,
      "max": 0.15384615384615385,
      "values": [
        0.14285714285714285,
        0.07692307692307693,
        0.14285714285714285,
        0.07142857142857142,
        0.15384615384615385,
        0.06666666666666667,
        0.07142857142857142,
        0.125,
        0.07142857142857142,
        0.125
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.0612154512653165,
      "std": 0.02095861484109592,
      "min": 0.04,
      "max": 0.08888888888888889,
      "values": [
        0.08333333333333333,
        0.045454545454545456,
        0.08163265306122448,
        0.04,
        0.08888888888888889,
        0.04081632653061225,
        0.041666666666666664,
        0.07547169811320754,
        0.04081632653061224,
        0.07407407407407407
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7301966647087442,
      "std": 0.0275634313929182,
      "min": 0.6818181818181818,
      "max": 0.7659574468085106,
      "values": [
        0.7111111111111111,
        0.6976744186046512,
        0.717391304347826,
        0.7446808510638298,
        0.6818181818181818,
        0.75,
        0.7333333333333333,
        0.7608695652173914,
        0.7391304347826086,
        0.7659574468085106
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.056116716987128556,
      "std": 0.03607645486755314,
      "min": 0.0,
      "max": 0.125,
      "values": [
        0.034482758620689655,
        0.0,
        0.06451612903225806,
        0.0967741935483871,
        0.06896551724137931,
        0.06666666666666667,
        0.03571428571428571,
        0.03333333333333333,
        0.03571428571428571,
        0.125
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.11642399267399269,
      "std": 0.07149496528822434,
      "min": 0.0,
      "max": 0.25,
      "values": [
        0.07142857142857142,
        0.0,
        0.14285714285714285,
        0.1875,
        0.15384615384615385,
        0.13333333333333333,
        0.07692307692307693,
        0.07142857142857142,
        0.07692307692307693,
        0.25
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.0756869263121903,
      "std": 0.04790142623678589,
      "min": 0.0,
      "max": 0.16666666666666666,
      "values": [
        0.046511627906976744,
        0.0,
        0.08888888888888889,
        0.12765957446808507,
        0.09523809523809525,
        0.08888888888888888,
        0.04878048780487805,
        0.045454545454545456,
        0.04878048780487805,
        0.16666666666666666
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.6939256678281067,
      "std": 0.02480137833589954,
      "min": 0.6585365853658537,
      "max": 0.75,
      "values": [
        0.7,
        0.75,
        0.6904761904761905,
        0.7,
        0.6585365853658537,
        0.7,
        0.675,
        0.7073170731707317,
        0.675,
        0.6829268292682927
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 1.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.878662376957432,
    "sensitivity_p_value": 0.4087304909668391,
    "shapiro_wilk_p": 7.812553501159791e-06,
    "d_z": 0.31065406256004524,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 1.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.7043173944508146,
    "sensitivity_p_value": 0.5039855405717248,
    "shapiro_wilk_p": 8.431533219349336e-05,
    "d_z": -0.24901380286190575,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 0.0,
    "primary_p_value": 0.5,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 1.3777551990869297,
    "sensitivity_p_value": 0.21071102203625033,
    "shapiro_wilk_p": 0.0001145037473489902,
    "d_z": 0.4871100220446949,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 18.0,
    "primary_p_value": 0.375,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.9472832804793119,
    "sensitivity_p_value": 0.36823315258099665,
    "shapiro_wilk_p": 0.19186857354804832,
    "d_z": 0.29955727557107453,
    "d_z_interpretation": "small",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "MT-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-007": [
        0.4,
        0.4,
        0.28571428571428575,
        0.4,
        0.4,
        0.4,
        0.5,
        0.4,
        0.4,
        0.28571428571428575
      ],
      "MT-US-008": [
        0.2222222222222222,
        0.0,
        0.2222222222222222,
        0.0,
        0.3333333333333333,
        0.0,
        0.0,
        0.2222222222222222,
        0.0,
        0.2222222222222222
      ]
    },
    "rag": {
      "MT-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MT-US-007": [
        0.0,
        0.0,
        0.4,
        0.6666666666666666,
        0.5,
        0.5,
        0.5,
        0.5,
        0.0,
        0.7499999999999999
      ],
      "MT-US-008": [
        0.25,
        0.0,
        0.25,
        0.25,
        0.25,
        0.25,
        0.0,
        0.0,
        0.25,
        0.25
      ]
    }
  }
}
```

---

## mattermost/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_04-19-51/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T04:19:51.262857",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/mattermost/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.0143287247331365,
      "std": 0.01979522436409868,
      "min": 0.0,
      "max": 0.05405405405405406,
      "values": [
        0.02857142857142857,
        0.0,
        0.029411764705882353,
        0.0,
        0.0,
        0.05405405405405406,
        0.0,
        0.0,
        0.0,
        0.03125
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.03547619047619048,
      "std": 0.04908394914833125,
      "min": 0.0,
      "max": 0.13333333333333333,
      "values": [
        0.06666666666666667,
        0.0,
        0.07142857142857142,
        0.0,
        0.0,
        0.13333333333333333,
        0.0,
        0.0,
        0.0,
        0.08333333333333333
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.020404428904428906,
      "std": 0.028197674032809324,
      "min": 0.0,
      "max": 0.07692307692307693,
      "values": [
        0.04,
        0.0,
        0.041666666666666664,
        0.0,
        0.0,
        0.07692307692307693,
        0.0,
        0.0,
        0.0,
        0.045454545454545456
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7536895752264812,
      "std": 0.03745491185173099,
      "min": 0.7045454545454546,
      "max": 0.8222222222222222,
      "values": [
        0.7727272727272727,
        0.717391304347826,
        0.75,
        0.7441860465116279,
        0.7272727272727273,
        0.7608695652173914,
        0.8222222222222222,
        0.7333333333333333,
        0.8043478260869565,
        0.7045454545454546
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.0184999322309569,
      "std": 0.015962434932887272,
      "min": 0.0,
      "max": 0.03225806451612903,
      "values": [
        0.0,
        0.0,
        0.029411764705882353,
        0.02857142857142857,
        0.0,
        0.03225806451612903,
        0.03225806451612903,
        0.0,
        0.03125,
        0.03125
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.03905695611577964,
      "std": 0.0339691684992693,
      "min": 0.0,
      "max": 0.07142857142857142,
      "values": [
        0.0,
        0.0,
        0.058823529411764705,
        0.05555555555555555,
        0.0,
        0.07142857142857142,
        0.07142857142857142,
        0.0,
        0.06666666666666667,
        0.06666666666666667
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.025094680719872586,
      "std": 0.02169638947303675,
      "min": 0.0,
      "max": 0.044444444444444446,
      "values": [
        0.0,
        0.0,
        0.03921568627450981,
        0.03773584905660377,
        0.0,
        0.044444444444444446,
        0.044444444444444446,
        0.0,
        0.0425531914893617,
        0.0425531914893617
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7790940766550523,
      "std": 0.03540562138023941,
      "min": 0.7317073170731707,
      "max": 0.8292682926829268,
      "values": [
        0.8048780487804879,
        0.7619047619047619,
        0.8048780487804879,
        0.8292682926829268,
        0.8095238095238095,
        0.7317073170731707,
        0.7317073170731707,
        0.8048780487804879,
        0.7560975609756098,
        0.7560975609756098
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 0.5625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.08701288710628009,
    "sensitivity_p_value": 0.9330980294058899,
    "shapiro_wilk_p": 0.012519982197206292,
    "d_z": -0.030763701261735086,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 0.5625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.15404159684748153,
    "sensitivity_p_value": 0.8819239792168192,
    "shapiro_wilk_p": 0.020941956835279364,
    "d_z": -0.054461928857829245,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 5.0,
    "primary_p_value": 0.5625,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.06094260186090899,
    "sensitivity_p_value": 0.9531084081083258,
    "shapiro_wilk_p": 0.010023892515137581,
    "d_z": -0.02154646351950033,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 11.0,
    "primary_p_value": 0.6875,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.5084176636605451,
    "sensitivity_p_value": 0.6233879636458586,
    "shapiro_wilk_p": 0.13368876665488566,
    "d_z": 0.16077578198287426,
    "d_z_interpretation": "negligible",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "MM-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-002": [
        0.3333333333333333,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.28571428571428575,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-007": [
        0.0,
        0.0,
        0.5,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.28571428571428575
      ],
      "MM-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.28571428571428575,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "MM-US-001": [
        0.0,
        0.0,
        0.28571428571428575,
        0.2222222222222222,
        0.0,
        0.2222222222222222,
        0.28571428571428575,
        0.0,
        0.2222222222222222,
        0.28571428571428575
      ],
      "MM-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "MM-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

## nextcloud/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_16-27-48/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T16:27:48.936763",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/nextcloud/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/nextcloud/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.0353402792876477,
      "std": 0.012655783422685887,
      "min": 0.02564102564102564,
      "max": 0.05405405405405406,
      "values": [
        0.027777777777777776,
        0.05405405405405406,
        0.02702702702702703,
        0.02564102564102564,
        0.05263157894736842,
        0.030303030303030304,
        0.02702702702702703,
        0.02857142857142857,
        0.02631578947368421,
        0.05405405405405406
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.0657275765170502,
      "std": 0.02529309415921087,
      "min": 0.045454545454545456,
      "max": 0.10526315789473684,
      "values": [
        0.05263157894736842,
        0.10526315789473684,
        0.045454545454545456,
        0.047619047619047616,
        0.09523809523809523,
        0.05263157894736842,
        0.05555555555555555,
        0.05,
        0.047619047619047616,
        0.10526315789473684
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.04593361440819069,
      "std": 0.01685568164368879,
      "min": 0.03333333333333333,
      "max": 0.07142857142857144,
      "values": [
        0.03636363636363636,
        0.07142857142857144,
        0.03389830508474577,
        0.03333333333333333,
        0.06779661016949153,
        0.038461538461538464,
        0.03636363636363636,
        0.03636363636363636,
        0.03389830508474576,
        0.07142857142857144
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7730793564802771,
      "std": 0.028843960510324094,
      "min": 0.7441860465116279,
      "max": 0.8181818181818182,
      "values": [
        0.7608695652173914,
        0.7446808510638298,
        0.8181818181818182,
        0.8085106382978723,
        0.782608695652174,
        0.7441860465116279,
        0.75,
        0.7727272727272727,
        0.8043478260869565,
        0.7446808510638298
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.053572238448080886,
      "std": 0.015227306677281111,
      "min": 0.027777777777777776,
      "max": 0.06666666666666667,
      "values": [
        0.03333333333333333,
        0.06666666666666667,
        0.058823529411764705,
        0.0625,
        0.0625,
        0.06451612903225806,
        0.06060606060606061,
        0.034482758620689655,
        0.027777777777777776,
        0.06451612903225806
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.09308688387635755,
      "std": 0.0259401966865436,
      "min": 0.047619047619047616,
      "max": 0.125,
      "values": [
        0.0625,
        0.1111111111111111,
        0.09523809523809523,
        0.10526315789473684,
        0.1111111111111111,
        0.10526315789473684,
        0.10526315789473684,
        0.0625,
        0.047619047619047616,
        0.125
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.06795318631236813,
      "std": 0.01904934407002862,
      "min": 0.03508771929824561,
      "max": 0.0851063829787234,
      "values": [
        0.04347826086956522,
        0.08333333333333334,
        0.07272727272727271,
        0.0784313725490196,
        0.08,
        0.07999999999999999,
        0.07692307692307693,
        0.044444444444444446,
        0.03508771929824561,
        0.0851063829787234
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.7080669755655575,
      "std": 0.04310797654961077,
      "min": 0.6590909090909091,
      "max": 0.7954545454545454,
      "values": [
        0.6744186046511628,
        0.6829268292682927,
        0.7619047619047619,
        0.7142857142857143,
        0.6976744186046512,
        0.7073170731707317,
        0.7209302325581395,
        0.6666666666666666,
        0.7954545454545454,
        0.6590909090909091
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 0.0,
    "primary_p_value": 0.5,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 1.2510418499530405,
    "sensitivity_p_value": 0.25110979036245706,
    "shapiro_wilk_p": 2.9234077526612342e-05,
    "d_z": 0.44231008782497916,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 1.0,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": -0.18755233775398497,
    "sensitivity_p_value": 0.8565482506220722,
    "shapiro_wilk_p": 0.003898984998670741,
    "d_z": -0.06630976492661626,
    "d_z_interpretation": "negligible",
    "n_pairs": 8
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 0.0,
    "primary_p_value": 0.5,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 1.1830752064907606,
    "sensitivity_p_value": 0.27539781712484,
    "shapiro_wilk_p": 1.2432575137662319e-05,
    "d_z": 0.4182802505816459,
    "d_z_interpretation": "small",
    "n_pairs": 8
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 0.0,
    "primary_p_value": 0.001953125,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 4.051478177250776,
    "sensitivity_p_value": 0.0028785313599466126,
    "shapiro_wilk_p": 0.029417630210055546,
    "d_z": 1.2811898930579835,
    "d_z_interpretation": "large",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "NC-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-003": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-004": [
        0.28571428571428575,
        0.5714285714285715,
        0.28571428571428575,
        0.28571428571428575,
        0.5,
        0.5,
        0.28571428571428575,
        0.3333333333333333,
        0.28571428571428575,
        0.4444444444444444
      ],
      "NC-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "NC-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-003": [
        0.0,
        0.0,
        0.0,
        0.22222222222222224,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-004": [
        0.3333333333333333,
        0.5714285714285715,
        0.5714285714285715,
        0.4,
        0.5,
        0.5714285714285715,
        0.5714285714285715,
        0.3333333333333333,
        0.3333333333333333,
        0.5
      ],
      "NC-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "NC-US-008": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

## strapi/results_compare_runs_qwen36_latest_n10/run_comparison_2026-05-16_20-23-12/multi_run_report.json

```json
{
  "n_runs": 10,
  "run_timestamp": "2026-05-16T20:23:12.132331",
  "config": {
    "stories": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/strapi/user_stories.json",
    "ground_truth": "/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/strapi/ground_truth.json",
    "model": "qwen3.6:latest",
    "match_threshold": 0.85,
    "partial_threshold": 0.7,
    "n_runs": 10,
    "pilot": false
  },
  "baseline_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.009108159392789373,
      "std": 0.014685975385874267,
      "min": 0.0,
      "max": 0.03225806451612903,
      "values": [
        0.029411764705882353,
        0.03225806451612903,
        0.0,
        0.029411764705882353,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.0158187134502924,
      "std": 0.02550421730562936,
      "min": 0.0,
      "max": 0.05555555555555555,
      "values": [
        0.05555555555555555,
        0.05263157894736842,
        0.0,
        0.05,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.011549857549857549,
      "std": 0.018610152423673487,
      "min": 0.0,
      "max": 0.039999999999999994,
      "values": [
        0.03846153846153846,
        0.039999999999999994,
        0.0,
        0.03703703703703704,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.8118670586257236,
      "std": 0.028207542180451826,
      "min": 0.75,
      "max": 0.8461538461538461,
      "values": [
        0.8048780487804879,
        0.8108108108108109,
        0.8421052631578947,
        0.8461538461538461,
        0.75,
        0.8157894736842105,
        0.7894736842105263,
        0.8108108108108109,
        0.8378378378378378,
        0.8108108108108109
      ]
    }
  },
  "rag_aggregate": {
    "precision": {
      "metric_name": "precision",
      "mean": 0.013024888765294774,
      "std": 0.022684984691094433,
      "min": 0.0,
      "max": 0.06451612903225806,
      "values": [
        0.03125,
        0.0,
        0.0,
        0.034482758620689655,
        0.0,
        0.0,
        0.06451612903225806,
        0.0,
        0.0,
        0.0
      ]
    },
    "recall": {
      "metric_name": "recall",
      "mean": 0.01883116883116883,
      "std": 0.03309557705885102,
      "min": 0.0,
      "max": 0.09523809523809523,
      "values": [
        0.045454545454545456,
        0.0,
        0.0,
        0.047619047619047616,
        0.0,
        0.0,
        0.09523809523809523,
        0.0,
        0.0,
        0.0
      ]
    },
    "f1_score": {
      "metric_name": "f1_score",
      "mean": 0.015396011396011395,
      "std": 0.026912471720035375,
      "min": 0.0,
      "max": 0.07692307692307691,
      "values": [
        0.037037037037037035,
        0.0,
        0.0,
        0.04,
        0.0,
        0.0,
        0.07692307692307691,
        0.0,
        0.0,
        0.0
      ]
    },
    "hallucination_rate": {
      "metric_name": "hallucination_rate",
      "mean": 0.8500865800865801,
      "std": 0.03120406606462534,
      "min": 0.8055555555555556,
      "max": 0.8857142857142857,
      "values": [
        0.8857142857142857,
        0.8857142857142857,
        0.8055555555555556,
        0.8484848484848485,
        0.8611111111111112,
        0.8055555555555556,
        0.8285714285714286,
        0.8857142857142857,
        0.8333333333333334,
        0.8611111111111112
      ]
    }
  },
  "paired_test_per_story_f1": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 2.5,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.5391169168116444,
    "sensitivity_p_value": 0.6092127927447465,
    "shapiro_wilk_p": 0.10796327105124602,
    "d_z": 0.20376704135307255,
    "d_z_interpretation": "small",
    "n_pairs": 7
  },
  "paired_test_per_story_recall": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 2.5,
    "primary_p_value": 1.0,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.44073189618695247,
    "sensitivity_p_value": 0.6748429071983946,
    "shapiro_wilk_p": 0.2039551107304617,
    "d_z": 0.16658099888065891,
    "d_z_interpretation": "negligible",
    "n_pairs": 7
  },
  "paired_test_per_story_precision": {
    "pairing_axis": "per-story",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 1.5,
    "primary_p_value": 0.75,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.6069769786668842,
    "sensitivity_p_value": 0.5661109788068224,
    "shapiro_wilk_p": 0.16086980456232727,
    "d_z": 0.2294157338705618,
    "d_z_interpretation": "small",
    "n_pairs": 7
  },
  "paired_test_per_run_f1": {
    "pairing_axis": "per-run",
    "primary_test": "wilcoxon-signed-rank",
    "primary_statistic": 4.0,
    "primary_p_value": 0.875,
    "sensitivity_test": "paired-t-test",
    "sensitivity_statistic": 0.4247355129411077,
    "sensitivity_p_value": 0.6810030613106369,
    "shapiro_wilk_p": 0.00015003223015234795,
    "d_z": 0.13431316240538224,
    "d_z_interpretation": "negligible",
    "n_pairs": 10
  },
  "per_run_per_story_f1": {
    "baseline": {
      "ST-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-003": [
        0.2,
        0.0,
        0.0,
        0.2,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-006": [
        0.0,
        0.25,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    },
    "rag": {
      "ST-US-001": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-002": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-003": [
        0.22222222222222224,
        0.0,
        0.0,
        0.2,
        0.0,
        0.0,
        0.22222222222222224,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-004": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-005": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.25,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-006": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "ST-US-007": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  }
}
```

---

