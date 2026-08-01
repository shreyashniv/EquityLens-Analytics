# Analytical Method

## 1. Data Generation
Synthetic population of 50,000 individuals generated using Python with NumPy and pandas. Deprivation, ethnicity, age, gender, digital exclusion, and rural flags assigned using probability distributions grounded in NHS and ONS patterns.

## 2. Uptake Rate Modelling
Base uptake rates from NHS England screening statistics. Adjustments per individual:
- Deprivation quintile: -18% to +15%
- Ethnicity: -8% for Black, Asian, Other groups
- Age: -6% for 18-24, +5% for 55+
- Digital exclusion: -10%
- Rural location: -6%
- Language barrier: -8%

## 3. DNA Rate Modelling
Base DNA rate 8%. Additive adjustments for deprivation (+10%), young age (+7%), digital exclusion (+5%), language barrier (+6%).

## 4. Outreach Effectiveness
Contacts targeted at non-uptake population in most deprived quintiles. Conversion rates: Community Health Worker 35%, GP Letter 28%, Phone Call 22%, others 15%.
