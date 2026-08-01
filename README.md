# EquityLens
### Population Health Inequalities and Preventive Care Access Analytics

![Python](https://img.shields.io/badge/Python-3.9-3776AB?logo=python)
![PowerBI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi)
![Status](https://img.shields.io/badge/Status-Complete-009639)

> *Who isn't showing up for preventive care — and why?*

## Project Purpose
EquityLens is a population health analytics platform that examines inequalities in preventive care access across England. It analyses uptake rates, missed appointments, and outreach effectiveness across deprivation bands, ethnic groups, and geographic regions.

## Key Findings
| Metric | Value |
|---|---|
| Population analysed | 50,000 people |
| Overall preventive care uptake | 40.2% |
| Most deprived uptake rate | 29.3% |
| Least deprived uptake rate | 61.8% |
| Deprivation uptake gap | 32.5 percentage points |
| Overall DNA rate | 13.7% |
| Most deprived DNA rate | 19.5% |
| Best outreach method | Community Health Worker (35% conversion) |

## Dashboard — 6 Pages
| Page | Description |
|---|---|
| Overview | National KPIs and headline inequality metrics |
| Deprivation Patterns | Uptake heatmap by service and deprivation band |
| Ethnicity and Access | Uptake and DNA rates by ethnic group |
| DNA and Follow Up | Missed appointment patterns |
| Geographic Comparison | Regional uptake variation across England |
| Intervention Priority | Outreach effectiveness and where to focus resources |

## How to Run
```bash
git clone https://github.com/Devyang111/equitylens-analytics.git
cd equitylens-analytics
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python synthetic_data/make_sample_data.py
```

## Author
**Devyang Panchani**
MSc Data Science and Analytics | Brunel University London
