# HR_Performance_and_Attrition_Dashboard (Power BI)

Dashboard on employee performance and attrition: who leaves, why, and where HR should act.

> **Sample data notice:** `data/hr_employee_sample.csv` and the pictures in `preview/` use made-up data with the same columns as the IBM HR Analytics Attrition dataset. They show the layout, not real findings.

## Preview (sample data)
![Overview](preview/page1_overview.png)
![Why people leave](preview/page2_why_people_leave.png)
![Performance](preview/page3_performance.png)
![Demographics](preview/page4_demographics.png)
![Pay and rewards](preview/page5_compensation.png)
![Risk and action plan](preview/page6_risk_and_actions.png)

## Preview (sample data)
![Overview](preview/page1_overview.png)
![Why people leave](preview/page2_why_people_leave.png)
![Performance](preview/page3_performance.png)
![Demographics](preview/page4_demographics.png)
![Pay and rewards](preview/page5_compensation.png)
![Risk and action plan](preview/page6_risk_and_actions.png)

## Questions answered
1. What is the attrition rate overall and by department, role, age and tenure?
2. Do overtime, low pay, low satisfaction or poor work-life balance go with leaving?
3. How is performance related to attrition and income?

## Tools
Power BI (Power Query, DAX), CSV data. A Python script draws the preview picture.

## Files
| File | Purpose |
|---|---|
| `powerbi/BUILD_GUIDE.md` | Power Query steps, 4 calculated columns, 16 DAX measures and the 6 report pages |
| `data/hr_employee_sample.csv` | 1,470 made-up employees (IBM column names) |
| `preview/page1_overview.png`, `page2_why_people_leave.png`, `page3_performance.png`, `page4_demographics.png`, `page5_compensation.png`, `page6_risk_and_actions.png` | What the 6 dashboard pages should look like |
| `powerbi/HR_Purple_Theme.json` | Power BI colour theme: import it to get the same look |
| `make_preview.py` | Redraws the preview: `python make_preview.py path/to/real.csv` |
| `make_sample_data.py` | Creates the sample data |

## How to use
1. Open `powerbi/BUILD_GUIDE.md` and follow it in Power BI Desktop.
2. Use the real IBM dataset for real findings.
3. Save the `.pbix`, then add screenshots of your pages and your findings here.

## Author
Gundlapalli Divya | [GitHub](https://github.com/gundlapallidivya) | [LinkedIn](https://linkedin.com/in/divya-gundlapalli-9aa2a9293)
