# Exploratory session

## Charter

Mission: find behaviour the designed cases do not name, on the local API and on the page source.
Areas: coupon text, odd quantities, headers, duplicate lines, extra JSON, and the catalogue the page is about to show.
Tactics: one change from a valid order at a time, then read the status and the total. Do not "fix" anything I find.

Date: 11 December 2026. I did the designed tests through the evening and then a charter pass at 19:37. I am grouping the time instead of pretending I sat with a stopwatch for a clean hour.

| Activity | Time |
| --- | --- |
| Design: reading the routes, the page, and writing this charter | 15 min |
| Execution: the earlier probe of boundaries and totals, the Playwright paths, and the 19:37 pass | 25 min |
| Investigation: opening the method each failure pointed at | 20 min |

## Notes from the 19:37 pass

| Check | Result |
| --- | --- |
| Coupon `welcome5` | 400 unknown coupon. The code is case-sensitive. The rule writes WELCOME5, so I am not calling this a defect. |
| Quantity `"2"` as text | 400. Good. |
| SKU `""` | 400, message `unknown sku ` with an empty name. Question: the message is a bit useless, but the request is rejected. |
| Header of only spaces | 401. The app strips the header. Good. |
| Two lines, both MUG, quantity 1 | 201, total 24.50. The lines are not merged. The rules do not say to merge them. Idea, not a defect. |
| Extra field `note` | 201. The field is ignored. Idea: decide whether unknown fields should be a 400. |
| Deliver while CREATED | 409. Matches R5. |
| Student `sam@stud.campus.edu`, 5 notebooks | 201, total 25.14. R7 is in the running service. |
| GET /products | CAP is listed with stock 0. The page will still offer it. That feeds DEF-07. |

## Bugs, questions, ideas

Bugs: no new defect beyond the ones already in `defects/`. The charter kept landing on DEF-07 (CAP is on the shelf at stock 0) and on behaviour I already filed.

Questions: should an unknown JSON field be rejected? Should two lines for the same SKU be one line?

Ideas: show the API error text on the page (the usability problem), and do not list a SKU whose stock is 0 as a normal option, or at least block pay for quantity 1.
