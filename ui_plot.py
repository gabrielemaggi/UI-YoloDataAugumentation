# clean_comparison_dashboard.py

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Clean Training Comparison Dashboard", layout="wide")
st.title("📦 Clean Training Metrics Comparison Dashboard")

st.markdown("Upload two `results.csv` files from different YOLO training runs to compare box loss, mAP, and learning rate.")

# Sidebar: File Uploads and Labels
st.sidebar.header("Upload Files & Labels")
uploaded_file1 = st.sidebar.file_uploader("Upload first results.csv (Run 1)", type="csv", key="file1")
run_label1 = st.sidebar.text_input("Label for Run 1", value="Run 1")

uploaded_file2 = st.sidebar.file_uploader("Upload second results.csv (Run 2)", type="csv", key="file2")
run_label2 = st.sidebar.text_input("Label for Run 2", value="Run 2")

if uploaded_file1 and uploaded_file2:
    # Load data
    df1 = pd.read_csv(uploaded_file1)
    df2 = pd.read_csv(uploaded_file2)

    # Add identifier for each run
    df1['run'] = run_label1
    df2['run'] = run_label2

    # Merge data
    combined_df = pd.concat([df1, df2], ignore_index=True)

    # Sidebar: Epoch range filter
    epochs = combined_df["epoch"]
    selected_epochs = st.sidebar.slider(
        "Select Epoch Range",
        min_value=int(epochs.min()),
        max_value=int(epochs.max()),
        value=(0, int(epochs.max()))
    )
    filtered_data = combined_df[(combined_df["epoch"] >= selected_epochs[0]) & (combined_df["epoch"] <= selected_epochs[1])]

    # Plotting Section
    st.subheader("🔍 Key Training Metrics Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📉 Box Loss (Train & Validation)")
        fig_box = px.line(
            filtered_data,
            x="epoch",
            y=["train/box_loss", "val/box_loss"],
            color="run",
            title="Box Loss Over Time"
        )
        st.plotly_chart(fig_box, use_container_width=True)

    with col2:
        st.markdown("### 🎯 mAP50-95 (Best Metric)")
        fig_map = px.line(
            filtered_data,
            x="epoch",
            y=["metrics/mAP50-95(B)"],
            color="run",
            title="mAP50-95 Over Time"
        )
        st.plotly_chart(fig_map, use_container_width=True)

    st.markdown("### 🧠 Learning Rate (PG0)")
    fig_lr = px.line(
        filtered_data,
        x="epoch",
        y=["lr/pg0"],
        color="run",
        title="Learning Rate (PG0)"
    )
    st.plotly_chart(fig_lr, use_container_width=True)

else:
    st.info("Please upload both CSV files in the sidebar to begin comparison.")