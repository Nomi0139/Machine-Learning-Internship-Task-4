import pandas as pd
from scipy import stats
from itertools import combinations
from statsmodels.stats.multitest import multipletests

df = pd.read_csv("ab_data.csv")
df = df.drop_duplicates(subset="user_id")
df = df[((df["group"] == "control") & (df["landing_page"] == "old_page")) |
        ((df["group"] == "treatment") & (df["landing_page"] == "new_page"))]

control = df[df["group"] == "control"]["converted"]
treatment = df[df["group"] == "treatment"]["converted"]
print("Control rate:", control.mean(), "| Treatment rate:", treatment.mean())

print("Chi-square p-value:", stats.chi2_contingency(pd.crosstab(df["group"], df["converted"]))[1])
print("T-test p-value:", stats.ttest_ind(control, treatment)[1])
print("Mann-Whitney p-value:", stats.mannwhitneyu(control, treatment)[1])

diff = control.mean() - treatment.mean()
se = ((control.var() / len(control)) + (treatment.var() / len(treatment))) ** 0.5
print("95% CI:", (diff - 1.96 * se, diff + 1.96 * se))
print("Cohen's d:", diff / (((control.std() ** 2 + treatment.std() ** 2) / 2) ** 0.5))

df["day"] = pd.to_datetime(df["timestamp"]).dt.day
day_groups = [g["converted"] for _, g in df.groupby("day")]
print("ANOVA p-value:", stats.f_oneway(*day_groups)[1])

pvals = [stats.ttest_ind(a, b)[1] for a, b in combinations(day_groups, 2)]
reject, _, _, _ = multipletests(pvals, method="bonferroni")
print("Significant before correction:", sum(p < 0.05 for p in pvals))
print("Significant after correction:", sum(reject))
