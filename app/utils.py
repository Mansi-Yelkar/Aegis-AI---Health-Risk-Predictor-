import os
import pickle
import streamlit as st

@st.cache_resource
def load_health_model():
    """Load the trained Random Forest classifier."""
    model_path = os.path.join("model", "health_model.pkl")
    if os.path.exists(model_path):
        with open(model_path, "rb") as f:
            return pickle.load(f)
    return None

@st.cache_resource
def load_preprocessor():
    """Load the preprocessor dictionary (scaler, label encoder, mappings)."""
    preprocessor_path = os.path.join("model", "preprocessor.pkl")
    if os.path.exists(preprocessor_path):
        with open(preprocessor_path, "rb") as f:
            return pickle.load(f)
    return None

def inject_custom_css():
    """Inject premium CSS overrides into Streamlit to create an ultra-modern, glassmorphic UX."""
    st.markdown(
        """
        <style>
        /* Import Premium Font */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

        /* Global Font & Body Overrides */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }

        /* App Background Glassmorphism (Works in dark mode) */
        .stApp {
            background: linear-gradient(135deg, #0e1117 0%, #161a24 100%);
        }

        /* Glassmorphic Container Cards */
        .glass-card {
            background: rgba(255, 255, 255, 0.03);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 20px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        }

        .glass-card:hover {
            transform: translateY(-5px);
            border-color: rgba(255, 255, 255, 0.15);
            box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.5);
            background: rgba(255, 255, 255, 0.05);
        }

        /* Clean Section Headers with Sleek Gradients */
        .gradient-text-blue {
            background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
        }

        .gradient-text-emerald {
            background: linear-gradient(90deg, #10b981 0%, #059669 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
        }

        .gradient-text-coral {
            background: linear-gradient(90deg, #ff7e5f 0%, #feb47b 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700;
        }

        /* High-End Metric Cards */
        .metric-container {
            display: flex;
            justify-content: space-between;
            gap: 15px;
            margin-bottom: 20px;
        }

        .metric-card {
            flex: 1;
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 16px;
            text-align: center;
            transition: all 0.3s ease;
        }

        .metric-card:hover {
            background: rgba(255, 255, 255, 0.04);
            border-color: rgba(0, 242, 254, 0.3);
        }

        .metric-title {
            font-size: 0.9rem;
            color: #8892b0;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }

        .metric-value {
            font-size: 1.8rem;
            font-weight: 700;
            color: #ffffff;
        }

        .metric-value-green {
            color: #10b981;
        }

        .metric-value-red {
            color: #ef4444;
        }

        .metric-value-orange {
            color: #f59e0b;
        }

        /* Premium Buttons Styling */
        div.stButton > button {
            background: linear-gradient(90deg, #10b981 0%, #059669 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
            padding: 10px 24px !important;
            box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3) !important;
            transition: all 0.3s ease !important;
            width: 100% !important;
        }

        div.stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(16, 185, 129, 0.5) !important;
            background: linear-gradient(90deg, #059669 0%, #10b981 100%) !important;
        }

        div.stButton > button:active {
            transform: translateY(1px) !important;
        }

        /* Streamlit Input Enhancements */
        .stTextInput input, .stNumberInput input, .stSelectbox [data-baseweb="select"], div[data-baseweb="input"] {
            background-color: #1e2430 !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 8px !important;
            color: #ffffff !important;
        }

        .stTextInput input:focus, .stNumberInput input:focus, div[data-baseweb="input"]:focus-within {
            border-color: #10b981 !important;
            box-shadow: 0 0 0 1px #10b981 !important;
        }

        /* Sidebar Styling Override to ensure a gorgeous dark theme background */
        [data-testid="stSidebar"] {
            background-color: #0e1117 !important;
            background-image: linear-gradient(180deg, #0e1117 0%, #121620 100%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
        }

        [data-testid="stSidebar"] label {
            color: #e2e8f0 !important;
            font-weight: 500 !important;
        }

        /* Custom Tabs Styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background-color: rgba(255, 255, 255, 0.02) !important;
            padding: 6px !important;
            border-radius: 12px !important;
            border: 1px solid rgba(255, 255, 255, 0.05) !important;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 8px !important;
            padding: 8px 16px !important;
            color: #8892b0 !important;
            background-color: transparent !important;
            transition: all 0.2s ease !important;
        }

        .stTabs [data-baseweb="tab"]:hover {
            color: #ffffff !important;
            background-color: rgba(255, 255, 255, 0.03) !important;
        }

        .stTabs [aria-selected="true"] {
            color: #ffffff !important;
            background-color: rgba(16, 185, 129, 0.15) !important;
            border: 1px solid rgba(16, 185, 129, 0.3) !important;
        }
        
        /* Chat UI styling improvements */
        .chat-bubble {
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 10px;
            line-height: 1.5;
        }
        
        .chat-assistant {
            background-color: rgba(16, 185, 129, 0.08);
            border-left: 4px solid #10b981;
        }
        
        .chat-user {
            background-color: rgba(79, 172, 254, 0.08);
            border-right: 4px solid #4facfe;
            text-align: right;
        }
        
        /* Hide default Streamlit footer & watermark for pure premium aesthetics */
        footer {visibility: hidden;}
        
        /* Premium Sidebar Toggle (Collapse/Expand) Enhancements */
        [data-testid="stSidebarCollapsedControl"] {
            visibility: visible !important;
            opacity: 1 !important;
            background-color: rgba(30, 36, 48, 0.95) !important;
            backdrop-filter: blur(12px) !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 0 10px 10px 0 !important;
            box-shadow: 2px 0 15px rgba(0, 0, 0, 0.4) !important;
            left: 0 !important;
            top: 15px !important;
            width: 44px !important;
            height: 44px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            z-index: 999991 !important;
            transition: all 0.3s ease !important;
        }

        [data-testid="stSidebarCollapsedControl"]:hover {
            background-color: rgba(16, 185, 129, 0.15) !important;
            border-color: rgba(16, 185, 129, 0.4) !important;
            box-shadow: 0 0 15px rgba(16, 185, 129, 0.3) !important;
        }

        [data-testid="stSidebarCollapsedControl"] button {
            color: #10b981 !important; /* Premium glowing emerald arrow */
            width: 100% !important;
            height: 100% !important;
        }

        /* Clean Header: Keep sidebar open control visible but hide deploy button and main menu */
        [data-testid="stHeader"] {
            background-color: transparent !important;
            z-index: 999990 !important;
        }
        
        /* Hide default Streamlit decorations, deploy button and app menu options */
        [data-testid="stHeader"] [data-testid="stHeaderActionElements"],
        [data-testid="stHeader"] button[data-testid="stHeaderDeployButton"],
        [data-testid="stDecoration"],
        div[data-testid="stStatusWidget"] {
            display: none !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
