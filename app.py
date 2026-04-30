import streamlit as st
import pandas as pd
import os
import openai

# --- Page Config ---
st.set_page_config(page_title="Health & Fitness Dashboard", layout="wide")

st.title("🏃 Health & Fitness Lifestyle Dashboard")

# --- Load data from Excel ---
excel_file = "health_summary.xlsx"

@st.cache_data
def load_data():
    sheets = pd.read_excel(excel_file, sheet_name=None)
    return sheets

data = load_data()

# --- Show Key Metrics ---
st.header("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

avg_sleep = data["Sleep_by_Occupation"]["sleep_duration"].mean()
avg_activity = data["Activity_by_AgeGroup"]["physical_activity_level"].mean()
avg_steps = data["Steps_by_Gender"]["daily_steps"].mean()
bmi_counts = data["BMI_Category_Counts"]["count"].sum()

col1.metric("Avg Sleep (hrs)", f"{avg_sleep:.2f}")
col2.metric("Avg Activity", f"{avg_activity:.1f}")
col3.metric("Avg Steps", f"{int(avg_steps)}")
col4.metric("Total BMI Records", f"{bmi_counts}")

# --- Charts Section ---
st.header("📈 Visualizations")

chart_folder = "charts"

col1, col2 = st.columns(2)
with col1:
    st.subheader("Sleep Duration by Occupation")
    st.image(os.path.join(chart_folder, "sleep_by_occupation.png"))

    st.subheader("Daily Steps by Gender")
    st.image(os.path.join(chart_folder, "steps_by_gender.png"))

with col2:
    st.subheader("Activity by Age Group")
    st.image(os.path.join(chart_folder, "activity_by_agegroup.png"))

    st.subheader("BMI Category Distribution")
    st.image(os.path.join(chart_folder, "bmi_distribution.png"))

# --- Data Tables Section ---
st.header("📑 Raw Data")
selected_sheet = st.selectbox("Choose data sheet:", list(data.keys()))
st.dataframe(data[selected_sheet])

# --- AI Lifestyle Suggestions ---
st.header("🤖 Personalized Health Suggestions")

# Input form for user
with st.form("health_form"):
    age = st.number_input("Enter your age", min_value=5, max_value=100, value=25)
    sleep = st.number_input("Average sleep hours", min_value=3.0, max_value=12.0, step=0.1)
    activity = st.number_input("Physical activity level (minutes/day)", min_value=0, max_value=300, value=30)
    stress = st.slider("Stress level (1=low, 10=high)", 1, 10, 5)
    bmi = st.selectbox("BMI Category", ["Underweight", "Normal", "Overweight", "Obese"])
    submit = st.form_submit_button("Get Suggestions")

if submit:
    try:
        # --- Use OpenAI (if you have API key) ---
        openai.api_key = os.getenv("OPENAI_API_KEY")  # set in environment variable
        user_prompt = (
            f"A {age}-year-old with {sleep} hours of sleep, "
            f"{activity} minutes of activity, stress level {stress}, "
            f"and BMI category {bmi}. "
            f"Give clear lifestyle improvement suggestions in 4-5 bullet points."
        )

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # free-tier or cheap model
            messages=[{"role": "user", "content": user_prompt}],
            max_tokens=200
        )
        suggestions = response["choices"][0]["message"]["content"]

    except Exception:
        # --- Fallback Rule-Based Suggestions ---
        suggestions = "✅ Suggestions:\n"
        if sleep < 7:
            suggestions += "- Try to increase your sleep to 7-8 hours daily.\n"
        if activity < 60:
            suggestions += "- Increase physical activity to at least 60 minutes.\n"
        if stress > 6:
            suggestions += "- Practice relaxation techniques like meditation or yoga.\n"
        if bmi in ["Overweight", "Obese"]:
            suggestions += "- Maintain a balanced diet and consult a nutritionist.\n"
        if bmi == "Underweight":
            suggestions += "- Add nutrient-rich calorie-dense foods to your diet.\n"

    st.success(suggestions)
