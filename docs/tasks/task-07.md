# Task 7: Test adequacy and mutation testing (8 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 9  
**Deliverable:** `reports/mutation/, docs/adequacy.md`

## Requirement made

Mutation score before improvements. Analyse at least five survivors (real gap vs equivalent). Kill at least three. Explain why high branch coverage does not guarantee a good suite.

## Requirement being tested

Whether unit and white-box tests detect a changed comparison in `pricing.py` and `service.py`.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| Baseline mutmut | unit + white-box runner | 102 killed / 46 survived / 148 = 68.9% |
| After strengthening | same runner | 110 killed / 38 survived / 148 = 74.3% |
| Kill >200 → >201 | subtotal 201 case | Killed |
| Kill >100 → >101 | amount 101 case | Killed |
| Kill mark_used flip | coupon used assertion | Killed |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# Do not run the Flask server or other pytest while mutmut is active
mutmut run --paths-to-mutate=src/campusshop/pricing.py,src/campusshop/service.py \
  --tests-dir=tests/unit,tests/whitebox

mutmut results
```

Recorded scores (already saved):

- Before: `reports/mutation/score-before.txt` → 68.9% (102/148)
- After: `reports/mutation/score-after.txt` → 74.3% (110/148)

Adequacy write-up: `docs/adequacy.md`.

To re-check the 201 boundary that killed a survivor:

```bash
pytest tests/whitebox/test_pricing_branches.py -k just_above_200 -v
```

## Notes

- Equivalent survivors left: `frozen=False`, `running <= 0` vs `< 0`, `round(..., 3)`.
- Example for coverage ≠ adequacy: 100% branch coverage on pricing still left the `> 200` → `> 201` mutant alive until a total of 201 was added.
- xfail tests do not kill mutants, because pytest still exits 0.

## Outcome

Mutation improved 68.9% → 74.3%. Adequacy argument documented.

Next: [task-08.md](task-08.md)
