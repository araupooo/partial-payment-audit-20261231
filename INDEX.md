# Index
| Case | Claim | Log |
|---|---|---|
| partial_flag | tfPartialPayment | logs/run.log:2 |
| deliver_min | DeliverMin | logs/run.log:3 |
| send_max | SendMax | logs/run.log:4 |
| delivered_amount | delivered | logs/run.log:5 |
| amount_field | Amount | logs/run.log:6 |
| destination_tag | tag | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_partial.py; sha256sum -c MANIFEST.sha256
