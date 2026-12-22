"""Made-up employees with the same columns as the IBM HR Analytics Attrition dataset."""
import numpy as np, pandas as pd
rng = np.random.default_rng(5); n = 1470
dept = rng.choice(["Research & Development", "Sales", "Human Resources"], n, p=[.65, .30, .05])
roles = {"Research & Development": ["Research Scientist", "Laboratory Technician", "Manufacturing Director", "Healthcare Representative", "Research Director", "Manager"],
         "Sales": ["Sales Executive", "Sales Representative", "Manager"], "Human Resources": ["Human Resources", "Manager"]}
role = [rng.choice(roles[d]) for d in dept]
age = rng.integers(18, 61, n); tw = np.clip(age - 18 - rng.integers(0, 8, n), 0, 40)
yac = np.minimum(tw, rng.integers(0, 25, n)); level = np.clip(1 + (tw // 8) + rng.integers(-1, 2, n), 1, 5)
income = (2200 + level * 2600 + tw * 90 + rng.normal(0, 900, n)).round(-1).clip(1009, 19999)
ot = rng.choice(["Yes", "No"], n, p=[.28, .72]); sat = rng.integers(1, 5, n); wlb = rng.integers(1, 5, n)
env = rng.integers(1, 5, n); promo = np.minimum(yac, rng.integers(0, 12, n))
logit = (-1.9 + .9 * (ot == "Yes") - .00035 * (income - 6500) - .45 * (sat - 2.5) - .035 * (tw) + .5 * (level == 1) + .35 * (wlb <= 2) + .04 * (promo > 5) * promo)
att = np.where(rng.random(n) < 1 / (1 + np.exp(-logit)), "Yes", "No")
perf = rng.choice([3, 4], n, p=[.85, .15])
pd.DataFrame({"EmployeeNumber": np.arange(1, n + 1), "Age": age, "Attrition": att,
  "BusinessTravel": rng.choice(["Travel_Rarely", "Travel_Frequently", "Non-Travel"], n, p=[.7, .19, .11]), "Department": dept,
  "DistanceFromHome": rng.integers(1, 30, n), "Education": rng.integers(1, 6, n),
  "EducationField": rng.choice(["Life Sciences", "Medical", "Marketing", "Technical Degree", "Other", "Human Resources"], n, p=[.41, .32, .11, .09, .05, .02]),
  "Gender": rng.choice(["Male", "Female"], n, p=[.6, .4]), "JobRole": role, "JobLevel": level,
  "MaritalStatus": rng.choice(["Married", "Single", "Divorced"], n, p=[.46, .32, .22]), "MonthlyIncome": income.astype(int),
  "OverTime": ot, "PercentSalaryHike": rng.integers(11, 26, n), "PerformanceRating": perf, "JobSatisfaction": sat,
  "EnvironmentSatisfaction": env, "WorkLifeBalance": wlb, "TotalWorkingYears": tw, "YearsAtCompany": yac,
  "YearsSinceLastPromotion": promo}).to_csv("data/hr_employee_sample.csv", index=False)
