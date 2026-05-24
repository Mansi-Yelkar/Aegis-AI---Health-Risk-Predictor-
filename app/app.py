import streamlit as st
import pandas as pd
import numpy as np
import os

# Set page config FIRST
st.set_page_config(
    page_title="Aegis AI - Health Risk Predictor",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Imports from modular files
from utils import load_health_model, load_preprocessor, inject_custom_css
from recommendation import generate_diet_plan, generate_exercise_plan, generate_sleep_guidelines, generate_preventive_advice
from dashboard import load_cohort_data, create_risk_gauge, create_bmi_gauge, create_cohort_map, create_lifestyle_comparison

# 1. Inject Custom Premium CSS
inject_custom_css()

# 2. Load ML Models and preprocessors
model = load_health_model()
preprocessor = load_preprocessor()

# Session State Initialization
if "prediction_made" not in st.session_state:
    st.session_state.prediction_made = False
if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

# 3. Sidebar Input Form Setup
st.sidebar.markdown(
    """
    <div style='text-align: center; margin-bottom: 20px;'>
        <h2 style='color: #10b981; margin-bottom: 5px; font-family: Outfit;'>📋 Aegis Assessment</h2>
        <p style='color: #8892b0; font-size: 0.85rem;'>Provide your lifestyle and biological metrics below.</p>
    </div>
    """, 
    unsafe_allow_html=True
)

# Demographics Section
st.sidebar.markdown("<h4 style='color: #4facfe; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 5px;'>1. Demographics</h4>", unsafe_allow_html=True)
age = st.sidebar.slider("Age (Years)", min_value=18, max_value=100, value=35)
col_h, col_w = st.sidebar.columns(2)
with col_h:
    height = st.sidebar.number_input("Height (cm)", min_value=100, max_value=230, value=170)
with col_w:
    weight = st.sidebar.number_input("Weight (kg)", min_value=30, max_value=250, value=70)

# Married & Profession mapping
col_mar, col_prof = st.sidebar.columns(2)
with col_mar:
    married_input = st.sidebar.selectbox("Married Status", ["No", "Yes"])
with col_prof:
    if preprocessor:
        professions = sorted([p.replace("_", " ").title() for p in preprocessor["profession_list"]])
        profession_input = st.sidebar.selectbox("Profession", professions)
    else:
        profession_input = st.sidebar.selectbox("Profession", ["Office Worker", "Doctor", "Engineer", "Teacher", "Artist", "Driver", "Farmer", "Student"])

# Lifestyle Section
st.sidebar.markdown("<h4 style='color: #4facfe; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 5px;'>2. Daily Lifestyle</h4>", unsafe_allow_html=True)
exercise_input = st.sidebar.selectbox("Exercise Habits", ["None", "Low", "Medium", "High"], index=2)
sleep_hours = st.sidebar.slider("Sleep Hours / Day", min_value=2.0, max_value=12.0, value=7.0, step=0.5)
sugar_input = st.sidebar.selectbox("Sugar Consumption", ["Low", "Medium", "High"], index=1)

# Health habits
col_smk, col_alc = st.sidebar.columns(2)
with col_smk:
    smoking_input = st.sidebar.selectbox("Smoking?", ["No", "Yes"])
with col_alc:
    alcohol_input = st.sidebar.selectbox("Alcohol?", ["No", "Yes"])

# Dynamic BMI calculations
dynamic_bmi = weight / ((height / 100) ** 2)



# Action button
st.sidebar.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
run_assessment = st.sidebar.button("🔮 Run Health Assessment")

# --- Process Assessment Action ---
if run_assessment:
    if not model or not preprocessor:
        st.error("Error: Classifier models could not be loaded. Please run 'scripts/train.py' first!")
    else:
        # Preprocessing inputs
        # Mapping Binary inputs
        smoking_val = 1 if smoking_input == "Yes" else 0
        alcohol_val = 1 if alcohol_input == "Yes" else 0
        married_val = 1 if married_input == "Yes" else 0
        
        # Mapping Ordinal inputs
        exercise_val = preprocessor["exercise_map"][exercise_input.lower()]
        sugar_val = preprocessor["sugar_map"][sugar_input.lower()]
        
        # Mapping Profession
        clean_prof_key = profession_input.lower().replace(" ", "_")
        if clean_prof_key in preprocessor["profession_list"]:
            profession_idx = preprocessor["profession_encoder"].transform([clean_prof_key])[0]
        else:
            profession_idx = 0
            
        # Construct raw DataFrame to fit StandardScaler column indexes
        raw_inputs = pd.DataFrame([{
            'age': age,
            'weight': weight,
            'height': height,
            'exercise': exercise_val,
            'sleep': sleep_hours,
            'sugar_intake': sugar_val,
            'smoking': smoking_val,
            'alcohol': alcohol_val,
            'married': married_val,
            'profession': profession_idx,
            'bmi': dynamic_bmi
        }])
        
        # Standardize numerical variables
        scaled_inputs = raw_inputs.copy()
        num_cols = preprocessor["num_cols"]
        scaled_inputs[num_cols] = preprocessor["scaler"].transform(raw_inputs[num_cols])
        
        # Classifier Inference
        pred_label_idx = model.predict(scaled_inputs)[0]
        probs = model.predict_proba(scaled_inputs)[0]
        pred_prob = probs[pred_label_idx]
        
        # Save results in Session State
        risk_labels = {0: "Low", 1: "High"}
        st.session_state.prediction_result = {
            "risk_label": risk_labels[pred_label_idx],
            "risk_prob": pred_prob,
            "all_probs": probs,
            "age": age,
            "weight": weight,
            "height": height,
            "bmi": dynamic_bmi,
            "sleep": sleep_hours,
            "exercise_desc": exercise_input,
            "exercise_val": exercise_val,
            "sugar_desc": sugar_input,
            "sugar_val": sugar_val,
            "smoking": smoking_val,
            "alcohol": alcohol_val,
            "married": married_val,
            "profession_name": profession_input
        }
        st.session_state.prediction_made = True
        st.success("🔮 Analysis completed! Select the tabs below to explore details.")

# --- Main App Frame ---
st.markdown(
    """
    <div style='margin-bottom: 25px;'>
        <h1 style='font-family: Outfit; font-weight: 700; margin-bottom: 0px;'>
            🛡️ <span class='gradient-text-blue'>AEGIS AI</span> Health Predictor
        </h1>
        <p style='color: #8892b0; font-size: 1.1rem; margin-top: 5px;'>
            Supervised Clinical-grade Analytics Dashboard and Preventive Diet Recommendations
        </p>
    </div>
    """, 
    unsafe_allow_html=True
)

# App Navigation Tabs
tab_assessment, tab_dashboard, tab_recommendation = st.tabs([
    "🩺 Assessment Portal",
    "📊 Smart Analytics Dashboard",
    "🥗 Diet & Lifestyle Plans"
])

# Loading cohort dataset once for visualization comparisons
cohort_df = load_cohort_data()

# ----------------- TAB 1: Assessment Portal -----------------
with tab_assessment:
    if not st.session_state.prediction_made:
        st.markdown(
            """
            <div class='glass-card' style='text-align: center; padding: 40px;'>
                <h3 style='color: #ffffff; margin-bottom: 15px;'>Welcome to Aegis Health Analytics Portal</h3>
                <p style='color: #8892b0; max-width: 700px; margin: 0 auto 25px auto;'>
                    Our advanced Random Forest classification model evaluates your biometric features and daily habits to calculate systemic chronic risk index levels. 
                </p>
                <div style='display: inline-block; text-align: left; background: rgba(255,255,255,0.02); border: 1px dashed rgba(255,255,255,0.1); border-radius: 10px; padding: 20px; max-width: 500px;'>
                    <h5 style='color: #4facfe; margin-top: 0;'>🚀 Getting Started:</h5>
                    <ul style='color: #8892b0; font-size: 0.95rem; margin-bottom: 0; padding-left: 20px;'>
                        <li>Input your demographics (Age, weight, height) in the Sidebar.</li>
                        <li>Log your daily habits (exercise frequency, sugar intake, sleep hours).</li>

                        <li>Click <b>Run Health Assessment</b> to train predictions!</li>
                    </ul>
                </div>
            </div>
            """, 
            unsafe_allow_html=True
        )
    else:
        res = st.session_state.prediction_result
        risk_label = res["risk_label"]
        risk_prob = res["risk_prob"]
        
        # Beautiful glassmorphic alert box depending on risk category
        if risk_label == "Low":
            alert_html = f"""
            <div class='glass-card' style='border-left: 6px solid #10b981; background: linear-gradient(90deg, rgba(16, 185, 129, 0.05) 0%, rgba(0,0,0,0) 100%);'>
                <h3 style='color: #10b981; margin-bottom: 8px; font-family: Outfit;'>✓ Wellness Status: LOW RISK ({risk_prob*100:.1f}%)</h3>
                <p style='color: #8892b0; margin-bottom: 0; font-size: 1.05rem;'>
                    Excellent job! The machine learning predictive model projects a low systemic health risk based on your lifestyle parameters. 
                    Your current configurations reflect clean biological markers. Keep maintaining these metrics!
                </p>
            </div>
            """
        else:
            alert_html = f"""
            <div class='glass-card' style='border-left: 6px solid #ef4444; background: linear-gradient(90deg, rgba(239, 68, 68, 0.05) 0%, rgba(0,0,0,0) 100%);'>
                <h3 style='color: #ef4444; margin-bottom: 8px; font-family: Outfit;'>⚠️ Warning Alert: HIGH RISK ({risk_prob*100:.1f}%)</h3>
                <p style='color: #8892b0; margin-bottom: 0; font-size: 1.05rem;'>
                    Aegis analysis indicates a elevated health risk level based on your custom profile. 
                    This calculation is driven by high-risk triggers (e.g. smoking habits, excessive sugar, elevated body mass, or sleep deficiencies). 
                    Explore the <b>Diet & Lifestyle Plans</b> tab for targeted clinical-grade adjustments.
                </p>
            </div>
            """
            
        st.markdown(alert_html, unsafe_allow_html=True)
        
        # Render a quick metrics grid
        # BMI Category Mapping
        if res["bmi"] < 18.5: bmi_cat = "Underweight"
        elif res["bmi"] < 25: bmi_cat = "Normal"
        elif res["bmi"] < 30: bmi_cat = "Overweight"
        else: bmi_cat = "Obese"
        
        st.markdown(
            f"""
            <div class='metric-container'>
                <div class='metric-card'>
                    <div class='metric-title'>Calculated BMI</div>
                    <div class='metric-value'>{res["bmi"]:.1f}</div>
                    <div style='color: #8892b0; font-size: 0.8rem; margin-top: 5px;'>Category: {bmi_cat}</div>
                </div>
                <div class='metric-card'>
                    <div class='metric-title'>Sleep Quality</div>
                    <div class='metric-value'>{res["sleep"]} hrs</div>
                    <div style='color: #8892b0; font-size: 0.8rem; margin-top: 5px;'>Target: 7-9 hours</div>
                </div>
                <div class='metric-card'>
                    <div class='metric-title'>Exercise Habits</div>
                    <div class='metric-value'>{res["exercise_desc"]}</div>
                    <div style='color: #8892b0; font-size: 0.8rem; margin-top: 5px;'>Activity Index</div>
                </div>
                <div class='metric-card'>
                    <div class='metric-title'>Smoking Status</div>
                    <div class='metric-value {"metric-value-red" if res["smoking"] == 1 else "metric-value-green"}'>
                        {"Yes" if res["smoking"] == 1 else "No"}
                    </div>
                    <div style='color: #8892b0; font-size: 0.8rem; margin-top: 5px;'>Toxic Biomarker</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Direct Action-Item Checklist
        st.markdown("### 🔔 Key Actionable Insights Checklist")
        checklist_items = []
        
        if res["bmi"] >= 25:
            checklist_items.append("🔴 **Weight Control Needed:** Your BMI index indicates elevated weight ratios. Regularizing dietary caloric intake is highly advised.")
        if res["sleep"] < 7:
            checklist_items.append("🟡 **Sleep Cycle Restructuring:** Sleeping below 7 hours triggers excessive stress hormones. Dedicate a consistent sleep routine tonight.")
        if res["sugar_desc"].lower() == "high":
            checklist_items.append("🔴 **High Sugar Index Intake:** Extreme glucose spikes strain internal insulin processing. Restrict high-fructose syrups immediately.")
        if res["smoking"] == 1:
            checklist_items.append("🔴 **Smoking Constriction Warning:** Nicotine causes arterial damage. Consider connecting with a smoking cessation clinic.")
        if res["exercise_desc"].lower() in ["none", "low"]:
            checklist_items.append("🟡 **Sedentary Risk Factors:** Low activity rates reduce cardio flexibility. Start with a structured daily 20-minute brisk walk.")
            
        if not checklist_items:
            st.markdown(
                """
                <div style='padding: 20px; background: rgba(16, 185, 129, 0.05); border: 1px solid rgba(16, 185, 129, 0.2); border-radius: 10px; color: #10b981;'>
                    <b>✓ All Clear:</b> Your habits are in perfect alignment! Keep up your active exercise regimens and hydration habits.
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            for item in checklist_items:
                st.markdown(f"<div style='padding: 10px 15px; margin-bottom: 8px; background: rgba(255,255,255,0.02); border-radius: 8px; border: 1px solid rgba(255,255,255,0.05);'>{item}</div>", unsafe_allow_html=True)

# ----------------- TAB 2: Smart Analytics Dashboard -----------------
with tab_dashboard:
    if not st.session_state.prediction_made:
        st.warning("⚠️ Please complete the assessment form in the sidebar first to access interactive graphical dashboards.")
    else:
        res = st.session_state.prediction_result
        
        st.markdown("### 📊 Interactive Visual Analytics")
        col_g1, col_g2 = st.columns(2)
        
        with col_g1:
            risk_pct = res["all_probs"][1] # Probability of High Risk
            gauge_fig = create_risk_gauge(risk_pct, res["risk_label"])
            st.plotly_chart(gauge_fig, use_container_width=True)
            
        with col_g2:
            bmi_fig = create_bmi_gauge(res["bmi"])
            st.plotly_chart(bmi_fig, use_container_width=True)
            
        # Population scatter and comparison grids
        if cohort_df is not None:
            st.markdown("---")
            scatter_fig = create_cohort_map(cohort_df, res["age"], res["bmi"], res["risk_label"])
            st.plotly_chart(scatter_fig, use_container_width=True)
            
            st.markdown("---")
            compare_fig = create_lifestyle_comparison(cohort_df, res["sleep"], res["exercise_val"], res["sugar_val"])
            st.plotly_chart(compare_fig, use_container_width=True)
        else:
            st.info("ℹ️ Population statistics charts will render when 'dataset/health_dataset.csv' is verified.")

# ----------------- TAB 3: Diet & Lifestyle Plans -----------------
with tab_recommendation:
    if not st.session_state.prediction_made:
        st.warning("⚠️ Please complete your assessment profile details to generate bespoke nutrition schedules.")
    else:
        res = st.session_state.prediction_result
        
        # Load recommend schedules
        diet = generate_diet_plan(res["bmi"], res["sugar_desc"], res["smoking"], res["alcohol"])
        workout = generate_exercise_plan(res["exercise_val"], res["bmi"])
        sleep_data = generate_sleep_guidelines(res["sleep"])
        advice = generate_preventive_advice(res["smoking"], res["alcohol"], res["married"])
        
        st.markdown("### 🥗 Highly Personalized Wellness Directives")
        
        col_rec1, col_rec2 = st.columns(2)
        
        with col_rec1:
            st.markdown(
                f"""
                <div class='glass-card'>
                    <h4 style='color: #10b981; margin-top: 0; border-bottom: 1px solid rgba(255,255,255,0.08); padding-bottom: 10px;'>🥗 Custom Diet & Nutrition Plan</h4>
                    <p style='color: #8892b0;'><b>Target Directive:</b> {diet["focus"]}</p>
                    <div style='margin-bottom: 10px;'>
                        <span style='color: #ff7e5f; font-weight: 600;'>🌅 Breakfast:</span>
                        <div style='color: #ffffff; font-size: 0.95rem; margin-top: 2px;'>{diet["breakfast"]}</div>
                    </div>
                    <div style='margin-bottom: 10px;'>
                        <span style='color: #4facfe; font-weight: 600;'>☀️ Lunch:</span>
                        <div style='color: #ffffff; font-size: 0.95rem; margin-top: 2px;'>{diet["lunch"]}</div>
                    </div>
                    <div style='margin-bottom: 10px;'>
                        <span style='color: #10b981; font-weight: 600;'>🌙 Dinner:</span>
                        <div style='color: #ffffff; font-size: 0.95rem; margin-top: 2px;'>{diet["dinner"]}</div>
                    </div>
                    <div style='margin-bottom: 15px;'>
                        <span style='color: #feb47b; font-weight: 600;'>🍎 Healthy Snack:</span>
                        <div style='color: #ffffff; font-size: 0.95rem; margin-top: 2px;'>{diet["snack"]}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Rendering diet tips
            if diet["tips"]:
                with st.expander("💡 Dietitian Optimization Tips"):
                    for tip in diet["tips"]:
                        st.markdown(f"- {tip}")
                        
        with col_rec2:
            st.markdown(
                f"""
                <div class='glass-card' style='height: 100%;'>
                    <h4 style='color: #4facfe; margin-top: 0; border-bottom: 1px solid rgba(255,255,255,0.08); padding-bottom: 10px;'>🏃 Cardiovascular & Fitness Plan</h4>
                    <p style='color: #ffffff; font-weight: 600; margin-bottom: 2px;'>{workout["title"]}</p>
                    <p style='color: #8892b0; font-size: 0.9rem; margin-bottom: 15px;'>{workout["description"]}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Schedule grid rendering inside cards
            st.markdown("<h5 style='color: #ffffff; margin-top: 15px;'>Weekly Workout Schedule</h5>", unsafe_allow_html=True)
            for item in workout["weekly_schedule"]:
                st.markdown(
                    f"""
                    <div style='padding: 8px 12px; margin-bottom: 5px; background: rgba(255,255,255,0.01); border: 1px solid rgba(255,255,255,0.05); border-radius: 6px;'>
                        <span style='color: #00f2fe; font-weight: 600; font-size: 0.85rem;'>{item["days"]}:</span>
                        <span style='color: #ffffff; font-size: 0.9rem; margin-left: 10px;'>{item["routine"]}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        # Sleep and Preventive columns
        st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
        col_rec3, col_rec4 = st.columns(2)
        
        with col_rec3:
            st.markdown(
                f"""
                <div class='glass-card'>
                    <h4 style='color: #feb47b; margin-top: 0; border-bottom: 1px solid rgba(255,255,255,0.08); padding-bottom: 10px;'>🌙 Sleep Quality & Circadian Rules</h4>
                    <span style='padding: 3px 8px; border-radius: 4px; font-weight: 600; font-size: 0.8rem; background-color: rgba(254, 180, 123, 0.15); color: #feb47b;'>
                        {sleep_data["status"]}
                    </span>
                    <p style='color: #8892b0; font-size: 0.95rem; margin-top: 12px;'>{sleep_data["analysis"]}</p>
                    <h5 style='color: #ffffff; margin-bottom: 5px;'>Circadian Hygiene Tips:</h5>
                </div>
                """,
                unsafe_allow_html=True
            )
            for tip in sleep_data["tips"]:
                st.markdown(f"- {tip}")
                
        with col_rec4:
            st.markdown(
                """
                <div class='glass-card' style='height: 100%;'>
                    <h4 style='color: #ff7e5f; margin-top: 0; border-bottom: 1px solid rgba(255,255,255,0.08); padding-bottom: 10px;'>🛡️ Targeted Preventive Guidelines</h4>
                </div>
                """,
                unsafe_allow_html=True
            )
            for item in advice:
                st.markdown(
                    f"""
                    <div style='padding: 12px; margin-bottom: 10px; background: rgba(255,255,255,0.02); border-left: 3px solid #ff7e5f; border-radius: 0 8px 8px 0;'>
                        <div style='display: flex; justify-content: space-between;'>
                            <strong style='color: #ffffff;'>{item["topic"]}</strong>
                            <span style='font-size: 0.75rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background-color: rgba(255,126,95,0.15); color: #ff7e5f;'>
                                {item["criticality"]}
                            </span>
                        </div>
                        <p style='color: #8892b0; font-size: 0.9rem; margin-top: 6px; margin-bottom: 0;'>{item["advice"]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


