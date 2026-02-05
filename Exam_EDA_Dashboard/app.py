import streamlit as st
import pandas as pd
import plotly.express as px

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Exam Analytics Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= COLOR THEME =================
COLOR_SEQ = ["#1F4FD8", "#4DA3FF", "#7DD3FC", "#A5F3FC", "#0F172A"]

CHART_THEME = dict(
    template="plotly_white",
    font=dict(size=14, color="#1F2937"),
    title_font=dict(size=18, color="#1F2937"),
)

# ================= CUSTOM CSS =================
st.markdown("""
<style>
body {
    background-color: #F5F7FB;
}
.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
    text-align: center;
}
.metric-title {
    font-size: 15px;
    color: #6B7280;
}
.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #1F4FD8;
}
.section {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    margin-top: 20px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

# ================= LOAD DATA =================
df = pd.read_csv("exam_results.csv")

# ================= SIDEBAR FILTERS =================
st.sidebar.title("📌 Filters")
st.sidebar.markdown("Customize the analysis")

grade = st.sidebar.multiselect(
    "Select Grade",
    df["Grade"].unique(),
    default=df["Grade"].unique()
)

subject = st.sidebar.multiselect(
    "Select Subject",
    df["Subject"].unique(),
    default=df["Subject"].unique()
)

exam_type = st.sidebar.multiselect(
    "Select Exam Type",
    df["Exam_Type"].unique(),
    default=df["Exam_Type"].unique()
)

filtered_df = df[
    (df["Grade"].isin(grade)) &
    (df["Subject"].isin(subject)) &
    (df["Exam_Type"].isin(exam_type))
]

# ================= HEADER =================
st.markdown("# 🎓 Exam Analytics Dashboard")
st.markdown(
    "A professional dashboard for analyzing student examination performance using Exploratory Data Analysis."
)

# ================= KPI METRICS =================
total_students = filtered_df["Student_ID"].nunique()
avg_score = round(filtered_df["Exam_Score"].mean(), 2)
pass_percentage = round((filtered_df["Exam_Score"] >= 40).mean() * 100, 2)
avg_attendance = round(filtered_df["Attendance_Percentage"].mean(), 2)

col1, col2, col3, col4 = st.columns(4)

def metric_card(col, title, value):
    col.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

metric_card(col1, "Total Students", total_students)
metric_card(col2, "Average Score", avg_score)
metric_card(col3, "Pass Percentage", f"{pass_percentage}%")
metric_card(col4, "Average Attendance", f"{avg_attendance}%")

# ================= STUDENT DISTRIBUTION =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("📊 Student Distribution by Grade")

grade_count = filtered_df.groupby("Grade")["Student_ID"].nunique().reset_index()

fig1 = px.pie(
    grade_count,
    names="Grade",
    values="Student_ID",
    hole=0.5,
    color_discrete_sequence=COLOR_SEQ
)
fig1.update_layout(**CHART_THEME)
st.plotly_chart(fig1, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ================= SUBJECT PERFORMANCE =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("📚 Subject-wise Average Marks")

subject_avg = filtered_df.groupby("Subject")["Exam_Score"].mean().reset_index()

fig2 = px.bar(
    subject_avg,
    x="Subject",
    y="Exam_Score",
    color="Subject",
    color_discrete_sequence=COLOR_SEQ
)
fig2.update_layout(**CHART_THEME)
st.plotly_chart(fig2, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ================= GRADE vs SUBJECT =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("🏫 Grade-wise Subject Performance")

grade_subject = filtered_df.groupby(["Grade", "Subject"])["Exam_Score"].mean().reset_index()

fig3 = px.bar(
    grade_subject,
    x="Grade",
    y="Exam_Score",
    color="Subject",
    barmode="group",
    color_discrete_sequence=COLOR_SEQ
)
fig3.update_layout(**CHART_THEME)
st.plotly_chart(fig3, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ================= ATTENDANCE vs SCORE =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("📈 Attendance vs Exam Score")

fig4 = px.scatter(
    filtered_df,
    x="Attendance_Percentage",
    y="Exam_Score",
    color="Grade",
    size="Exam_Score",
    opacity=0.7,
    color_discrete_sequence=COLOR_SEQ
)
fig4.update_layout(**CHART_THEME)
st.plotly_chart(fig4, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ================= TOP STUDENTS =================
st.markdown("<div class='section'>", unsafe_allow_html=True)
st.subheader("🏆 Top Performing Students")

top_students = filtered_df.sort_values("Exam_Score", ascending=False).head(10)
st.dataframe(top_students, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ================= DOWNLOAD =================
st.download_button(
    "⬇️ Download Filtered Data",
    filtered_df.to_csv(index=False),
    file_name="filtered_exam_results.csv"
)
    