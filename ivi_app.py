import streamlit as st
import pandas as pd

st.set_page_config(page_title="Species IVI Calculator", layout="wide")
st.title("Species Importance Value Index (IVI) Calculator")
st.caption("Created by Venzer Jay P. Penute")

# 1. Input Survey Parameters
col1, col2 = st.columns(2)
total_plots = col1.number_input("Total Number of Plots Sampled", min_value=1, value=10)
total_area = col2.number_input("Total Area Sampled (sq. meters or hectares)", min_value=0.01, value=1000.0)

st.subheader("1. Enter Field Data (Editable Table)")
st.write("Add or edit rows just like in Excel:")

# Initial sample data
default_data = pd.DataFrame({
    "Species Name": ["Shorea contorta (White Lauan)", "Dipterocarpus grandiflorus (Apitong)", "Pterocarpus indicus (Narra)"],
    "Individuals Count": [25, 40, 15],
    "Plots Occurred": [8, 9, 5],
    "Total Basal Area": [12.5, 18.2, 6.4]
})

# Editable Excel-like data grid
df = st.data_editor(default_data, num_rows="dynamic", use_container_width=True)

# 2. Compute Ecological Formulas
if not df.empty and df["Individuals Count"].sum() > 0:
    df["Density"] = df["Individuals Count"] / total_area
    df["Frequency"] = df["Plots Occurred"] / total_plots
    df["Dominance"] = df["Total Basal Area"] / total_area

    df["Rel. Density (%)"] = (df["Density"] / df["Density"].sum()) * 100
    df["Rel. Frequency (%)"] = (df["Frequency"] / df["Frequency"].sum()) * 100
    df["Rel. Dominance (%)"] = (df["Dominance"] / df["Dominance"].sum()) * 100

    df["IVI"] = df["Rel. Density (%)"] + df["Rel. Frequency (%)"] + df["Rel. Dominance (%)"]

    df_sorted = df.sort_values(by="IVI", ascending=False).round(2)

    st.subheader("2. Computed Species Importance Values")
    st.dataframe(df_sorted, use_container_width=True)

    csv = df_sorted.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Results as CSV (Opens in Excel/LibreOffice)",
        data=csv,
        file_name="species_ivi_results.csv",
        mime="text/csv"
    )

st.divider()
st.caption("© 2026 Venzer Jay P. Penute • Ecological Field Computation Tool")
