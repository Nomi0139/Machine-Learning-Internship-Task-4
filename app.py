import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

df = pd.read_csv("data/ab_data.csv")
print(df.shape)

df = df.drop_duplicates(subset="user_id")
df = df[((df["group"] == "control") & (df["landing_page"] == "old_page")) |
        ((df["group"] == "treatment") & (df["landing_page"] == "new_page"))]
print(df.shape)

control = df[df["group"] == "control"]["converted"]
treatment = df[df["group"] == "treatment"]["converted"]

print("Control conversion rate:", control.mean())
print("Treatment conversion rate:", treatment.mean())

chi2_table = pd.crosstab(df["group"], df["converted"])
chi2, p_chi2, dof, expected = stats.chi2_contingency(chi2_table)
print("\nChi-square test p-value:", p_chi2)

t_stat, p_ttest = stats.ttest_ind(control, treatment)
print("T-test p-value:", p_ttest)

u_stat, p_mw = stats.mannwhitneyu(control, treatment)
print("Mann-Whitney U test p-value:", p_mw)

p1 = control.mean()
p2 = treatment.mean()
n1 = len(control)
n2 = len(treatment)
diff = p1 - p2
se = ((p1 * (1 - p1) / n1) + (p2 * (1 - p2) / n2)) ** 0.5
ci_low = diff - 1.96 * se
ci_high = diff + 1.96 * se
print("\n95% Confidence Interval for difference in conversion rate:", (ci_low, ci_high))

pooled_std = ((control.std() ** 2 + treatment.std() ** 2) / 2) ** 0.5
cohens_d = (p1 - p2) / pooled_std
print("Effect size (Cohen's d):", cohens_d)

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["day"] = df["timestamp"].dt.day

day_groups = [group["converted"].values for name, group in df.groupby("day")]
f_stat, p_anova = stats.f_oneway(*day_groups)
print("\nANOVA across days p-value:", p_anova)

days = sorted(df["day"].unique())
pvals = []
for i in range(len(days)):
    for j in range(i + 1, len(days)):
        g1 = df[df["day"] == days[i]]["converted"]
        g2 = df[df["day"] == days[j]]["converted"]
        _, p = stats.ttest_ind(g1, g2)
        pvals.append(p)

reject, corrected_pvals, _, _ = multipletests(pvals, method="bonferroni")
print("\nNumber of significant results before correction:", sum([p < 0.05 for p in pvals]))
print("Number of significant results after Bonferroni correction:", sum(reject))

print("\nDone.")
