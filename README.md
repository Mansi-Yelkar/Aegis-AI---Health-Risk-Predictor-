# 🛡️ Aegis AI: AI-Powered Health Risk Predictor

Aegis AI is an advanced, production-grade healthcare analytics web application built with Python, Scikit-learn, and Streamlit. It leverages a **Random Forest Classifier** achieving a **99.1% Holdout Accuracy** to predict a user's systemic health risk level (Low vs High Risk) based on demographics and daily lifestyle behaviors.

---

## 🚀 Key Functional Modules

1. **🩺 Assessment Portal:** Real-time user parameter forms linked directly to the trained Random Forest Classifier, displaying risk classification and percentage indexes immediately within premium glassmorphism layouts.
2. **📊 Interactive Analytics Dashboard:** High-end, responsive Plotly visualizations including:
   - **Health Risk Meter:** A circular gauge representing risk levels.
   - **BMI Spectrum Gauge:** A color-coded clinical indicator mapping body mass indexes.
   - **Cohort Scatter Plot:** A comparative grid plotting Age vs BMI of 5,000 cases with the active user marked as a glowing coordinate.
   - **Habits Comparison Bar:** Standardized clustered bars demonstrating the user's habits against low and high-risk population means.
3. **🥗 Bespoke Lifestyle Recommendations:** A dynamic advice generator calculating tailored carbohydrate/protein breakfast, lunch, and dinner structures, cardiovascular conditioning, circadian sleep routines, and preventive detoxification checklists.


---

## 📂 Project Directory Structure

```text
Health Risk Predictor Dataset/
│
├── dataset/
│   └── health_dataset.csv         <- Copied & cleaned CSV dataset
│
├── model/
│   ├── health_model.pkl           <- Serialized Random Forest Classifier (99.1% Acc)
│   └── preprocessor.pkl           <- Scalers, LabelEncoders, and feature structures
│
├── app/
│   ├── app.py                     <- Streamlit main interface coordinator
│   ├── dashboard.py               <- Plotly cohort comparison dashboards
│   ├── recommendation.py          <- Customized diet, exercise, and sleep logic

│   └── utils.py                   <- Global loaders and injected premium CSS theme
│
├── scripts/
│   └── train.py                   <- Preprocessing and ML baseline comparison training
│
├── requirements.txt               <- Complete dependency list
└── README.md                      <- Documentation (this file)
```

---

## 🛠️ Step-by-Step Installation & Local Execution

### 1. Prerequisite Environment Setup
Ensure you have Python 3.10+ installed. Open your command terminal (PowerShell, CMD, or Bash) and navigate to the project directory:

```bash
cd "c:\Users\Mansi Yelkar\Downloads\Health Risk Predictor Dataset"
```

### 2. Install Project Dependencies
Run `pip` to install all modular visualization, machine learning, and UI dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 3. Run Preprocessing and Model Training
Run the training scripts pipeline. This will compare baseline classifiers (Logistic Regression, Decision Trees, XGBoost) and save the winning Random Forest model to the `model` folder:

```bash
python scripts/train.py
```

### 4. Boot Up the Streamlit Interface
Execute the Streamlit web application server locally:

```bash
streamlit run app/app.py
```

Streamlit will boot up a development server and automatically launch the Aegis AI Web Interface in your default browser at `http://localhost:8501`.

---

## 🛡️ Non-Medical Disclaimer
*Aegis AI is an educational healthcare analytics demonstration tool. It does not provide certified medical diagnoses, prescriptions, or emergency response metrics. Always seek the advice of a certified physician for physical health concerns.*
