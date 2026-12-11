# Usability and accessibility

I reviewed `ui/index.html` and then ran the three Playwright paths in `tests/e2e/test_shop_ui.py` (place an order, pay, cancel). The page does those three things. The problems below are what I hit while doing them.

Nielsen severity: 0 I don't agree it is a problem, 1 cosmetic, 2 minor, 3 major, 4 catastrophe.

| Problem | Heuristic | Severity |
| --- | --- | --- |
| A failed order only says "Error 400" or "Error 409". The page never shows the message the API returned, so I cannot tell a bad quantity from an unknown coupon. | Visibility of system status, and help users recognise and recover from errors | 3 |
| The body text is `#888` on white. That is about 3.5 to 1. Normal text needs 4.5 to 1 for WCAG AA, so the page is hard to read before I even look at the controls. | Aesthetic and minimalist design, and match between system and the real world (people have to be able to read it) | 3 |
| The product list shows SKU codes such as NOTEBOOK, not a name a student would say. | Match between system and the real world | 2 |
| There is no confirmation before Pay or Cancel, and no way to change the order after it is created. | Error prevention, and user control and freedom | 2 |
| Ship and deliver exist on the API and are not on the page. A student who needs to know where the order is cannot see past PAID or CANCELLED. | Consistency and standards | 2 |

Two accessibility issues, from reading the page and from the contrast figure above:

1. `#888` on `#fff` fails WCAG AA for normal text. The same colour is used for the whole body, not just a placeholder.
2. The error text is written into `#message` with no `role="alert"`, so a screen reader is not told that the order failed. The labels themselves are wired correctly (`label for` matches the input id), and the page has a title and `lang="en"`. Those parts are fine.

I did not run Lighthouse. The contrast and the missing alert role are visible in the file, and the three browser tests confirm the happy paths still work.
