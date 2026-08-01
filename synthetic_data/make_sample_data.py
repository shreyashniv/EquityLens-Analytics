import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# ── SEED FOR REPRODUCIBILITY ──
np.random.seed(42)
random.seed(42)

# ── OUTPUT PATHS ──
RAW = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
REF = os.path.join(os.path.dirname(__file__), '..', 'data', 'reference')
os.makedirs(RAW, exist_ok=True)
os.makedirs(REF, exist_ok=True)

print("Generating EquityLens synthetic data...")

# ════════════════════════════════════════════
# 1. REFERENCE — GEOGRAPHY & DEPRIVATION
# ════════════════════════════════════════════
regions = [
    ("North East", "Newcastle upon Tyne", 42.1, 1),
    ("North East", "Sunderland", 45.3, 1),
    ("North West", "Manchester", 38.7, 1),
    ("North West", "Liverpool", 41.2, 1),
    ("North West", "Blackpool", 44.8, 1),
    ("Yorkshire", "Leeds", 35.4, 2),
    ("Yorkshire", "Bradford", 39.1, 1),
    ("Yorkshire", "Sheffield", 33.2, 2),
    ("East Midlands", "Nottingham", 36.8, 2),
    ("East Midlands", "Leicester", 34.5, 2),
    ("East Midlands", "Derby", 30.1, 3),
    ("West Midlands", "Birmingham", 37.9, 1),
    ("West Midlands", "Coventry", 31.4, 2),
    ("West Midlands", "Wolverhampton", 40.2, 1),
    ("East of England", "Norwich", 28.3, 3),
    ("East of England", "Cambridge", 18.2, 5),
    ("East of England", "Luton", 33.7, 2),
    ("London", "Tower Hamlets", 43.6, 1),
    ("London", "Hackney", 41.1, 1),
    ("London", "Westminster", 22.4, 4),
    ("London", "Richmond", 12.3, 5),
    ("London", "Kensington", 15.7, 5),
    ("South East", "Brighton", 26.1, 3),
    ("South East", "Oxford", 19.8, 4),
    ("South East", "Southampton", 29.4, 3),
    ("South West", "Bristol", 24.7, 3),
    ("South West", "Plymouth", 35.6, 2),
    ("South West", "Cornwall", 31.2, 2),
]

dep_band_map = {1: "Most Deprived", 2: "More Deprived",
                3: "Average", 4: "Less Deprived", 5: "Least Deprived"}

geo_rows = []
for region, area, imd_score, dep_quintile in regions:
    geo_rows.append({
        "region": region,
        "area_name": area,
        "imd_score": imd_score,
        "deprivation_quintile": dep_quintile,
        "deprivation_band": dep_band_map[dep_quintile],
        "is_rural": 1 if area in ["Cornwall", "Norwich", "Cambridge", "Plymouth"] else 0,
        "population_estimate": np.random.randint(80000, 350000)
    })

geo_df = pd.DataFrame(geo_rows)
geo_df.to_csv(f"{REF}/geography_deprivation_lookup.csv", index=False)
print(f"  geography_deprivation_lookup.csv — {len(geo_df)} rows")

# ════════════════════════════════════════════
# 2. REFERENCE — LOOKUPS
# ════════════════════════════════════════════

# Age bands
age_bands = pd.DataFrame({
    "age_band_code": ["AB1", "AB2", "AB3", "AB4", "AB5", "AB6"],
    "age_band_label": ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"],
    "min_age": [18, 25, 35, 45, 55, 65],
    "max_age": [24, 34, 44, 54, 64, 90]
})
age_bands.to_csv(f"{REF}/age_band_lookup.csv", index=False)

# Ethnicity
ethnicity_lookup = pd.DataFrame({
    "ethnicity_code": ["WB", "WO", "MI", "AS", "BL", "OT"],
    "ethnicity_label": [
        "White British", "White Other", "Mixed",
        "Asian or Asian British", "Black or Black British", "Other"
    ],
    "population_pct": [0.59, 0.06, 0.03, 0.16, 0.04, 0.12]
})
ethnicity_lookup.to_csv(f"{REF}/ethnicity_lookup.csv", index=False)

# Deprivation bands
dep_lookup = pd.DataFrame({
    "deprivation_quintile": [1, 2, 3, 4, 5],
    "deprivation_band": ["Most Deprived", "More Deprived", "Average",
                         "Less Deprived", "Least Deprived"],
    "expected_uptake_adjustment": [-0.18, -0.10, 0.0, 0.08, 0.15]
})
dep_lookup.to_csv(f"{REF}/deprivation_band_lookup.csv", index=False)

# Service types
service_lookup = pd.DataFrame({
    "service_code": ["CERV", "BREA", "BOWL", "FLU", "NHSHC", "DIAB", "CARD"],
    "service_name": [
        "Cervical Screening", "Breast Screening", "Bowel Screening",
        "Flu Vaccination", "NHS Health Check", "Diabetes Prevention",
        "Cardiovascular Risk Check"
    ],
    "eligible_min_age": [25, 50, 60, 18, 40, 40, 40],
    "eligible_max_age": [64, 70, 74, 90, 74, 74, 74],
    "eligible_gender": ["F", "F", "ALL", "ALL", "ALL", "ALL", "ALL"],
    "national_avg_uptake_pct": [0.72, 0.68, 0.58, 0.52, 0.48, 0.42, 0.45]
})
service_lookup.to_csv(f"{REF}/service_type_lookup.csv", index=False)

print("  Reference lookup tables — 4 files")

# ════════════════════════════════════════════
# 3. POPULATION DEMOGRAPHICS
# ════════════════════════════════════════════
N_PEOPLE = 50000

areas = geo_df["area_name"].tolist()
area_dep = dict(zip(geo_df["area_name"], geo_df["deprivation_quintile"]))
area_region = dict(zip(geo_df["area_name"], geo_df["region"]))
area_imd = dict(zip(geo_df["area_name"], geo_df["imd_score"]))
area_rural = dict(zip(geo_df["area_name"], geo_df["is_rural"]))

ethnicities = ["WB", "WO", "MI", "AS", "BL", "OT"]
eth_probs = [0.59, 0.06, 0.03, 0.16, 0.04, 0.12]

age_band_labels = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
age_band_codes = ["AB1", "AB2", "AB3", "AB4", "AB5", "AB6"]
age_ranges = [(18, 24), (25, 34), (35, 44), (45, 54), (55, 64), (65, 90)]

person_areas = np.random.choice(areas, N_PEOPLE)
person_eth = np.random.choice(ethnicities, N_PEOPLE, p=eth_probs)
person_gender = np.random.choice(["M", "F"], N_PEOPLE, p=[0.49, 0.51])

# Age — skew older in more deprived areas
person_ages = []
for area in person_areas:
    dep = area_dep[area]
    if dep == 1:
        age_probs = [0.12, 0.18, 0.20, 0.22, 0.16, 0.12]
    elif dep == 2:
        age_probs = [0.12, 0.17, 0.19, 0.21, 0.17, 0.14]
    else:
        age_probs = [0.14, 0.18, 0.18, 0.20, 0.17, 0.13]
    ab_idx = np.random.choice(len(age_ranges), p=age_probs)
    age = np.random.randint(age_ranges[ab_idx][0], age_ranges[ab_idx][1] + 1)
    person_ages.append(age)

person_ages = np.array(person_ages)

def get_age_band(age):
    for i, (lo, hi) in enumerate(age_ranges):
        if lo <= age <= hi:
            return age_band_codes[i], age_band_labels[i]
    return "AB6", "65+"

ab_codes, ab_labels = zip(*[get_age_band(a) for a in person_ages])

# Digital exclusion — higher in deprived/older
def digital_excluded(area, age):
    dep = area_dep[area]
    base = 0.05
    if dep == 1: base += 0.20
    elif dep == 2: base += 0.12
    if age >= 65: base += 0.18
    elif age >= 55: base += 0.08
    return int(np.random.random() < min(base, 0.55))

digital_excl = [digital_excluded(a, ag) for a, ag in zip(person_areas, person_ages)]

# Language barrier
def lang_barrier(eth):
    return int(np.random.random() < (0.20 if eth in ["AS", "BL", "OT"] else 0.03))

lang_barriers = [lang_barrier(e) for e in person_eth]

pop_df = pd.DataFrame({
    "person_id": [f"P{str(i).zfill(6)}" for i in range(1, N_PEOPLE + 1)],
    "area_name": person_areas,
    "region": [area_region[a] for a in person_areas],
    "deprivation_quintile": [area_dep[a] for a in person_areas],
    "deprivation_band": [dep_band_map[area_dep[a]] for a in person_areas],
    "imd_score": [area_imd[a] for a in person_areas],
    "is_rural": [area_rural[a] for a in person_areas],
    "age": person_ages,
    "age_band_code": ab_codes,
    "age_band_label": ab_labels,
    "gender": person_gender,
    "ethnicity_code": person_eth,
    "ethnicity_label": [ethnicity_lookup.set_index("ethnicity_code").loc[e, "ethnicity_label"] for e in person_eth],
    "digital_exclusion_flag": digital_excl,
    "language_barrier_flag": lang_barriers,
    "registration_date": pd.to_datetime("2020-01-01") + pd.to_timedelta(
        np.random.randint(0, 1460, N_PEOPLE), unit="D")
})

pop_df.to_csv(f"{RAW}/population_demographics_raw.csv", index=False)
print(f"  population_demographics_raw.csv — {len(pop_df)} rows")

# ════════════════════════════════════════════
# 4. SERVICE UPTAKE
# ════════════════════════════════════════════
uptake_rows = []
service_rows_list = service_lookup.to_dict("records")

for _, person in pop_df.iterrows():
    for svc in service_rows_list:
        # Eligibility check
        if person["age"] < svc["eligible_min_age"]: continue
        if person["age"] > svc["eligible_max_age"]: continue
        if svc["eligible_gender"] != "ALL" and person["gender"] != svc["eligible_gender"]: continue

        # Base uptake rate
        base_rate = svc["national_avg_uptake_pct"]

        # Deprivation adjustment — most deprived areas have lower uptake
        dep_adj = dep_lookup.set_index("deprivation_quintile").loc[
            person["deprivation_quintile"], "expected_uptake_adjustment"]

        # Ethnicity adjustment
        eth_adj = 0.0
        if person["ethnicity_code"] in ["AS", "BL", "OT"]:
            eth_adj = -0.08
        elif person["ethnicity_code"] == "MI":
            eth_adj = -0.04

        # Age adjustment
        age_adj = 0.05 if person["age"] >= 55 else (-0.06 if person["age"] <= 24 else 0.0)

        # Digital exclusion adjustment
        dig_adj = -0.10 if person["digital_exclusion_flag"] == 1 else 0.0

        # Rural adjustment
        rural_adj = -0.06 if person["is_rural"] == 1 else 0.0

        # Language barrier
        lang_adj = -0.08 if person["language_barrier_flag"] == 1 else 0.0

        uptake_rate = max(0.05, min(0.95,
            base_rate + dep_adj + eth_adj + age_adj + dig_adj + rural_adj + lang_adj))

        invited = 1
        took_up = int(np.random.random() < uptake_rate)

        uptake_rows.append({
            "uptake_id": f"U{len(uptake_rows)+1:07d}",
            "person_id": person["person_id"],
            "service_code": svc["service_code"],
            "service_name": svc["service_name"],
            "area_name": person["area_name"],
            "region": person["region"],
            "deprivation_quintile": person["deprivation_quintile"],
            "deprivation_band": person["deprivation_band"],
            "ethnicity_code": person["ethnicity_code"],
            "age_band_code": person["age_band_code"],
            "gender": person["gender"],
            "invited": invited,
            "took_up": took_up,
            "uptake_rate_applied": round(uptake_rate, 4),
            "digital_exclusion_flag": person["digital_exclusion_flag"],
            "rural_flag": person["is_rural"],
            "invitation_date": pd.Timestamp("2023-01-01") + pd.Timedelta(
                days=int(np.random.randint(0, 365)))
        })

uptake_df = pd.DataFrame(uptake_rows)
uptake_df.to_csv(f"{RAW}/service_uptake_raw.csv", index=False)
print(f"  service_uptake_raw.csv — {len(uptake_df)} rows")

# ════════════════════════════════════════════
# 5. APPOINTMENT ATTENDANCE
# ════════════════════════════════════════════
att_rows = []

# Only people who were invited and took up get appointments
invited_uptake = uptake_df[uptake_df["took_up"] == 1].sample(
    min(80000, len(uptake_df[uptake_df["took_up"] == 1])),
    random_state=42)

dna_reasons = ["Forgot", "Transport issue", "Work/caring commitment",
               "Felt well", "Anxiety about appointment", "Did not receive letter"]

for _, row in invited_uptake.iterrows():
    person = pop_df[pop_df["person_id"] == row["person_id"]].iloc[0]

    # DNA rate — higher in deprived, younger, digital excluded
    base_dna = 0.08
    dep = person["deprivation_quintile"]
    if dep == 1: base_dna += 0.10
    elif dep == 2: base_dna += 0.05
    if person["age"] <= 34: base_dna += 0.07
    if person["digital_exclusion_flag"] == 1: base_dna += 0.05
    if person["language_barrier_flag"] == 1: base_dna += 0.06

    dna_rate = min(base_dna, 0.45)
    attended = int(np.random.random() > dna_rate)

    appt_date = row["invitation_date"] + pd.Timedelta(days=int(np.random.randint(7, 84)))

    att_rows.append({
        "attendance_id": f"A{len(att_rows)+1:07d}",
        "person_id": row["person_id"],
        "service_code": row["service_code"],
        "service_name": row["service_name"],
        "area_name": row["area_name"],
        "region": row["region"],
        "deprivation_quintile": row["deprivation_quintile"],
        "deprivation_band": row["deprivation_band"],
        "ethnicity_code": row["ethnicity_code"],
        "age_band_code": row["age_band_code"],
        "gender": row["gender"],
        "appointment_date": appt_date,
        "attended": attended,
        "dna_flag": 1 - attended,
        "dna_reason": np.random.choice(dna_reasons) if not attended else None,
        "followup_booked": int(np.random.random() < 0.6) if not attended else 0,
        "digital_exclusion_flag": person["digital_exclusion_flag"],
        "rural_flag": person["is_rural"]
    })

att_df = pd.DataFrame(att_rows)
att_df.to_csv(f"{RAW}/appointment_attendance_raw.csv", index=False)
print(f"  appointment_attendance_raw.csv — {len(att_df)} rows")

# ════════════════════════════════════════════
# 6. SCREENING PROGRAMME
# ════════════════════════════════════════════
screening_services = ["CERV", "BREA", "BOWL"]
screening_df = uptake_df[uptake_df["service_code"].isin(screening_services)].copy()

screening_df["screening_id"] = [f"S{i:07d}" for i in range(1, len(screening_df) + 1)]
screening_df["result_recorded"] = screening_df["took_up"]
screening_df["abnormal_result_flag"] = screening_df["took_up"].apply(
    lambda x: int(np.random.random() < 0.06) if x == 1 else 0)
screening_df["referral_required"] = screening_df["abnormal_result_flag"]
screening_df["programme_year"] = "2023-24"

screening_out = screening_df[[
    "screening_id", "person_id", "service_code", "service_name",
    "area_name", "region", "deprivation_quintile", "deprivation_band",
    "ethnicity_code", "age_band_code", "gender", "invited", "took_up",
    "result_recorded", "abnormal_result_flag", "referral_required",
    "programme_year", "digital_exclusion_flag", "rural_flag"
]]
screening_out.to_csv(f"{RAW}/screening_programme_raw.csv", index=False)
print(f"  screening_programme_raw.csv — {len(screening_out)} rows")

# ════════════════════════════════════════════
# 7. OUTREACH ACTIVITY
# ════════════════════════════════════════════
# Target people who did not take up services — most deprived areas
non_uptake = uptake_df[uptake_df["took_up"] == 0]
non_uptake_deprived = non_uptake[non_uptake["deprivation_quintile"].isin([1, 2])]
outreach_sample = non_uptake_deprived.sample(
    min(5000, len(non_uptake_deprived)), random_state=42)

outreach_types = ["Community Event", "GP Letter", "Phone Call",
                  "Community Health Worker", "Social Media", "Door Knock"]

outreach_rows = []
for _, row in outreach_sample.iterrows():
    outreach_type = np.random.choice(outreach_types)
    success_rate = 0.35 if outreach_type == "Community Health Worker" else \
                   0.28 if outreach_type == "GP Letter" else \
                   0.22 if outreach_type == "Phone Call" else 0.15
    converted = int(np.random.random() < success_rate)

    outreach_rows.append({
        "outreach_id": f"O{len(outreach_rows)+1:06d}",
        "person_id": row["person_id"],
        "service_code": row["service_code"],
        "area_name": row["area_name"],
        "region": row["region"],
        "deprivation_quintile": row["deprivation_quintile"],
        "deprivation_band": row["deprivation_band"],
        "ethnicity_code": row["ethnicity_code"],
        "outreach_type": outreach_type,
        "outreach_date": pd.Timestamp("2023-04-01") + pd.Timedelta(
            days=int(np.random.randint(0, 365))),
        "converted_to_uptake": converted,
        "digital_exclusion_flag": row["digital_exclusion_flag"],
        "rural_flag": row["rural_flag"]
    })

outreach_df = pd.DataFrame(outreach_rows)
outreach_df.to_csv(f"{RAW}/outreach_activity_raw.csv", index=False)
print(f"  outreach_activity_raw.csv — {len(outreach_df)} rows")

# ════════════════════════════════════════════
# SUMMARY
# ════════════════════════════════════════════
print("\nAll files generated successfully!")
print(f"\nData summary:")
print(f"  Population:          {len(pop_df):,} people")
print(f"  Service uptake:      {len(uptake_df):,} records")
print(f"  Appointment attend:  {len(att_df):,} records")
print(f"  Screening records:   {len(screening_out):,} records")
print(f"  Outreach contacts:   {len(outreach_df):,} records")

overall_uptake = uptake_df["took_up"].mean() * 100
print(f"\nKey statistics:")
print(f"  Overall uptake rate: {overall_uptake:.1f}%")
print(f"  Overall DNA rate:    {att_df['dna_flag'].mean()*100:.1f}%")
print(f"\nUptake by deprivation:")
dep_uptake = uptake_df.groupby("deprivation_band")["took_up"].mean() * 100
print(dep_uptake.sort_values())