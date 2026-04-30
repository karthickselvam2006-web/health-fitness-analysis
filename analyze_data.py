import pandas as pd

# 📥 Load cleaned data
df = pd.read_csv("raw_person_data.csv")   # from Step 2

print("✅ Cleaned data loaded")
print(df.head())

# --- Analyses ---

# 1. Average sleep duration by occupation
avg_sleep_by_occ = df.groupby("occupation")["sleep_duration"].mean()

# 2. Average physical activity level by age group
df["age_group"] = pd.cut(
    df["age"], 
    bins=[0,18,35,50,65,100],
    labels=["Child","Young Adult","Adult","Middle-aged","Senior"]
)
avg_activity_by_age = df.groupby("age_group")["physical_activity_level"].mean()

# 3. Stress level vs sleep quality correlation
stress_sleep_corr = df["stress_level"].corr(df["sleep_quality"])

# 4. Daily steps average by gender
avg_steps_by_gender = df.groupby("gender")["daily_steps"].mean()

# 5. BMI category counts
bmi_counts = df["bmi_category"].value_counts()

# --- Save to Excel with multiple sheets ---
with pd.ExcelWriter("health_summary.xlsx") as writer:
    avg_sleep_by_occ.to_excel(writer, sheet_name="Sleep_by_Occupation")
    avg_activity_by_age.to_excel(writer, sheet_name="Activity_by_AgeGroup")
    avg_steps_by_gender.to_excel(writer, sheet_name="Steps_by_Gender")
    bmi_counts.to_excel(writer, sheet_name="BMI_Category_Counts")

    # Save correlation as a tiny DataFrame
    pd.DataFrame({"Stress_Sleep_Correlation": [stress_sleep_corr]}).to_excel(
        writer, sheet_name="Correlations", index=False
    )

print("✅ All summaries saved to health_summary.xlsx (multiple sheets)")
