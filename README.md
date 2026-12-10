# Government Digital Services Performance Analysis

[**Live Demo — Interactive Dashboard**](https://renad-bot.github.io/government-digital-services/)

An analytics portfolio project exploring usage, reported errors, satisfaction and completion times across five illustrative government digital services.

**Synthetic data:** All figures are simulated for training and are not official government statistics.

## Objectives
Compare service performance, normalize error counts by usage, explore relationships between errors and satisfaction, and identify improvement priorities.

## Datasets
| File | Description |
|---|---|
| [services.csv](data/services.csv) | Five-service monthly snapshot |
| [monthly_users.csv](data/monthly_users.csv) | Monthly usage, 2023–2025 |
| [completion_times.csv](data/completion_times.csv) | 50 simulated transactions |
| [satisfaction_by_year.csv](data/satisfaction_by_year.csv) | Satisfaction and response counts, 2024–2025 |

## Methodology
Descriptive statistics, normalized error rates, correlation, completion-time distributions, monthly usage trends and weighted satisfaction comparisons.

## Key findings
- 35,500 service-level user counts and 215 reported errors in the snapshot.
- Application Status Tracking has the highest usage and error count, and the lowest satisfaction (78%).
- Medical Appointment Booking has the highest error rate (9.68 per 1,000 users).
- Completion times for medical bookings form two distinct groups.
- Weighted overall satisfaction can decline even when individual service scores improve, due to changing response weights.

## Dashboard
The [interactive dashboard](https://renad-bot.github.io/government-digital-services/) provides service selection, yearly usage filters, ranking, KPI cards, charts and a service scorecard. The year filter applies to monthly usage only; snapshot metrics have no year labels.

## Dashboard Preview

### 1. Dashboard Overview
![Dashboard overview](screenshots/01-dashboard-overview.png)

### 2. Interactive Filtered View
![Filtered dashboard view](screenshots/02-filtered-view.png)

### 3. Dark Mode
![Dark mode dashboard](screenshots/03-dark-mode.png)

## Recommendations
Prioritize Application Status Tracking and investigate Medical Appointment Booking failures and slow transactions. Validate findings with real operational data.

## Technologies
Python, pandas, Matplotlib, seaborn, Jupyter, HTML, CSS, JavaScript, Chart.js and GitHub Pages.

## Analysis notebook
[Open analysis in Google Colab](https://colab.research.google.com/github/renad-bot/government-digital-services/blob/main/government_digital_services_analysis.ipynb).

## Limitations
User counts may overlap across services. Monthly service splits are simulated. Five snapshot observations are insufficient to establish causation.
