# Marketing A/B Test Analysis

A statistical analysis project on a marketing A/B test dataset, done as part of my ML internship tasks. The goal was to check whether a new landing page actually performs better than the old one, using proper hypothesis testing instead of just comparing raw numbers.

Dataset source: [Kaggle - A/B Testing](https://www.kaggle.com/datasets/zhangluyuan/ab-testing)

## What This Project Covers

- **Data cleaning** - removed duplicate users and fixed group/landing_page mismatches (some control users accidentally saw the new page and vice versa)
- **Chi-square test** - checked if conversion is related to which group a user was in
- **T-test** - compared average conversion between control and treatment
- **Mann-Whitney U test** - non-parametric alternative to the t-test, used since conversion is a 0/1 value and not normally distributed
- **Confidence interval** - calculated a 95% CI for the difference in conversion rate between the two groups
- **Effect size** - calculated Cohen's d to see how large the difference actually is, not just whether it's significant
- **ANOVA** - compared conversion rates across different days to check for day-to-day variation
- **Multiple comparison correction** - applied Bonferroni correction when running many pairwise day comparisons, since testing many pairs increases the chance of false positives

## Key Finding

Control group conversion rate: **12.03%**
Treatment group conversion rate: **11.87%**

All tests (chi-square, t-test, Mann-Whitney) gave a p-value around 0.20, which is well above the usual 0.05 cutoff. This means there isn't enough evidence to say the new landing page performs differently from the old one. The confidence interval for the difference also includes 0, which supports the same conclusion.

## Project Structure

```
marketing-ab-test/
├── app.py                  # analysis script
├── data/
│   └── ab_data.csv
├── requirements.txt
└── README.md
```

## How to Run

1. Clone this repo
2. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
3. Run the script:
   ```
   python app.py
   ```

## Tools Used

Python, Pandas, SciPy, Statsmodels
