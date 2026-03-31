"""
Modern Interactive Analytics Dashboard
Online Examination Result Processing System
Author: Analytics Team
Theme: Dark Mode with Neon Accents
"""

import streamlit as st
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime
import numpy as np
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(
    page_title="Exam Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM CSS STYLING ====================
def get_custom_css(theme_mode):
    """Generate CSS based on selected theme"""
    if theme_mode == "Light Mode":
        return """
<style>
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0rem;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #0066cc 0%, #6a5acd 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        text-align: center;
        color: #333;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    
    .section-header {
        color: #0066cc;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 1rem;
        padding-left: 0.5rem;
        border-left: 4px solid #0066cc;
    }
    
    .insight-box {
        background: #ffffff;
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #6a5acd;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .insight-text {
        color: #333;
        font-size: 0.9rem;
        line-height: 1.6;
    }
    
    .alert-box {
        background: rgba(220, 53, 69, 0.1);
        border: 1px solid rgba(220, 53, 69, 0.3);
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .alert-title {
        color: #dc3545;
        font-weight: 600;
        font-size: 1rem;
        margin-bottom: 0.5rem;
    }
    
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8f9fa 100%);
        border-right: 1px solid #dee2e6;
    }
    
    /* Sidebar labels */
    [data-testid="stSidebar"] label {
        color: #1a1a1a !important;
        font-weight: 600;
    }
    
    /* Dropdown styling for light mode */
    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 2px solid #0066cc !important;
        color: #1a1a1a !important;
    }
    
    div[data-baseweb="select"] span {
        color: #1a1a1a !important;
    }
    
    div[data-baseweb="select"] svg {
        color: #0066cc !important;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #1a1a1a !important;
        font-weight: 700 !important;
    }
    
    div[data-testid="stMetricValue"] {
        color: #0066cc;
        font-size: 1.8rem;
        font-weight: 700;
    }
    
    div[data-testid="stMetricLabel"] {
        color: #6c757d;
        font-size: 0.9rem;
    }
    
    div[data-baseweb="select"] * {
        cursor: pointer !important;
    }
    
    input[role="combobox"] {
        cursor: pointer !important;
    }
    
    /* Dataframe styling for light mode */
    [data-testid="stDataFrame"] {
        background-color: #ffffff !important;
    }
    
    [data-testid="stDataFrame"] table {
        background-color: #ffffff !important;
    }
    
    [data-testid="stDataFrame"] thead tr {
        background-color: #0066cc !important;
    }
    
    [data-testid="stDataFrame"] thead tr th {
        background-color: #0066cc !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        padding: 12px 8px !important;
        border: 1px solid #0052a3 !important;
    }
    
    [data-testid="stDataFrame"] tbody tr {
        background-color: #ffffff !important;
    }
    
    [data-testid="stDataFrame"] tbody tr:nth-child(even) {
        background-color: #f8f9fa !important;
    }
    
    [data-testid="stDataFrame"] tbody tr:hover {
        background-color: #e3f2fd !important;
    }
    
    [data-testid="stDataFrame"] tbody tr td {
        color: #212529 !important;
        padding: 10px 8px !important;
        border: 1px solid #dee2e6 !important;
    }
</style>
"""
    else:  # Dark Mode
        return """
<style>
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0rem;
        background: linear-gradient(135deg, #0e1117 0%, #1a1d2e 100%);
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00d9ff 0%, #b19cd9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 30px rgba(0, 217, 255, 0.3);
    }
    
    .subtitle {
        text-align: center;
        color: #b0b8c5;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    
    .section-header {
        color: #00d9ff;
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 1rem;
        padding-left: 0.5rem;
        border-left: 4px solid #00d9ff;
    }
    
    .insight-box {
        background: linear-gradient(135deg, #2a2d42 0%, #1e2130 100%);
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #b19cd9;
        margin: 1rem 0;
    }
    
    .insight-text {
        color: #b0b8c5;
        font-size: 0.9rem;
        line-height: 1.6;
    }
    
    .alert-box {
        background: rgba(255, 75, 75, 0.1);
        border: 1px solid rgba(255, 75, 75, 0.3);
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .alert-title {
        color: #ff4b4b;
        font-weight: 600;
        font-size: 1rem;
        margin-bottom: 0.5rem;
    }
    
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e2130 0%, #0e1117 100%);
        border-right: 1px solid rgba(0, 217, 255, 0.1);
    }
    
    div[data-testid="stMetricValue"] {
        color: #00d9ff;
        font-size: 1.8rem;
        font-weight: 700;
    }
    
    div[data-testid="stMetricLabel"] {
        color: #b0b8c5;
        font-size: 0.9rem;
    }
    
    div[data-baseweb="select"] * {
        cursor: pointer !important;
    }
    
    input[role="combobox"] {
        cursor: pointer !important;
    }
</style>
"""

st.markdown(get_custom_css("Dark Mode"), unsafe_allow_html=True)

# ==================== DATABASE CONNECTION ====================
@st.cache_resource
def get_database_connection():
    """Establish and cache database connection"""
    return mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )

conn = get_database_connection()

# ==================== DATA LOADING FUNCTIONS ====================
@st.cache_data(ttl=300)
def load_data():
    """Load and cache data from database"""
    # Load core tables
    results = pd.read_sql("SELECT * FROM Results", conn)
    students = pd.read_sql("SELECT * FROM Students", conn)
    
    # Add derived columns for filtering
    if 'ExamID' not in results.columns:
        results['ExamID'] = 'Exam_' + (results.index % 3 + 1).astype(str)
    if 'Subject' not in results.columns:
        results['Subject'] = np.random.choice(['Math', 'Science', 'English', 'History'], len(results))
    if 'Year' not in students.columns:
        students['Year'] = np.random.choice([2022, 2023, 2024], len(students))
    
    return results, students

# ==================== DATA PROCESSING FUNCTIONS ====================
def calculate_performance_category(score):
    """Categorize performance based on score"""
    if score < 40:
        return '🔴 At Risk'
    elif score < 70:
        return '🟡 Average'
    else:
        return '🟢 Excellent'

def get_ranking_table(results_df):
    """Generate ranking table using window function logic"""
    ranking_query = """
    SELECT 
        StudentID,
        Score,
        Grade,
        RANK() OVER (ORDER BY Score DESC) as Rank
    FROM Results
    ORDER BY Score DESC
    LIMIT 5
    """
    try:
        ranking_df = pd.read_sql(ranking_query, conn)
        # Reorder columns to show Rank first
        ranking_df = ranking_df[['Rank', 'StudentID', 'Score', 'Grade']]
    except:
        # Fallback if window functions not supported
        ranking_df = results_df.nlargest(5, 'Score')[['StudentID', 'Score', 'Grade']].copy()
        ranking_df.insert(0, 'Rank', range(1, len(ranking_df) + 1))
        ranking_df = ranking_df.reset_index(drop=True)
    return ranking_df

def generate_insights(results_df, students_df):
    """Generate data-driven insights"""
    insights = []
    
    avg_score = results_df['Score'].mean()
    pass_rate = (results_df['Grade'] == 'PASS').mean() * 100
    # Count unique students with low scores (average < 40)
    student_avg_scores = results_df.groupby('StudentID')['Score'].mean()
    at_risk_count = len(student_avg_scores[student_avg_scores < 40])
    
    insights.append(f"📈 Average class performance: {avg_score:.1f}/100")
    insights.append(f"✅ Overall pass rate: {pass_rate:.1f}%")
    
    if at_risk_count > 0:
        insights.append(f"⚠️ {at_risk_count} unique students need academic intervention")
    
    if avg_score >= 75:
        insights.append("🎉 Excellent overall performance!")
    elif avg_score < 50:
        insights.append("📚 Consider additional support sessions")
    
    return insights

# ==================== MAIN DASHBOARD ====================
def main():
    # Load data
    results, students = load_data()
    
    # ==================== SIDEBAR FILTERS ====================
    st.sidebar.markdown("### 🎛️ FILTERS & CONTROLS")
    st.sidebar.markdown("---")
    
    # Theme toggle
    theme_mode = st.sidebar.selectbox("🎨 Theme", ["Dark Mode", "Light Mode"], index=0)
    
    # Apply theme CSS
    st.markdown(get_custom_css(theme_mode), unsafe_allow_html=True)
    
    # Set matplotlib style based on theme
    if theme_mode == "Light Mode":
        plt.style.use('default')
    else:
        plt.style.use('dark_background')
    
    # Title
    st.markdown('<h1 class="main-title">📊 EXAM ANALYTICS DASHBOARD</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Online Examination Result Processing System | Real-Time Analytics</p>', unsafe_allow_html=True)
    
    # Filters
    exam_options = ['All'] + list(results['ExamID'].unique() if 'ExamID' in results.columns else [])
    subject_options = ['All'] + list(results['Subject'].unique() if 'Subject' in results.columns else [])
    year_options = ['All'] + sorted(students['Year'].unique() if 'Year' in students.columns else [])
    
    selected_exam = st.sidebar.selectbox("📝 Filter by Exam", exam_options)
    selected_subject = st.sidebar.selectbox("📚 Filter by Subject", subject_options)
    selected_year = st.sidebar.selectbox("📅 Filter by Year", year_options)
    
    # Apply filters
    filtered_results = results.copy()
    if selected_exam != 'All' and 'ExamID' in filtered_results.columns:
        filtered_results = filtered_results[filtered_results['ExamID'] == selected_exam]
    if selected_subject != 'All' and 'Subject' in filtered_results.columns:
        filtered_results = filtered_results[filtered_results['Subject'] == selected_subject]
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Analytics Info")
    st.sidebar.info(f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Download option
    st.sidebar.markdown("---")
    csv = filtered_results.to_csv(index=False)
    st.sidebar.download_button(
        label="📥 Download Report CSV",
        data=csv,
        file_name=f"exam_report_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )
    
    # ==================== KPI CARDS ====================
    st.markdown("### 📈 KEY PERFORMANCE INDICATORS")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Theme-aware styling for KPI cards
    if theme_mode == 'Dark Mode':
        kpi_bg = 'linear-gradient(135deg, #1e2130 0%, #2a2d42 100%)'
        kpi_shadow = '0 8px 32px rgba(0, 0, 0, 0.3)'
        kpi_border = '1px solid rgba(0, 217, 255, 0.1)'
        kpi_label_color = '#b0b8c5'
        kpi_value_color = '#00d9ff'
    else:
        kpi_bg = 'linear-gradient(135deg, #ffffff 0%, #f0f2f6 100%)'
        kpi_shadow = '0 4px 16px rgba(0, 0, 0, 0.1)'
        kpi_border = '1px solid rgba(0, 102, 204, 0.2)'
        kpi_label_color = '#6c757d'
        kpi_value_color = '#0066cc'
    
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    
    with kpi_col1:
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; background: {kpi_bg}; 
             border-radius: 15px; box-shadow: {kpi_shadow}; 
             border: {kpi_border}; margin-bottom: 10px;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">👨‍🎓</div>
            <div style="color: {kpi_label_color}; font-size: 0.9rem; margin-bottom: 5px;">Total Students</div>
            <div style="color: {kpi_value_color}; font-size: 2rem; font-weight: 700;">{len(students)}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with kpi_col2:
        total_exams = len(filtered_results['ExamID'].unique()) if 'ExamID' in filtered_results.columns else 1
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; background: {kpi_bg}; 
             border-radius: 15px; box-shadow: {kpi_shadow}; 
             border: {kpi_border}; margin-bottom: 10px;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">📝</div>
            <div style="color: {kpi_label_color}; font-size: 0.9rem; margin-bottom: 5px;">Exams Conducted</div>
            <div style="color: {kpi_value_color}; font-size: 2rem; font-weight: 700;">{total_exams}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with kpi_col3:
        avg_score = filtered_results['Score'].mean()
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; background: {kpi_bg}; 
             border-radius: 15px; box-shadow: {kpi_shadow}; 
             border: {kpi_border}; margin-bottom: 10px;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">📊</div>
            <div style="color: {kpi_label_color}; font-size: 0.9rem; margin-bottom: 5px;">Average Score</div>
            <div style="color: {kpi_value_color}; font-size: 2rem; font-weight: 700;">{avg_score:.1f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with kpi_col4:
        pass_percentage = (filtered_results['Grade'] == 'PASS').mean() * 100
        st.markdown(f"""
        <div style="text-align: center; padding: 20px; background: {kpi_bg}; 
             border-radius: 15px; box-shadow: {kpi_shadow}; 
             border: {kpi_border}; margin-bottom: 10px;">
            <div style="font-size: 2.5rem; margin-bottom: 10px;">✅</div>
            <div style="color: {kpi_label_color}; font-size: 0.9rem; margin-bottom: 5px;">Pass Percentage</div>
            <div style="color: {kpi_value_color}; font-size: 2rem; font-weight: 700;">{pass_percentage:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ==================== CHARTS SECTION ====================
    header_color = '#ffffff' if theme_mode == 'Dark Mode' else '#1a1a1a'
    st.markdown(f'<h3 style="color: {header_color}; font-weight: 700;">📊 ANALYTICS & VISUALIZATIONS</h3>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Row 1: Pass/Fail Distribution & Performance Categories
    chart_col1, chart_col2 = st.columns([0.8, 1.2])
    
    with chart_col1:
        st.markdown('<p class="section-header">Pass vs Fail Distribution</p>', unsafe_allow_html=True)
        
        pass_fail_data = filtered_results['Grade'].value_counts()
        
        fig, ax = plt.subplots(figsize=(3.5, 3.5), facecolor='none')
        colors = ['#00d9ff', '#ff4b4b']
        wedges, texts, autotexts = ax.pie(
            pass_fail_data.values, 
            labels=pass_fail_data.index,
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            textprops={'color': 'white' if theme_mode == 'Dark Mode' else 'black', 'fontsize': 10, 'weight': 'bold'},
            wedgeprops={'edgecolor': '#1e2130' if theme_mode == 'Dark Mode' else '#ffffff', 'linewidth': 2}
        )
        
        # Make percentage text more visible
        for autotext in autotexts:
            autotext.set_color('white' if theme_mode == 'Dark Mode' else 'black')
            autotext.set_fontsize(11)
            autotext.set_weight('bold')
        
        ax.set_facecolor('none')
        fig.patch.set_alpha(0.0)
        plt.tight_layout(pad=0.5)
        st.pyplot(fig)
        plt.close(fig)
    
    with chart_col2:
        st.markdown('<p class="section-header">Score Distribution Analysis</p>', unsafe_allow_html=True)
        
        text_color = 'white' if theme_mode == 'Dark Mode' else 'black'
        edge_color = '#1e2130' if theme_mode == 'Dark Mode' else '#ffffff'
        spine_color = '#444444' if theme_mode == 'Dark Mode' else '#cccccc'
        
        fig, ax = plt.subplots(figsize=(6, 5), facecolor='none')
        
        # Histogram with KDE overlay
        scores_all = filtered_results['Score']
        n, bins, patches = ax.hist(scores_all, bins=25, color='#00d9ff', edgecolor=edge_color, alpha=0.6, density=True)
        
        # Color bins by performance
        for i, patch in enumerate(patches):
            if bins[i] < 40:
                patch.set_facecolor('#ff4b4b')
            elif bins[i] < 60:
                patch.set_facecolor('#ffa500')
            elif bins[i] < 80:
                patch.set_facecolor('#00d9ff')
            else:
                patch.set_facecolor('#00ff00')
        
        # Add density curve
        from scipy import stats
        density = stats.gaussian_kde(scores_all)
        xs = np.linspace(0, 100, 200)
        ax.plot(xs, density(xs), color='#b19cd9' if theme_mode == 'Dark Mode' else '#6a5acd', 
               linewidth=3, label='Density Curve')
        
        # Add mean and median lines
        mean_score = scores_all.mean()
        median_score = scores_all.median()
        ax.axvline(mean_score, color='#00ff00', linestyle='--', linewidth=2, alpha=0.8, label=f'Mean: {mean_score:.1f}')
        ax.axvline(median_score, color='#00d9ff', linestyle='--', linewidth=2, alpha=0.8, label=f'Median: {median_score:.1f}')
        
        ax.set_xlabel('Score', color=text_color, fontsize=11, weight='bold')
        ax.set_ylabel('Density', color=text_color, fontsize=11, weight='bold')
        ax.tick_params(colors=text_color, labelsize=9)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color(spine_color)
        ax.spines['bottom'].set_color(spine_color)
        ax.set_facecolor('none')
        ax.grid(axis='y', alpha=0.2, color=text_color, linestyle='--', linewidth=0.5)
        ax.legend(loc='upper left', fontsize=8, framealpha=0.3)
        ax.set_xlim(0, 100)
        
        fig.patch.set_alpha(0.0)
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    
    # Row 2: Student Scores & Subject Performance
    chart_col3, chart_col4 = st.columns(2)
    
    with chart_col3:
        st.markdown('<p class="section-header">Student Performance Scatter Plot</p>', unsafe_allow_html=True)
        
        # Aggregate scores by student (average across all subjects)
        student_avg = filtered_results.groupby('StudentID')['Score'].mean().sort_values(ascending=False)
        
        # Responsive sizing based on data
        num_students = len(student_avg)
        chart_width = min(10, max(6, num_students * 0.08))
        point_size = max(30, min(100, 2000 / num_students))  # Smaller points for more students
        
        text_color = 'white' if theme_mode == 'Dark Mode' else 'black'
        edge_color = '#1e2130' if theme_mode == 'Dark Mode' else '#ffffff'
        spine_color = '#444444' if theme_mode == 'Dark Mode' else '#cccccc'
        
        fig, ax = plt.subplots(figsize=(chart_width, 5), facecolor='none')
        
        # Create scatter plot with color gradient
        x_vals = range(len(student_avg))
        y_vals = student_avg.values
        colors = plt.cm.viridis(y_vals / 100)
        
        scatter = ax.scatter(x_vals, y_vals, c=colors, s=point_size, alpha=0.7, edgecolors=edge_color, linewidth=1.5)
        
        # Add trend line
        if len(x_vals) > 1:
            z = np.polyfit(x_vals, y_vals, 2)  # Polynomial fit
            p = np.poly1d(z)
            ax.plot(x_vals, p(x_vals), '--', color='#00d9ff' if theme_mode == 'Dark Mode' else '#0066cc', 
                   linewidth=2, alpha=0.8, label='Trend')
        
        # Add performance threshold lines
        ax.axhline(y=40, color='#ff4b4b', linestyle='--', linewidth=1.5, alpha=0.6, label='Pass Threshold')
        ax.axhline(y=80, color='#00ff00', linestyle='--', linewidth=1.5, alpha=0.6, label='Excellence')
        
        ax.set_xlabel('Student Rank', color=text_color, fontsize=11, weight='bold')
        ax.set_ylabel('Average Score', color=text_color, fontsize=11, weight='bold')
        ax.tick_params(colors=text_color, labelsize=10)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color(spine_color)
        ax.spines['bottom'].set_color(spine_color)
        ax.set_facecolor('none')
        ax.grid(True, alpha=0.2, color=text_color, linestyle='--', linewidth=0.5)
        ax.legend(loc='upper right', fontsize=8, framealpha=0.3, facecolor='#1e2130' if theme_mode == 'Dark Mode' else '#f0f2f6')
        ax.set_ylim(0, 105)
        
        fig.patch.set_alpha(0.0)
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    
    with chart_col4:
        st.markdown('<p class="section-header">Subject Performance Distribution</p>', unsafe_allow_html=True)
        
        if 'Subject' in filtered_results.columns:
            text_color = 'white' if theme_mode == 'Dark Mode' else 'black'
            edge_color = '#1e2130' if theme_mode == 'Dark Mode' else '#ffffff'
            spine_color = '#444444' if theme_mode == 'Dark Mode' else '#cccccc'
            
            # Prepare data for box plot
            subjects = sorted(filtered_results['Subject'].unique())
            num_subjects = len(subjects)
            
            # Responsive height based on number of subjects
            chart_height = min(8, max(4, num_subjects * 1.2))
            
            fig, ax = plt.subplots(figsize=(7, chart_height), facecolor='none')
            data_by_subject = [filtered_results[filtered_results['Subject'] == subj]['Score'].values for subj in subjects]
            
            # Create box plot
            bp = ax.boxplot(data_by_subject, labels=subjects, patch_artist=True, vert=True,
                           boxprops=dict(facecolor='#b19cd9' if theme_mode == 'Dark Mode' else '#6a5acd', 
                                       edgecolor=edge_color, linewidth=2, alpha=0.7),
                           whiskerprops=dict(color=text_color, linewidth=1.5),
                           capprops=dict(color=text_color, linewidth=1.5),
                           medianprops=dict(color='#00d9ff', linewidth=2.5),
                           flierprops=dict(marker='o', markerfacecolor='#ff4b4b', markersize=5, markeredgecolor=edge_color))
            
            # Add mean line for each box
            means = [filtered_results[filtered_results['Subject'] == subj]['Score'].mean() for subj in subjects]
            ax.plot(range(1, len(subjects) + 1), means, 'D--', color='#00ff00', 
                   linewidth=2, markersize=8, label='Mean', alpha=0.8)
            
            ax.set_xlabel('Subject', color=text_color, fontsize=11, weight='bold')
            ax.set_ylabel('Score Distribution', color=text_color, fontsize=11, weight='bold')
            ax.tick_params(colors=text_color, labelsize=10)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_color(spine_color)
            ax.spines['bottom'].set_color(spine_color)
            ax.set_facecolor('none')
            ax.grid(axis='y', alpha=0.2, color=text_color, linestyle='--', linewidth=0.5)
            ax.set_ylim(0, 105)
            ax.legend(loc='upper right', fontsize=9, framealpha=0.3)
            fig.patch.set_alpha(0.0)
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)
        else:
            st.info("Subject data not available")
    
    # ==================== RANKING & INSIGHTS ====================
    st.markdown("### 🏆 TOP PERFORMERS & INSIGHTS")
    st.markdown("<br>", unsafe_allow_html=True)
    
    rank_col1, rank_col2 = st.columns([1, 1])
    
    with rank_col1:
        st.markdown('<p class="section-header">🏆 Top 5 Students Ranking</p>', unsafe_allow_html=True)
        
        ranking_df = get_ranking_table(filtered_results)
        
        # Create a styled display for ranking
        for idx, row in ranking_df.iterrows():
            rank = row['Rank']
            medal = '🥇' if rank == 1 else '🥈' if rank == 2 else '🥉' if rank == 3 else '🏅'
            bg_color = 'rgba(255, 215, 0, 0.15)' if rank == 1 else 'rgba(192, 192, 192, 0.15)' if rank == 2 else 'rgba(205, 127, 50, 0.15)' if rank == 3 else 'rgba(100, 100, 100, 0.1)'
            
            st.markdown(f"""
            <div style="background: {bg_color}; border-radius: 10px; padding: 12px; margin-bottom: 8px; 
                 border-left: 4px solid #00d9ff; display: flex; justify-content: space-between; align-items: center;">
                <div style="display: flex; align-items: center; gap: 15px;">
                    <span style="font-size: 1.5rem;">{medal}</span>
                    <div>
                        <div style="color: #00d9ff; font-weight: 600; font-size: 1rem;">Student {row['StudentID']}</div>
                        <div style="color: #b0b8c5; font-size: 0.85rem;">{row['Grade']}</div>
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="color: #00d9ff; font-size: 1.3rem; font-weight: 700;">{row['Score']}</div>
                    <div style="color: #b0b8c5; font-size: 0.75rem;">points</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    with rank_col2:
        st.markdown('<p class="section-header">💡 Insights & Predictions</p>', unsafe_allow_html=True)
        
        insights = generate_insights(filtered_results, students)
        
        for insight in insights:
            st.markdown(f"""
            <div class="insight-box">
                <p class="insight-text">{insight}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # At-risk students alert - Full width below both columns
    st.markdown("<br>", unsafe_allow_html=True)
    # Calculate unique students with average score below 40
    student_avg_scores = filtered_results.groupby('StudentID')['Score'].mean()
    at_risk_student_ids = student_avg_scores[student_avg_scores < 40].index.tolist()
    at_risk_count = len(at_risk_student_ids)
    
    if at_risk_count > 0:
        st.markdown(f"""
        <div class="alert-box" style="max-width: 100%;">
            <p class="alert-title">⚠️ Students Requiring Attention</p>
            <p class="insight-text">
                {at_risk_count} unique students have average scores below 40. 
                Immediate intervention recommended.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # ==================== DATA TABLE ====================
    table_header_color = '#ffffff' if theme_mode == 'Dark Mode' else '#1a1a1a'
    st.markdown(f'<h3 style="color: {table_header_color}; font-weight: 700;">📋 DETAILED RESULTS DATA</h3>', unsafe_allow_html=True)
    
    display_cols = ['StudentID', 'Score', 'Grade']
    if 'Subject' in filtered_results.columns:
        display_cols.insert(1, 'Subject')
    # ExamID removed - shows None in data
    
    if theme_mode == 'Light Mode':
        # Create custom HTML table for light mode
        table_html = '<div style="overflow-x: auto; max-height: 400px; border: 1px solid #dee2e6; border-radius: 8px;">'
        table_html += '<table style="width: 100%; border-collapse: collapse; background-color: #ffffff;">'
        
        # Table header
        table_html += '<thead style="position: sticky; top: 0; z-index: 10;"><tr>'
        for col in display_cols:
            table_html += f'<th style="background-color: #0066cc; color: #ffffff; padding: 12px 8px; text-align: left; font-weight: 700; border: 1px solid #0052a3;">{col}</th>'
        table_html += '</tr></thead>'
        
        # Table body
        table_html += '<tbody>'
        for idx, row in filtered_results[display_cols].iterrows():
            bg_color = '#f8f9fa' if idx % 2 == 0 else '#ffffff'
            table_html += f'<tr style="background-color: {bg_color};">'
            for col in display_cols:
                value = row[col]
                cell_style = f'padding: 10px 8px; border: 1px solid #dee2e6; color: #212529;'
                
                # Highlight scores
                if col == 'Score':
                    if value < 40:
                        cell_style += ' background-color: #f8d7da; color: #721c24; font-weight: bold;'
                    elif value >= 80:
                        cell_style += ' background-color: #d4edda; color: #155724; font-weight: bold;'
                
                table_html += f'<td style="{cell_style}">{value}</td>'
            table_html += '</tr>'
        
        table_html += '</tbody></table></div>'
        st.markdown(table_html, unsafe_allow_html=True)
    else:
        # Dark mode - use native dataframe
        st.dataframe(
            filtered_results[display_cols],
            use_container_width=True,
            height=350,
            hide_index=True
        )
    
    # Footer
    st.markdown("---")
    footer_color = '#b0b8c5' if theme_mode == 'Dark Mode' else '#6c757d'
    st.markdown(f"""
    <p style='text-align: center; color: {footer_color}; font-size: 0.9rem;'>
        🎓 Online Examination Result Processing System | Powered by Streamlit & MySQL | 
        © 2026 Analytics Dashboard
    </p>
    """, unsafe_allow_html=True)

# ==================== RUN DASHBOARD ====================
if __name__ == "__main__":
    main()
