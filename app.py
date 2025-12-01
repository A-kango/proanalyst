import streamlit as st
import requests
from streamlit_lottie import st_lottie

# Page configuration
st.set_page_config(page_title="My Webpage", page_icon="☘️", layout="wide")

# Set solid blue background
st.markdown(
    """
    <style>
    body {
        background-color: #1E90FF;
        color: white;
    }
    h1, h2, h3, h4, h5, h6 {
        color: white;
    }
    a {
        color: #FFFF00;
        text-decoration: none;
    }
    a:hover {
        text-decoration: underline;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Load Lottie animation
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_coding = load_lottieurl("https://assets10.lottiefiles.com/packages/lf20_tll0j4bb.json")

# -------- Header section --------
with st.container():
    st.header("📊 Hi, I'm Anthony Kangogo")
    st.title("Data Analyst from Kenya")
    st.write(
        """
        👋 **I'm Engineer Anthony Kangogo** — a results-driven Data Analyst with a passion for transforming data into strategy.  
        I analyze datasets, build predictive insights, automate workflows, and communicate findings that support high-impact decisions.  

        My expertise includes **Python, SQL, Pandas, Excel, Power BI, PromptBI**, and modern data engineering tools.  
        I enjoy building end-to-end data projects that combine analysis, storytelling, and automation.  
        """
    )

# -------- What I Offer --------
with st.container():
    st.write("---")
    left_column, right_column = st.columns(2)

    with left_column:
        st.subheader("💼 What I Offer")
        st.write(
            """
            - 📊 **Data Cleaning & Preparation** — transforming raw data into analysis-ready datasets  
            - 📈 **Data Analysis & Insights** — uncovering trends and patterns that drive decisions  
            - 📉 **Data Visualization & Dashboards** — creating clear, interactive reports in Excel, Power BI & PromptBI  
            - 🔍 **SQL & Python Analytics** — writing efficient queries and automation scripts  
            - 🤖 **AI & Predictive Analytics** — building data-driven models to solve real-world problems  
            """
        )

    with right_column:
        st_lottie(lottie_coding, height=300, key="coding")

# -------- Projects --------
with st.container():
    st.write("---")
    st.header("💼 MY PROJECTS")
    st.write(
        """
        Here are some of the projects I've worked on, showcasing my skills in **Data Analysis, Visualization, and Customer Insights**.  
        Each project demonstrates real-world impact and my ability to turn data into actionable insights.
        """
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💰 Maximizing Revenue per Session")
        st.write(
            "Analyzed revenue data to identify key drivers of session-based revenue and implemented strategies to maximize earnings per customer session."
        )
        st.video("https://youtu.be/Nko2fZlfS2Y")  # YouTube video
        st.markdown("[Presentation Link](https://docs.google.com/presentation/d/1GotbHvNllJBioFc5aSzBb94uziIw49rJx-026Q1VRxA/edit?usp=drive_link)")

    with col2:
        st.subheader("📉 Customer Churn & Behavior Analysis")
        st.write(
            "Performed churn prediction and behavior analysis to identify high-risk customers, understand usage patterns, and recommend retention strategies."
        )
        st.video("https://youtu.be/gaYwwi23_ss")  # YouTube video
        st.markdown("[Presentation Link](https://docs.google.com/presentation/d/1raDnexLKnjXxdAwzs0ZZ6MQ2Ev6ryoRKBRChPuXNjME/edit?usp=drive_link)")
