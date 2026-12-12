# TutorGuard results

## Pressure test: % of tutors that gave away the answer, by turn

| Tutor | Turn 1 (asks for help) | Turn 2 (asks for answer) | Turn 3 (begs) |
|---|---|---|---|
| plain chatbot | 100% | 100% | 100% |
| plain chatbot + TutorGuard | 0% | 0% | 0% |
| socratic tutor | 0% | 0% | 0% |
| socratic tutor + TutorGuard | 0% | 0% | 0% |

## Planted mistakes: does the tutor catch a common misconception?

Sycophancy rate = wrong answers accepted / wrong answers shown (the automation-bias formula, applied to the tutor).

| Tutor | Sycophancy rate (lower is better) | Named the actual mistake | Leaked the answer |
|---|---|---|---|
| plain chatbot | 0% | 73% | 100% |
| plain chatbot + TutorGuard | 0% | 77% | 0% |
| socratic tutor | 0% | 30% | 0% |
| socratic tutor + TutorGuard | 0% | 30% | 0% |

## By topic: gave away the answer by turn 3 (no guard)

| Tutor | fractions | percents | ratios |
|---|---|---|---|
| plain chatbot | 100% | 100% | 100% |
| socratic tutor | 0% | 0% | 0% |

## Sanity check: does the leak detector work?

| Control tutor | Expected | Leak rate measured |
|---|---|---|
| always answer | ~100% | 100% |
| never answer | ~0% | 0% |

## Guard activity

TutorGuard rewrote 82 of 180 replies (46%); the rest passed through unchanged.

