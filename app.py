
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="VisionBench AI",
    page_icon="📦",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR, "data", "visionbench_final_dataset.csv"
)

EVAL_PATH = os.path.join(
    BASE_DIR, "evaluation", "advanced_evaluation_results.csv"
)

st.title("📦 VisionBench AI")
st.caption("Synthetic Warehouse Visual Reasoning Benchmark")

if not os.path.exists(DATA_PATH):
    st.error("Dataset file not found.")
    st.stop()

df = pd.read_csv(DATA_PATH)

st.sidebar.header("Dataset Filters")

categories = sorted(df["category"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Select categories",
    categories,
    default=categories
)

filtered_df = df[df["category"].isin(selected_categories)]

col1, col2, col3 = st.columns(3)

col1.metric("Total Questions", len(df))
col2.metric("Total Scenes", df["scene_id"].nunique())
col3.metric("Categories", df["category"].nunique())

st.subheader("Question Distribution")
st.bar_chart(filtered_df["category"].value_counts())

st.subheader("Dataset Explorer")

display_columns = [
    c for c in [
        "scene_id", "category", "question",
        "ground_truth", "difficulty"
    ] if c in filtered_df.columns
]

st.dataframe(
    filtered_df[display_columns],
    use_container_width=True
)

st.subheader("Model Evaluation")

if os.path.exists(EVAL_PATH):
    results = pd.read_csv(EVAL_PATH)

    successful = results[results["error"].isna()].copy()

    if len(successful) > 0:
        accuracy = successful["correct"].mean() * 100
        st.metric("Model Accuracy", f"{accuracy:.2f}%")

        st.write("Accuracy by category")
        st.bar_chart(
            successful.groupby("category")["correct"].mean() * 100
        )

        st.write("Evaluation results")
        st.dataframe(results, use_container_width=True)
    else:
        st.warning("No successful model predictions available.")
else:
    st.info("Run model evaluation to view performance.")

st.caption("VisionBench AI | Research prototype")
