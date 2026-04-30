import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ✅ Make sure charts folder exists
os.makedirs("charts", exist_ok=True)

# 📥 Load Excel file with multiple sheets (created in Step 3)
excel_file = "health_summary.xlsx"

# --- 1. Sleep duration by occupation ---
sleep_df = pd.read_excel(excel_file, sheet_name="Sleep_by_Occupation", index_col=0)
plt.figure(figsize=(8,5))
sns.barplot(x=sleep_df.index, y=sleep_df["sleep_duration"], palette="viridis")
plt.xticks(rotation=45)
plt.ylabel("Avg Sleep Hours")
plt.title("Average Sleep Duration by Occupation")
plt.tight_layout()
plt.savefig("charts/sleep_by_occupation.png")
plt.close()

# --- 2. Physical activity by age group ---
activity_df = pd.read_excel(excel_file, sheet_name="Activity_by_AgeGroup", index_col=0)
plt.figure(figsize=(6,4))
sns.barplot(x=activity_df.index.astype(str), y=activity_df["physical_activity_level"], palette="coolwarm")
plt.ylabel("Avg Activity Level")
plt.title("Physical Activity by Age Group")
plt.tight_layout()
plt.savefig("charts/activity_by_agegroup.png")
plt.close()

# --- 3. Daily steps by gender ---
steps_df = pd.read_excel(excel_file, sheet_name="Steps_by_Gender", index_col=0)
plt.figure(figsize=(5,4))
sns.barplot(x=steps_df.index, y=steps_df["daily_steps"], palette="pastel")
plt.ylabel("Avg Daily Steps")
plt.title("Average Daily Steps by Gender")
plt.tight_layout()
plt.savefig("charts/steps_by_gender.png")
plt.close()

# --- 4. BMI category counts ---
bmi_df = pd.read_excel(excel_file, sheet_name="BMI_Category_Counts", index_col=0)
plt.figure(figsize=(6,4))
sns.barplot(x=bmi_df.index, y=bmi_df["count"], palette="Set2")
plt.ylabel("Count")
plt.title("BMI Category Distribution")
plt.tight_layout()
plt.savefig("charts/bmi_distribution.png")
plt.close()

print("✅ Charts generated in 'charts/' folder")
