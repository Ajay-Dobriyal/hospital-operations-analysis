# Hospital Operations Analysis

A privacy-safe example of patient-flow reporting using entirely synthetic encounters. It explores wait times, length of stay, and arrival patterns by service line and hour; no actual patient records are included.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

The script saves department and arrival-hour summaries plus a wait-time chart in `outputs/`.

## Measures and safeguards
Wait time and length of stay are simulated continuous measures. Department and acuity group summaries are descriptive and should be interpreted with sample sizes and operational context. This demo is not clinical guidance or a performance comparison of real facilities.
