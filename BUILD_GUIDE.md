# Build the Power BI dashboard (about 1 hour)

Needs Power BI Desktop (free, Windows). Data file: `data/hr_employee_sample.csv`
(made-up). For real results use the IBM HR Analytics Employee Attrition dataset
(`WA_Fn-UseC_-HR-Employee-Attrition.csv`): it has the same column names.

## 1. Load and clean (Power Query)
1. Home > Get data > Text/CSV > choose the file > **Transform Data**.
2. Check each column type: numbers as Whole Number, text as Text.
3. Home > **Remove Duplicates** on `EmployeeNumber`. Check **Column quality** shows 0% errors and 0% empty.
4. Add column > Conditional Column, name `Attrition Flag`: if `Attrition` equals `Yes` then 1 else 0.
5. Rename the query to `HR`. Close & Apply.

## 2. Calculated columns (Table tools > New column)
```
Age Group =
SWITCH(TRUE(), HR[Age] <= 25, "18-25", HR[Age] <= 35, "26-35", HR[Age] <= 45, "36-45", HR[Age] <= 55, "46-55", "56+")

Tenure Band =
SWITCH(TRUE(), HR[YearsAtCompany] <= 2, "0-2 yrs", HR[YearsAtCompany] <= 5, "3-5 yrs", HR[YearsAtCompany] <= 10, "6-10 yrs", "10+ yrs")

Income Band =
SWITCH(TRUE(), HR[MonthlyIncome] < 3000, "Under 3k", HR[MonthlyIncome] < 6000, "3k-6k", HR[MonthlyIncome] < 10000, "6k-10k", "10k+")
```
Sort `Age Group`, `Tenure Band` and `Income Band` by a number column, or the bands appear in alphabetical order.

## 3. Measures (Modeling > New measure)
```
Total Employees = COUNTROWS(HR)
Employees Left = CALCULATE(COUNTROWS(HR), HR[Attrition] = "Yes")
Attrition Rate = DIVIDE([Employees Left], [Total Employees])
Active Employees = [Total Employees] - [Employees Left]
Avg Monthly Income = AVERAGE(HR[MonthlyIncome])
Avg Income (Left) = CALCULATE(AVERAGE(HR[MonthlyIncome]), HR[Attrition] = "Yes")
Avg Income (Stayed) = CALCULATE(AVERAGE(HR[MonthlyIncome]), HR[Attrition] = "No")
Avg Tenure (Years) = AVERAGE(HR[YearsAtCompany])
Avg Job Satisfaction = AVERAGE(HR[JobSatisfaction])
Avg Performance Rating = AVERAGE(HR[PerformanceRating])
Overtime Attrition Rate = CALCULATE([Attrition Rate], HR[OverTime] = "Yes")
High Performer % = DIVIDE(CALCULATE(COUNTROWS(HR), HR[PerformanceRating] >= 4), [Total Employees])
Attrition Rate vs Company = [Attrition Rate] - CALCULATE([Attrition Rate], ALL(HR))
```
Format `Attrition Rate`, `High Performer %` as percentage (1 decimal).

## 4. Pages
**Page 1: Overview**
- Cards: Total Employees, Employees Left, Attrition Rate, Avg Monthly Income
- Clustered bar: Department vs Attrition Rate
- Clustered bar: JobRole vs Attrition Rate
- Donut: Attrition (Yes/No) count
- Slicers: Department, Gender, Age Group

**Page 2: Why people leave**
- Column charts of Attrition Rate by Age Group, Tenure Band, Income Band, OverTime
- Column charts of Attrition Rate by Job Satisfaction, Work-Life Balance, Environment Satisfaction
- Matrix: JobRole (rows) x OverTime (columns), value Attrition Rate, with conditional colour (Format > Cell elements > Background colour)

**Page 3: Performance**
- Cards: Avg Performance Rating, High Performer %, Avg Job Satisfaction
- Column chart: PerformanceRating vs Attrition Rate
- Scatter: x = Avg Monthly Income, y = Avg Performance Rating, details = JobRole
- Column chart: YearsSinceLastPromotion vs Attrition Rate
- Table: JobRole, Total Employees, Attrition Rate, Avg Monthly Income

**Page 4: Demographics**
- Cards: Average age, Male %, Married %, Avg distance from home
- Column charts: Attrition Rate by Gender, Education, Distance band
- Bar chart: EducationField vs Attrition Rate; column chart: BusinessTravel vs Attrition Rate
- Histogram (Age bins, split by Attrition) and a donut for gender mix

**Page 5: Pay and rewards**
- Cards: Median monthly income, Avg salary hike, Pay gap (leavers vs stayers), Avg income of stayers
- Column charts: salary hike band vs Attrition Rate, JobLevel vs Attrition Rate
- Clustered bar: Avg Monthly Income by JobRole, legend = Attrition
- Scatter: TotalWorkingYears vs MonthlyIncome, colour by Attrition

**Page 6: Risk and action plan**
- Add a calculated column `Risk Score` (0-6), then cards: Active staff with Risk Score >= 4, Avg Risk Score
- Column chart: Risk Score vs Attrition Rate (it should rise with the score)
- Bar chart: the effect of each factor on Attrition Rate
- Three text boxes with recommended actions, taken from your own top factors
```
Risk Score =
  IF(HR[OverTime] = "Yes", 1, 0) + IF(HR[JobSatisfaction] <= 2, 1, 0) + IF(HR[WorkLifeBalance] <= 2, 1, 0)
+ IF(HR[MonthlyIncome] < 3000, 1, 0) + IF(HR[YearsAtCompany] < 3, 1, 0) + IF(HR[Age] <= 30, 1, 0)

High Risk Active = CALCULATE(COUNTROWS(HR), HR[Attrition] = "No", HR[Risk Score] >= 4)
Pay Gap % = 1 - DIVIDE([Avg Income (Left)], [Avg Income (Stayed)])
```

## 4b. Make it look good and easy to read
1. **Theme:** View > Themes > Browse for themes > choose `HR_Purple_Theme.json`. Colours, fonts and good/bad colours are set for you.
2. **Page background:** Format page > Canvas background > colour `#F4F2FF`, transparency 0%.
3. **Header banner:** Insert > Shapes > Rectangle across the top, fill `#6C4CF1` (or a gradient to `#EC4899`), white title text such as "HR Attrition Overview".
4. **Cards:** one card per KPI. Format > Callout value size 28, turn on a white background and Border, set Category label on. Put the key number in purple and bad numbers (attrition) in red.
5. **Highlight the problem:** in bar charts use Visual > Bars > Conditional formatting > Rules, so the highest attrition bar is red and the rest light purple (`#C4B5FD`).
6. **Reference line:** Add further analysis > Constant line (or Average line) at the company attrition rate, dashed.
7. **Data labels on, gridlines off, axis titles off.** Titles should state what the chart shows: "Attrition rate by department".
8. **Insight box:** a text box at the bottom of each page with one sentence built from your own findings, for example "Overtime staff leave about 2x as often".
9. **Layout:** KPI cards on top, big charts in the middle, small charts at the bottom, with equal gaps. Align with View > Gridlines and Snap to grid.
10. **Navigation:** add page buttons (Insert > Buttons > Navigator > Page navigator) and use Sync slicers so filters follow the user.
11. Compare with the six pictures in `preview/`.

## 4b. Make it look good and easy to read
1. **Theme:** View > Themes > Browse for themes > choose `HR_Purple_Theme.json`. Colours, fonts and good/bad colours are set for you.
2. **Page background:** Format page > Canvas background > colour `#F4F2FF`, transparency 0%.
3. **Header banner:** Insert > Shapes > Rectangle across the top, fill `#6C4CF1` (or a gradient to `#EC4899`), white title text such as "HR Attrition Overview".
4. **Cards:** one card per KPI. Set callout value size 28, a white background and a border, and keep the category label on. Put the key number in purple and bad numbers (attrition) in red.
5. **Highlight the problem:** in bar charts use Bars > Conditional formatting > Rules, so the highest attrition bar is red and the rest light purple (`#C4B5FD`).
6. **Reference line:** Add further analysis > Constant line at the company attrition rate, dashed.
7. **Data labels on, gridlines off, axis titles off.** Chart titles should say what the chart shows: "Attrition rate by department".
8. **Insight box:** a text box at the bottom of each page with one sentence built from your own findings, for example "Overtime staff leave about 2x as often".
9. **Layout:** KPI cards on top, big charts in the middle, small charts at the bottom, with equal gaps. Use View > Gridlines and Snap to grid.
10. **Navigation:** add page buttons (Insert > Buttons > Navigator > Page navigator) and use Sync slicers so filters follow the user.
11. Compare with the six pictures in `preview/`.

## 5. Finish
- Use one theme (View > Themes), a title text box on each page, and the same slicer panel on every page (View > Sync slicers).
- Add a tooltip or a short text box with 3 findings per page.
- Save as `HR_Attrition_Dashboard.pbix`. File > Export > PDF for a copy to share.
- Publish to the Power BI Service only if you want a link. Do not publish real employee data publicly.

## 6. Write your findings from the real data
Fill these in after you build it (the numbers in `preview/` are from made-up data, so do not reuse them):
1. Which department and job role have the highest attrition rate?
2. How much higher is attrition for employees who work overtime?
3. Do leavers earn less on average than those who stay?
4. Which age group and tenure band leave most?
5. Recommendation: one action HR could take.
