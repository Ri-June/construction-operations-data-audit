
from pathlib import Path

import pandas as pd
import streamlit as st

# Page setup
st.set_page_config(
    page_title="Construction Operations Audit",
    page_icon="🏗️",
    layout="wide"
)

# Find the data files
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "data"

TASKS_FILE = DATA_DIR / "Construction_Data_PM_Tasks_All_Projects.csv"
FORMS_FILE = DATA_DIR / "Construction_Data_PM_Forms_All_Projects.csv"

st.title("Construction Operations: Quality & Safety Data Audit")
st.write(
    "An interactive exploration of construction task records, "
    "overdue work, missing priorities, and data quality."
)

# Load datasets
try:
    tasks = pd.read_csv(TASKS_FILE)
    forms = pd.read_csv(FORMS_FILE)
except FileNotFoundError:
    st.error(
        "Could not find the CSV files. Please check that both files "
        "are in the repository's data folder."
    )
    st.stop()

# Identify overdue tasks
overdue_flag = (
    tasks["OverDue"]
    .astype(str)
    .str.strip()
    .str.lower()
    .isin(["true", "1", "yes"])
)

overdue_tasks = tasks[overdue_flag].copy()

# Dashboard summary
st.header("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tasks", f"{len(tasks):,}")
col2.metric("Total Forms", f"{len(forms):,}")
col3.metric("Overdue Tasks", f"{len(overdue_tasks):,}")
col4.metric(
    "Overdue Rate",
    f"{len(overdue_tasks) / len(tasks) * 100:.1f}%"
)

st.divider()

# Overdue tasks by group
st.header("Overdue Work by Group")

group_summary = (
    tasks.assign(Overdue_Flag=overdue_flag)
    .groupby("Task Group")
    .agg(
        Total_Tasks=("Overdue_Flag", "size"),
        Overdue_Tasks=("Overdue_Flag", "sum")
    )
)

group_summary["Overdue_Rate"] = (
    group_summary["Overdue_Tasks"]
    / group_summary["Total_Tasks"] * 100
)

st.bar_chart(group_summary["Overdue_Rate"])

st.caption("Percentage of tasks flagged overdue within each task group.")

# Missing priorities by group
st.header("Missing Task Priorities")

missing_priority = (
    tasks.assign(Priority_Missing=tasks["Priority"].isna())
    .groupby("Task Group")["Priority_Missing"]
    .mean()
    .mul(100)
)

st.bar_chart(missing_priority)

st.caption("Percentage of task records with no priority recorded.")

# Overdue tasks by status
st.header("Overdue Tasks by Status")

status_counts = (
    overdue_tasks["Status"]
    .fillna("Not recorded")
    .value_counts()
)

st.bar_chart(status_counts)

# Data preview
st.header("Explore the Task Records")

selected_group = st.selectbox(
    "Filter by task group",
    ["All Groups"] + sorted(tasks["Task Group"].dropna().unique().tolist())
)

if selected_group == "All Groups":
    filtered_tasks = tasks
else:
    filtered_tasks = tasks[tasks["Task Group"] == selected_group]

st.dataframe(filtered_tasks, use_container_width=True)

st.caption(
    "Source: Construction and Project Management Example Data, Kaggle."
)

