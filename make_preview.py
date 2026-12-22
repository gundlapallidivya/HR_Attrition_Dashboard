"""Draws 3 polished dashboard pages from the CSV. Usage: python make_preview.py [path/to/data.csv]"""
import sys, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, pandas as pd
f = sys.argv[1] if len(sys.argv) > 1 else "data/hr_employee_sample.csv"
d = pd.read_csv(f); d["left"] = (d.Attrition == "Yes").astype(int); AVG = d.left.mean() * 100
d["Age Group"] = pd.cut(d.Age, [17, 25, 35, 45, 55, 100], labels=["18-25", "26-35", "36-45", "46-55", "56+"])
d["Tenure"] = pd.cut(d.YearsAtCompany, [-1, 2, 5, 10, 50], labels=["0-2 yrs", "3-5 yrs", "6-10 yrs", "10+ yrs"])
d["Income Band"] = pd.cut(d.MonthlyIncome, [0, 3000, 6000, 10000, 1e9], labels=["<3k", "3-6k", "6-10k", "10k+"])
d["Since Promo"] = pd.cut(d.YearsSinceLastPromotion, [-1, 1, 3, 6, 50], labels=["0-1 yrs", "2-3 yrs", "4-6 yrs", "7+ yrs"])
PUR, DARK, RED, GRN, LIGHT, BG, TXT = "#6C4CF1", "#312E81", "#EF4444", "#10B981", "#C4B5FD", "#F4F2FF", "#1F1B3A"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TXT, "axes.labelcolor": TXT, "xtick.color": TXT, "ytick.color": TXT})
rate = lambda c: d.groupby(c, observed=True).left.mean().mul(100)

def page(title, sub):
    fig = plt.figure(figsize=(16, 9.5), facecolor=BG)
    b = fig.add_axes([0, .915, 1, .085]); b.imshow(np.linspace(0, 1, 256)[None, :], aspect="auto", cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list("h", [DARK, PUR, "#EC4899"])); b.axis("off")
    fig.text(.03, .955, title, fontsize=22, fontweight="bold", color="white", va="center"); fig.text(.97, .955, sub, fontsize=11, color="#EDE9FE", ha="right", va="center")
    return fig

def card(fig, x, label, value, note, color):
    a = fig.add_axes([x, .775, .215, .11]); a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
    a.add_patch(plt.Rectangle((0, 0), 1, 1, color="white")); a.add_patch(plt.Rectangle((0, 0), .025, 1, color=color))
    a.text(.09, .74, label.upper(), fontsize=9.5, color="#6B7280", fontweight="bold"); a.text(.09, .32, value, fontsize=25, fontweight="bold", color=color); a.text(.97, .3, note, fontsize=9, ha="right", color="#6B7280")

def bars(fig, rect, s, title, horizontal=False, ref=None, color=None):
    a = fig.add_axes(rect); a.set_facecolor("white"); s = s.sort_values() if horizontal else s
    top = s.max(); cols = [color or (RED if v == top else LIGHT) for v in s]
    (a.barh(range(len(s)), s.values, color=cols, height=.62) if horizontal else a.bar(range(len(s)), s.values, color=cols, width=.62))
    if horizontal: a.set_yticks(range(len(s))); a.set_yticklabels(s.index, fontsize=9)
    else: a.set_xticks(range(len(s))); a.set_xticklabels(s.index, fontsize=9)
    for i, v in enumerate(s.values):
        (a.text(v, i, f" {v:.1f}%", va="center", fontsize=9, fontweight="bold") if horizontal else a.text(i, v, f"{v:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold"))
    if ref is not None: (a.axvline if horizontal else a.axhline)(ref, color=DARK, ls="--", lw=1)
    a.set_title(title, fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[["top", "right", "left", "bottom"]].set_visible(False); a.tick_params(length=0)
    (a.set_xticks([]) if horizontal else a.set_yticks([])); a.margins(.12)
    return a

def insight(fig, text, y=.02):
    a = fig.add_axes([.03, y, .94, .065]); a.axis("off"); a.add_patch(plt.Rectangle((0, 0), 1, 1, color="#EDE9FE")); a.add_patch(plt.Rectangle((0, 0), .004, 1, color=PUR))
    a.text(.015, .5, "KEY INSIGHTS   " + text, fontsize=10.5, va="center", fontweight="bold", color=DARK)

top = lambda s: s.idxmax()
note = "Dashed line = company average attrition. Red bar = highest."

# ---- Page 1: Overview ----
fig = page("HR Attrition Overview", "Page 1 of 6  |  who is leaving?")
card(fig, .03, "Employees", f"{len(d):,}", f"{(d.left == 0).sum():,} active", PUR); card(fig, .265, "Employees left", f"{d.left.sum():,}", "attrition", RED)
card(fig, .5, "Attrition rate", f"{AVG:.1f}%", "of all employees", RED); card(fig, .735, "Avg monthly income", f"{d.MonthlyIncome.mean():,.0f}", f"avg tenure {d.YearsAtCompany.mean():.1f} yrs", GRN)
bars(fig, [.04, .46, .30, .26], rate("Department"), "Attrition rate by department", ref=AVG)
bars(fig, [.44, .46, .27, .26], rate("JobRole"), "Attrition rate by job role", horizontal=True, ref=AVG)
a = fig.add_axes([.76, .44, .22, .30]); a.pie([d.left.sum(), (d.left == 0).sum()], colors=[RED, LIGHT], startangle=90, wedgeprops=dict(width=.38, edgecolor="white"))
a.text(0, 0, f"{AVG:.0f}%\nleft", ha="center", va="center", fontsize=17, fontweight="bold", color=RED); a.set_title("Stayed vs left", fontsize=11.5, fontweight="bold", loc="left")
bars(fig, [.04, .12, .30, .26], rate("Age Group"), "Attrition rate by age group", ref=AVG)
bars(fig, [.38, .12, .27, .26], rate("Tenure"), "Attrition rate by years at company", ref=AVG)
bars(fig, [.71, .12, .27, .26], rate("OverTime"), "Attrition rate by overtime", ref=AVG)
insight(fig, f"Highest-risk department: {top(rate('Department'))}  |  highest-risk role: {top(rate('JobRole'))}  |  highest-risk age group: {top(rate('Age Group'))}", .02)
fig.text(.97, .095, note, fontsize=8.5, ha="right", color="#6B7280"); fig.savefig("preview/page1_overview.png", dpi=100, facecolor=BG); plt.close(fig)

# ---- Page 2: Why people leave ----
fig = page("Why People Leave", "Page 2 of 6  |  pay, satisfaction and workload")
ot = rate("OverTime"); inc = d.groupby("Attrition").MonthlyIncome.mean()
card(fig, .03, "Overtime attrition", f"{ot.get('Yes', 0):.1f}%", f"vs {ot.get('No', 0):.1f}% without", RED); card(fig, .265, "Income: left", f"{inc.get('Yes', 0):,.0f}", "avg monthly", RED)
card(fig, .5, "Income: stayed", f"{inc.get('No', 0):,.0f}", "avg monthly", GRN); card(fig, .735, "Avg job satisfaction", f"{d.JobSatisfaction.mean():.2f} / 4", "all employees", PUR)
bars(fig, [.04, .46, .22, .26], rate("Income Band"), "Attrition by income band", ref=AVG)
bars(fig, [.30, .46, .22, .26], d.groupby("JobSatisfaction").left.mean().mul(100), "Attrition by job satisfaction (1 low - 4 high)", ref=AVG)
bars(fig, [.56, .46, .20, .26], d.groupby("WorkLifeBalance").left.mean().mul(100), "By work-life balance (1-4)", ref=AVG)
bars(fig, [.80, .46, .18, .26], d.groupby("EnvironmentSatisfaction").left.mean().mul(100), "By environment (1-4)", ref=AVG)
m = d.pivot_table(index="JobRole", columns="OverTime", values="left", aggfunc="mean").mul(100)
a = fig.add_axes([.12, .12, .30, .26]); im = a.imshow(m.values, cmap="Reds", aspect="auto"); a.set_xticks(range(m.shape[1])); a.set_xticklabels(["No overtime" if c == "No" else "Overtime" for c in m.columns]); a.set_yticks(range(len(m))); a.set_yticklabels(m.index, fontsize=8.5)
for i in range(m.shape[0]):
    for j in range(m.shape[1]): a.text(j, i, f"{m.values[i, j]:.0f}%", ha="center", va="center", fontsize=9, fontweight="bold", color="white" if m.values[i, j] > 45 else TXT)
a.set_title("Attrition % by job role and overtime", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.tick_params(length=0); a.spines[:].set_visible(False)
bars(fig, [.52, .12, .22, .26], d.groupby("MaritalStatus").left.mean().mul(100), "Attrition by marital status", ref=AVG)
bars(fig, [.78, .12, .20, .26], d.groupby("BusinessTravel").left.mean().mul(100), "Attrition by business travel", ref=AVG)
insight(fig, f"Overtime staff leave {ot.get('Yes', 0) / max(ot.get('No', 1), .1):.1f}x as often  |  leavers earn {abs(1 - inc.get('Yes', 0) / inc.get('No', 1)) * 100:.0f}% {'less' if inc.get('Yes', 0) < inc.get('No', 0) else 'more'}  |  riskiest income band: {top(rate('Income Band'))}", .02)
fig.savefig("preview/page2_why_people_leave.png", dpi=100, facecolor=BG); plt.close(fig)

# ---- Page 3: Performance ----
fig = page("Performance and Growth", "Page 3 of 6  |  ratings, promotions and pay")
hp = (d.PerformanceRating >= 4).mean() * 100
card(fig, .03, "Avg performance rating", f"{d.PerformanceRating.mean():.2f} / 4", "all employees", PUR); card(fig, .265, "High performers", f"{hp:.1f}%", "rating 4 or above", GRN)
card(fig, .5, "Avg salary hike", f"{d.PercentSalaryHike.mean():.1f}%", "last review", PUR); card(fig, .735, "Avg years since promotion", f"{d.YearsSinceLastPromotion.mean():.1f}", "years", RED)
bars(fig, [.04, .46, .22, .26], d.groupby("PerformanceRating").left.mean().mul(100), "Attrition by performance rating", ref=AVG)
bars(fig, [.30, .46, .22, .26], rate("Since Promo"), "Attrition by years since promotion", ref=AVG)
a = fig.add_axes([.58, .46, .40, .26]); a.set_facecolor("white"); s = d.groupby("JobLevel").MonthlyIncome.mean()
a.bar(s.index.astype(str), s.values, color=PUR, width=.6); [a.text(i, v, f"{v:,.0f}", ha="center", va="bottom", fontsize=9, fontweight="bold") for i, v in enumerate(s.values)]
a.set_title("Average monthly income by job level", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[:].set_visible(False); a.set_yticks([]); a.tick_params(length=0); a.margins(.12)
dp = d.groupby("Department").agg(hp=("PerformanceRating", lambda x: (x >= 4).mean() * 100)); bars(fig, [.04, .12, .30, .26], dp.hp, "High performers % by department", color=GRN)
jr = d.groupby("JobRole").JobSatisfaction.mean().sort_values(); a = fig.add_axes([.50, .12, .26, .26]); a.set_facecolor("white")
a.barh(jr.index, jr.values, color=[RED if v == jr.min() else LIGHT for v in jr.values], height=.6); [a.text(v, i, f" {v:.2f}", va="center", fontsize=9, fontweight="bold") for i, v in enumerate(jr.values)]
a.set_title("Avg job satisfaction by role", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[:].set_visible(False); a.set_xticks([]); a.tick_params(length=0); a.tick_params(axis="y", labelsize=8.5); a.margins(.15)
a = fig.add_axes([.84, .12, .14, .26]); a.axis("off"); a.add_patch(plt.Rectangle((0, 0), 1, 1, color="white")); a.text(.5, .62, f"{d.YearsAtCompany.mean():.1f}", ha="center", fontsize=30, fontweight="bold", color=PUR); a.text(.5, .35, "avg years at\ncompany", ha="center", fontsize=10, color="#6B7280")
insight(fig, f"Lowest satisfaction: {jr.index[0]}  |  highest attrition by time since promotion: {top(rate('Since Promo'))}  |  {hp:.0f}% of staff are high performers", .02)
fig.savefig("preview/page3_performance.png", dpi=100, facecolor=BG); plt.close(fig)


# ---- Page 4: Demographics ----
d["Distance"] = pd.cut(d.DistanceFromHome, [0, 5, 10, 20, 100], labels=["1-5 km", "6-10 km", "11-20 km", "20+ km"])
EDU = {1: "Below college", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"}
fig = page("Who Are Our Employees?", "Page 4 of 6  |  demographics")
card(fig, .03, "Average age", f"{d.Age.mean():.1f}", "years", PUR); card(fig, .265, "Male employees", f"{(d.Gender == 'Male').mean() * 100:.0f}%", f"{(d.Gender == 'Female').mean() * 100:.0f}% female", PUR)
card(fig, .5, "Married", f"{(d.MaritalStatus == 'Married').mean() * 100:.0f}%", f"{(d.MaritalStatus == 'Single').mean() * 100:.0f}% single", GRN); card(fig, .735, "Avg distance from home", f"{d.DistanceFromHome.mean():.1f} km", "to work", RED)
bars(fig, [.04, .46, .20, .26], rate("Gender"), "Attrition by gender", ref=AVG)
bars(fig, [.28, .46, .22, .26], d.assign(E=d.Education.map(EDU)).groupby("E").left.mean().mul(100).reindex(list(EDU.values())), "Attrition by education level", ref=AVG)
bars(fig, [.55, .46, .20, .26], rate("Distance"), "Attrition by distance from home", ref=AVG)
a = fig.add_axes([.80, .46, .18, .26]); a.set_facecolor("white")
for lab, c in (("No", LIGHT), ("Yes", RED)): a.hist(d.Age[d.Attrition == lab], bins=range(18, 62, 6), color=c, alpha=.9, label="Stayed" if lab == "No" else "Left")
a.set_title("Age: stayed vs left", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.legend(frameon=False, fontsize=8); a.spines[["top", "right"]].set_visible(False)
bars(fig, [.18, .12, .30, .26], rate("EducationField"), "Attrition by education field", horizontal=True, ref=AVG)
bars(fig, [.60, .12, .17, .26], rate("BusinessTravel").rename(lambda x: x.replace("Travel_", "").replace("Non-Travel", "None")), "Attrition by travel", ref=AVG)
a = fig.add_axes([.82, .12, .16, .26]); a.pie(d.Gender.value_counts(), labels=d.Gender.value_counts().index, colors=[PUR, "#EC4899"], startangle=90, wedgeprops=dict(width=.4, edgecolor="white"), textprops=dict(fontsize=9)); a.set_title("Gender mix", fontsize=11.5, fontweight="bold", loc="left")
insight(fig, f"Highest attrition by education field: {top(rate('EducationField'))}  |  by distance: {top(rate('Distance'))}  |  by education level: {d.assign(E=d.Education.map(EDU)).groupby('E').left.mean().idxmax()}", .02)
fig.savefig("preview/page4_demographics.png", dpi=100, facecolor=BG); plt.close(fig)

# ---- Page 5: Compensation ----
d["Hike"] = pd.cut(d.PercentSalaryHike, [10, 13, 16, 20, 30], labels=["11-13%", "14-16%", "17-20%", "21%+"])
inc = d.groupby("Attrition").MonthlyIncome.mean(); gap = (1 - inc.get("Yes", 0) / inc.get("No", 1)) * 100
fig = page("Pay and Rewards", "Page 5 of 6  |  does pay explain leaving?")
card(fig, .03, "Median monthly income", f"{d.MonthlyIncome.median():,.0f}", "all employees", PUR); card(fig, .265, "Avg salary hike", f"{d.PercentSalaryHike.mean():.1f}%", "last review", GRN)
card(fig, .5, "Pay gap: leavers", f"{gap:.0f}%", "lower than stayers", RED); card(fig, .735, "Avg income: stayed", f"{inc.get('No', 0):,.0f}", f"left: {inc.get('Yes', 0):,.0f}", GRN)
bars(fig, [.04, .46, .22, .26], rate("Hike"), "Attrition by salary hike", ref=AVG)
a = fig.add_axes([.34, .46, .30, .26]); a.set_facecolor("white"); g = d.groupby(["JobRole", "Attrition"]).MonthlyIncome.mean().unstack().sort_values("No"); y = np.arange(len(g))
a.barh(y + .2, g["No"], .38, color=LIGHT, label="Stayed"); a.barh(y - .2, g["Yes"], .38, color=RED, label="Left"); a.set_yticks(y); a.set_yticklabels(g.index, fontsize=8); a.legend(frameon=False, fontsize=8, loc="lower right")
a.set_title("Average income by job role", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[["top", "right", "left", "bottom"]].set_visible(False); a.tick_params(length=0); a.set_xticks([])
a = fig.add_axes([.72, .46, .26, .26]); a.set_facecolor("white"); s = d.sample(min(700, len(d)), random_state=2)
a.scatter(s.TotalWorkingYears, s.MonthlyIncome, c=[RED if v else LIGHT for v in s.left], s=14, alpha=.8); a.set_title("Income vs experience (red = left)", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[["top", "right"]].set_visible(False); a.tick_params(labelsize=8)
dd = d.groupby(["Department", "Attrition"]).MonthlyIncome.mean().unstack(); a = fig.add_axes([.04, .12, .30, .26]); a.set_facecolor("white"); x = np.arange(len(dd))
a.bar(x - .2, dd["No"], .38, color=LIGHT, label="Stayed"); a.bar(x + .2, dd["Yes"], .38, color=RED, label="Left"); a.set_xticks(x); a.set_xticklabels(dd.index, fontsize=8); a.legend(frameon=False, fontsize=8)
a.set_title("Average income by department", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[["top", "right", "left"]].set_visible(False); a.set_yticks([]); a.tick_params(length=0)
bars(fig, [.42, .12, .25, .26], d.assign(L=d.JobLevel.astype(str)).groupby("L").left.mean().mul(100), "Attrition by job level (1 = junior)", ref=AVG)
bars(fig, [.74, .12, .24, .26], d.assign(S=d.StockOptionLevel.astype(str)).groupby("S").left.mean().mul(100), "Attrition by stock option level", ref=AVG) if "StockOptionLevel" in d else bars(fig, [.74, .12, .24, .26], rate("Since Promo"), "Attrition by time since promotion", ref=AVG)
insight(fig, f"Leavers earn about {gap:.0f}% less than stayers  |  riskiest income band: {top(rate('Income Band'))}  |  highest-attrition salary hike band: {top(rate('Hike'))}", .02)
fig.savefig("preview/page5_compensation.png", dpi=100, facecolor=BG); plt.close(fig)

# ---- Page 6: Risk and action plan ----
fac = {"Works overtime": d.OverTime == "Yes", "Low job satisfaction (1-2)": d.JobSatisfaction <= 2, "Poor work-life balance (1-2)": d.WorkLifeBalance <= 2,
       "Income under 3k": d.MonthlyIncome < 3000, "Under 3 years at company": d.YearsAtCompany < 3, "Age 30 or younger": d.Age <= 30}
d["risk"] = sum(v.astype(int) for v in fac.values()); active = d[d.left == 0]
impact = pd.Series({k: (d.left[v].mean() - d.left[~v].mean()) * 100 for k, v in fac.items()}).sort_values()
fig = page("Attrition Risk and Action Plan", "Page 6 of 6  |  who might leave next, and what to do")
hi = (active.risk >= 4).sum()
card(fig, .03, "Active staff at high risk", f"{hi:,}", "risk score 4 or more", RED); card(fig, .265, "Avg risk score", f"{d.risk.mean():.1f} / 6", "all employees", PUR)
card(fig, .5, "Attrition at score 4+", f"{d.left[d.risk >= 4].mean() * 100:.0f}%", f"vs {d.left[d.risk <= 1].mean() * 100:.0f}% at score 0-1", RED); card(fig, .735, "Strongest risk factor", f"+{impact.iloc[-1]:.0f} pts", impact.index[-1].split(" (")[0], RED)
bars(fig, [.04, .46, .26, .26], d.groupby("risk").left.mean().mul(100), "Attrition rate by risk score (0-6)", ref=AVG)
a = fig.add_axes([.42, .46, .34, .26]); a.set_facecolor("white"); a.barh(impact.index, impact.values, color=[RED if v == impact.max() else LIGHT for v in impact.values], height=.6)
[a.text(v, i, f" +{v:.0f}" if v >= 0 else f" {v:.0f}", va="center", fontsize=9, fontweight="bold") for i, v in enumerate(impact.values)]
a.set_title("How much each factor raises attrition (points)", fontsize=11.5, fontweight="bold", loc="left", pad=10); a.spines[:].set_visible(False); a.set_xticks([]); a.tick_params(length=0, labelsize=8.5); a.margins(.12)
rd = active.groupby("Department").apply(lambda x: (x.risk >= 4).sum(), include_groups=False); a = fig.add_axes([.82, .46, .16, .26]); a.axis("off")
a.pie(rd.values, labels=[n.split()[0] for n in rd.index], colors=[RED, PUR, LIGHT], startangle=90, wedgeprops=dict(width=.4, edgecolor="white"), textprops=dict(fontsize=8)); a.set_title("High-risk staff by dept", fontsize=10.5, fontweight="bold", loc="left")
FIX = {"Works overtime": "Review workload and staffing. Limit overtime or add time off in return.",
       "Low job satisfaction (1-2)": "Run stay interviews and act on the top complaints within a quarter.",
       "Poor work-life balance (1-2)": "Offer flexible hours or remote days and check manager workloads.",
       "Income under 3k": "Compare pay with the market and review the lowest pay band.",
       "Under 3 years at company": "Improve onboarding and give new joiners a mentor and a growth plan.",
       "Age 30 or younger": "Set up career paths, training and early promotion conversations."}
acts = [(f"{i + 1}  {impact.index[-1 - i]}", FIX[impact.index[-1 - i]]) for i in range(3)]
for i, (h, t) in enumerate(acts):
    a = fig.add_axes([.03 + i * .325, .12, .31, .26]); a.axis("off"); a.add_patch(plt.Rectangle((0, 0), 1, 1, color="white")); a.add_patch(plt.Rectangle((0, .93), 1, .07, color=[RED, PUR, GRN][i]))
    a.text(.05, .74, "RECOMMENDED ACTION", fontsize=8.5, color="#6B7280", fontweight="bold"); a.text(.05, .54, h, fontsize=12, fontweight="bold", color=DARK, wrap=True)
    import textwrap; a.text(.05, .36, "\n".join(textwrap.wrap(t, 44)), fontsize=10, va="top")
insight(fig, f"{hi} active employees score 4+ on the risk checklist; start retention talks with them. Risk score = number of the 6 factors above that apply.", .02)
fig.savefig("preview/page6_risk_and_actions.png", dpi=100, facecolor=BG); plt.close(fig)
import shutil; shutil.copy("preview/page1_overview.png", "preview/dashboard_preview.png"); print("pages done", AVG.round(1))
