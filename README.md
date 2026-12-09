# Government Digital Services Performance Analysis

[**Live Demo – Interactive Dashboard**](https://renad-bot.github.io/government-digital-services/)

The dashboard includes service filters, yearly usage trends, ranking, completion times and satisfaction comparisons. GitHub Pages deployment must be active for the link to work.

An applied training portfolio exploring service usage, reported errors and satisfaction across five illustrative services.

**Data:** Synthetic one-month dataset, not official government statistics.

## Findings
- 35,500 service-level user counts (not necessarily unique people).
- 215 reported errors.
- 88.4% unweighted mean service satisfaction.
- Application Status Tracking has the lowest satisfaction (78%).
- Medical Appointment Booking has the highest errors per 1,000 users (9.68).

## Run the dashboard
`pip install -r requirements.txt`

`streamlit run app.py`

[Open analysis in Colab](https://colab.research.google.com/github/renad-bot/government-digital-services/blob/main/analysis.ipynb)

Correlation is exploratory, not causal. Real-world validation is required.
