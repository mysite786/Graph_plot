import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# ------------------- Title -------------------
st.title("Interactive Graph Plotting with Streamlit")

# ------------------- Sidebar Controls -------------------
st.sidebar.header("Graph Controls")

# Choose plotting library
library = st.sidebar.radio(
    "Choose plotting library:",
    ["Matplotlib", "Plotly"]
)

# Graph type selection
graph_type = st.sidebar.selectbox(
    "Select graph type:",
    ["Line", "Scatter", "Bar"]
)

# Optional: Choose colors for Matplotlib only
color = st.sidebar.color_picker("Pick a color for Matplotlib plot", "#1f77b4")

# Optional: Axis labels
x_label = st.sidebar.text_input("X-axis label", "X-axis")
y_label = st.sidebar.text_input("Y-axis label", "Y-axis")

# ------------------- Data Input Section -------------------
st.sidebar.subheader("Data Input Options")
data_option = st.sidebar.radio(
    "Choose data source:",
    ["Default (Sine Wave)", "Manual Input", "Upload TXT/CSV File"]
)

df = None

# --- Default Sine Wave ---
if data_option == "Default (Sine Wave)":
    n_points = st.sidebar.slider("Number of points", 10, 500, 100)
    x = np.linspace(0, 10, n_points)
    y = np.sin(x) + np.random.normal(0, 0.1, n_points)
    df = pd.DataFrame({"x": x, "y": y})

# --- Manual Input ---
elif data_option == "Manual Input":
    x_input = st.text_input("Enter X values (comma separated)", "1,2,3,4,5")
    y_input = st.text_input("Enter Y values (comma separated)", "2,4,6,8,10")
    
    x_values = x_input.split(",")
    y_values = y_input.split(",")
    
    if len(x_values) != len(y_values):
        st.error("❌ X and Y must have the same number of values.")
    else:
        try:
            x = list(map(float, x_values))
            y = list(map(float, y_values))
            df = pd.DataFrame({"x": x, "y": y})
        except ValueError:
            st.error("❌ Invalid numbers entered.")

# --- File Upload ---
elif data_option == "Upload TXT/CSV File":
    uploaded_file = st.file_uploader("Upload a TXT or CSV file with two columns (x y)", type=["txt", "csv"])
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
                df = df.iloc[:, :2]
                df.columns = ["x", "y"]
            else:
                # Auto-detect separator for TXT
                df = pd.read_csv(uploaded_file, sep=None, engine='python', header=None, names=["x", "y"])
        except Exception as e:
            st.error(f"❌ Error reading file: {e}")

# ------------------- Show Data -------------------
if df is not None and not df.empty:
    if st.sidebar.checkbox("Show data table"):
        st.dataframe(df)

    # ------------------- Matplotlib Plot -------------------
    if library == "Matplotlib":
        fig, ax = plt.subplots()
        if graph_type == "Line":
            ax.plot(df["x"], df["y"], label="Line Plot", color=color)
        elif graph_type == "Scatter":
            ax.scatter(df["x"], df["y"], label="Scatter Plot", color=color)
        elif graph_type == "Bar":
            ax.bar(df["x"], df["y"], label="Bar Chart", color=color)
        ax.set_title(f"{graph_type} using Matplotlib")
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)
        ax.legend()
        st.pyplot(fig)

    # ------------------- Plotly Plot (Simple) -------------------
    elif library == "Plotly":
        df["x"] = pd.to_numeric(df["x"], errors="coerce")
        df["y"] = pd.to_numeric(df["y"], errors="coerce")
        df = df.dropna()

        if not df.empty:
            if graph_type == "Line":
                fig = px.line(df, x="x", y="y", title="Line Plot with Plotly")
            elif graph_type == "Scatter":
                fig = px.scatter(df, x="x", y="y", title="Scatter Plot with Plotly")
            elif graph_type == "Bar":
                fig = px.bar(df, x="x", y="y", title="Bar Chart with Plotly")

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.error("❌ Data is empty after cleaning. Please check your inputs.")
else:
    st.warning("⚠️ No valid data available. Please choose an input method.")
