import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

def load_cohort_data():
    """Load the dataset to generate comparative visualizations."""
    dataset_path = os.path.join("dataset", "health_dataset.csv")
    if os.path.exists(dataset_path):
        try:
            return pd.read_csv(dataset_path)
        except:
            return None
    return None

def create_risk_gauge(risk_probability, risk_label):
    """Create a stunning, premium radial gauge representing health risk probability."""
    color = "#10b981" if risk_label.lower() == "low" else "#ef4444"
    bg_gradient = "rgba(16, 185, 129, 0.15)" if risk_label.lower() == "low" else "rgba(239, 68, 68, 0.15)"
    
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = risk_probability * 100,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': f"Health Risk Probability: {risk_label.upper()}", 'font': {'size': 20, 'color': '#ffffff', 'family': 'Outfit'}},
        number = {'suffix': "%", 'font': {'size': 44, 'color': '#ffffff', 'family': 'Outfit'}},
        gauge = {
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#8892b0"},
            'bar': {'color': color, 'thickness': 0.3},
            'bgcolor': "rgba(255, 255, 255, 0.05)",
            'borderwidth': 1,
            'bordercolor': "rgba(255, 255, 255, 0.1)",
            'steps': [
                {'range': [0, 50], 'color': 'rgba(16, 185, 129, 0.05)'},
                {'range': [50, 80], 'color': 'rgba(245, 158, 11, 0.05)'},
                {'range': [80, 100], 'color': 'rgba(239, 68, 68, 0.05)'}
            ],
            'threshold': {
                'line': {'color': "#ffffff", 'width': 2},
                'thickness': 0.75,
                'value': risk_probability * 100
            }
        }
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': "#ffffff", 'family': "Outfit"},
        margin=dict(l=20, r=20, t=50, b=20),
        height=250
    )
    return fig

def create_bmi_gauge(bmi):
    """Create a clinical spectrum gauge visualizing body mass index."""
    # Determine color index
    if bmi < 18.5:
        category = "Underweight"
        color = "#60a5fa" # Blue
    elif bmi < 25:
        category = "Normal Weight"
        color = "#10b981" # Green
    elif bmi < 30:
        category = "Overweight"
        color = "#f59e0b" # Orange
    else:
        category = "Obese"
        color = "#ef4444" # Red
        
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = bmi,
        delta = {'reference': 21.7, 'position': "bottom", 'increasing': {'color': '#ef4444'}, 'decreasing': {'color': '#60a5fa'}},
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': f"Your Body Mass Index (BMI): {category}", 'font': {'size': 18, 'color': '#ffffff', 'family': 'Outfit'}},
        number = {'font': {'size': 40, 'color': '#ffffff', 'family': 'Outfit'}},
        gauge = {
            'axis': {'range': [10, 45], 'tickwidth': 1, 'tickcolor': "#8892b0"},
            'bar': {'color': color, 'thickness': 0.3},
            'bgcolor': "rgba(255, 255, 255, 0.05)",
            'borderwidth': 1,
            'bordercolor': "rgba(255, 255, 255, 0.1)",
            'steps': [
                {'range': [10, 18.5], 'color': 'rgba(96, 165, 250, 0.15)'},
                {'range': [18.5, 25], 'color': 'rgba(16, 185, 129, 0.15)'},
                {'range': [25, 30], 'color': 'rgba(245, 158, 11, 0.15)'},
                {'range': [30, 45], 'color': 'rgba(239, 68, 68, 0.15)'}
            ]
        }
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': "#ffffff", 'family': "Outfit"},
        margin=dict(l=20, r=20, t=50, b=20),
        height=250
    )
    return fig

def create_cohort_map(df, user_age, user_bmi, user_risk_label):
    """Plot population scatter mapping of Age vs BMI with the user highlighted as a glowing marker."""
    if df is None:
        return None
        
    # Sampling for responsive UI mapping
    df_sample = df.sample(n=min(len(df), 1500), random_state=42).copy()
    
    # Capitalize for readable legend
    df_sample['Health Risk'] = df_sample['health_risk'].astype(str).str.capitalize()
    
    fig = px.scatter(
        df_sample,
        x="age",
        y="bmi",
        color="Health Risk",
        color_discrete_map={"Low": "#10b981", "High": "#ef4444"},
        labels={"age": "Age (Years)", "bmi": "Body Mass Index (BMI)"},
        title="Where You Stand Compared to the Population",
        opacity=0.45
    )
    
    # Add User Coordinate
    fig.add_trace(go.Scatter(
        x=[user_age],
        y=[user_bmi],
        mode="markers+text",
        marker=dict(
            color="#ffffff",
            size=18,
            symbol="star",
            line=dict(color="#4facfe", width=2)
        ),
        name="YOU",
        text=["YOU"],
        textposition="top center",
        textfont=dict(family="Outfit", size=14, color="#ffffff")
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(14, 17, 23, 0.6)',
        legend=dict(
            bgcolor='rgba(0,0,0,0)',
            font=dict(color='#ffffff', family='Outfit')
        ),
        title_font=dict(color='#ffffff', size=18, family='Outfit'),
        font=dict(color='#8892b0', family='Outfit'),
        xaxis=dict(
            gridcolor='rgba(255,255,255,0.05)',
            zerolinecolor='rgba(255,255,255,0.05)',
            tickfont=dict(color='#8892b0')
        ),
        yaxis=dict(
            gridcolor='rgba(255,255,255,0.05)',
            zerolinecolor='rgba(255,255,255,0.05)',
            tickfont=dict(color='#8892b0')
        ),
        margin=dict(l=40, r=40, t=50, b=40),
        height=380
    )
    return fig

def create_lifestyle_comparison(df, user_sleep, user_exercise, user_sugar):
    """Plot dynamic clustered bar comparison of User Habits vs Cohort Metrics."""
    if df is None:
        return None
        
    # Standardize categoricals to calculate averages
    df_temp = df.copy()
    exercise_map = {'none': 0, 'low': 1, 'medium': 2, 'high': 3}
    sugar_map = {'low': 0, 'medium': 1, 'high': 2}
    
    df_temp['exercise_val'] = df_temp['exercise'].astype(str).str.lower().map(exercise_map)
    df_temp['sugar_val'] = df_temp['sugar_intake'].astype(str).str.lower().map(sugar_map)
    
    # Calculate group means
    means = df_temp.groupby('health_risk')[['sleep', 'exercise_val', 'sugar_val']].mean()
    
    categories = ['Sleep (Hours)', 'Exercise (0-3)', 'Sugar Intake (0-2)']
    
    # Group values
    low_risk_means = [means.loc['low', 'sleep'], means.loc['low', 'exercise_val'], means.loc['low', 'sugar_val']]
    high_risk_means = [means.loc['high', 'sleep'], means.loc['high', 'exercise_val'], means.loc['high', 'sugar_val']]
    user_vals = [user_sleep, user_exercise, user_sugar]
    
    fig = go.Figure(data=[
        go.Bar(name='Low-Risk Average', x=categories, y=low_risk_means, marker_color='rgba(16, 185, 129, 0.7)'),
        go.Bar(name='High-Risk Average', x=categories, y=high_risk_means, marker_color='rgba(239, 68, 68, 0.7)'),
        go.Bar(name='YOUR LEVEL', x=categories, y=user_vals, marker_color='#00f2fe', width=0.25)
    ])
    
    fig.update_layout(
        barmode='group',
        title="Your Habits vs Cohort Benchmarks",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(14, 17, 23, 0.6)',
        legend=dict(
            bgcolor='rgba(0,0,0,0)',
            font=dict(color='#ffffff', family='Outfit')
        ),
        title_font=dict(color='#ffffff', size=18, family='Outfit'),
        font=dict(color='#8892b0', family='Outfit'),
        xaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
        yaxis=dict(
            gridcolor='rgba(255,255,255,0.05)',
            zerolinecolor='rgba(255,255,255,0.05)'
        ),
        margin=dict(l=40, r=40, t=50, b=40),
        height=380
    )
    return fig
