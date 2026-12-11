# Testing a recommended-items model

The pricing rules are deterministic. Given the lines, the customer type and the coupon, there is one total, and a test can assert it. A recommended-items model is not like that.

I would not start from partitions of the output. I would start from the data. I need to know where the training rows come from, whether student ids or order history are in there, and what happens when a SKU is new or a price changes. A bad join that duplicates orders will train a model that looks fine and recommends the duplicated item. That is a data-quality test, and the pricing code does not have an equivalent.

Evaluation is not the same as a pass/fail test. I would hold out orders the model has not seen and look at ranking metrics, for example whether the bought item appears in the top few recommendations. I would also slice that by customer type. A good average can hide a model that never recommends anything useful to guests. There is no single expected list the way there is a single expected total of 34.00 for a staff order.

The same request can produce a different list after a retrain, or even on one run if the model samples. I would assert properties instead of exact items: the list is not empty, every SKU exists, the customer's own out-of-stock CAP is not the only suggestion, and the list does not include a negative price. I would pin the model version next to the test so a change in recommendations is a new version, not a flaky failure.

Shift-right is where I would watch it after release. The catalogue and the students change. I would log the recommended SKUs, the clicks, and the adds to an order, and alert when the click rate drops or when the model starts suggesting SKUs that are no longer sold. The pricing total does not drift after release unless we ship a code change. The recommendations will.
