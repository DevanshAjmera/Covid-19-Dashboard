import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="COVID-19 Dashboard", page_icon="🦠", layout="wide")

# Load data
@st.cache_data
def load_data():
    df1 = pd.read_csv('country1.csv', index_col=0)
    df2 = pd.read_csv('city1.csv', index_col=0)
    return df1, df2

# Initialize session state
if 'df1' not in st.session_state or 'df2' not in st.session_state:
    try:
        st.session_state.df1, st.session_state.df2 = load_data()
    except FileNotFoundError:
        st.error("CSV files not found. Using sample data.")
        st.session_state.df1 = pd.DataFrame({
            'population_affected': [10000, 8500, 7200],
            'recovered_cases': [9500, 8200, 6900],
            'Death': [250, 180, 195],
            'Active_cases': [250, 120, 105]
        }, index=['USA', 'India', 'Brazil'])
        st.session_state.df2 = pd.DataFrame({
            'population_affected': [850, 920, 680],
            'recovered_cases': [820, 890, 650],
            'Death': [22, 19, 18],
            'Active_cases': [8, 11, 12]
        }, index=['New York', 'Mumbai', 'Sao Paulo'])

st.title("🦠 COVID-19 Data Management System")

# Sidebar menu
menu = st.sidebar.radio("Menu", [
    "1. Show World's Caseload",
    "2. Add Data",
    "3. Delete Data",
    "4. Statistical View",
    "5. Graphical Representation",
    "6. Self Corona Test",
    "7. Exit"
])

# Get data based on selection
def get_data():
    data_type = st.selectbox("Select", ["Countries", "Cities"])
    df = st.session_state.df1 if data_type == "Countries" else st.session_state.df2
    return df, data_type

# 1. Show World's Caseload
if menu.startswith("1"):
    st.header("Show World's Caseload")
    df, data_type = get_data()
    st.dataframe(df)

    col = st.selectbox("Select Column", ["All"] + df.columns.tolist())
    if col != "All":
        st.subheader(f"{col}")
        st.dataframe(df[[col]])

# 2. Add Data
elif menu.startswith("2"):
    st.header("Add Data")
    df, data_type = get_data()

    add_type = st.radio("Add", ["Row", "Column"])

    if add_type == "Row":
        name = st.text_input("Enter new row name:")
        value = st.number_input("Enter default value:", value=0)
        if st.button("Add Row"):
            df[name] = value
            st.success(f"Added row: {name}")
            st.dataframe(df)
    else:
        name = st.text_input("Enter new column name:")
        value = st.number_input("Enter default value:", value=0)
        if st.button("Add Column"):
            df[name] = value
            st.success(f"Added column: {name}")
            st.dataframe(df)

# 3. Delete Data
elif menu.startswith("3"):
    st.header("Delete Data")
    df, data_type = get_data()

    del_type = st.radio("Delete", ["Row", "Column"])

    if del_type == "Row":
        row = st.selectbox("Select row to delete:", df.index.tolist())
        if st.button("Delete Row"):
            df = df.drop(row)
            if data_type == "Countries":
                st.session_state.df1 = df
            else:
                st.session_state.df2 = df
            st.success(f"Deleted row: {row}")
            st.dataframe(df)
    else:
        col = st.selectbox("Select column to delete:", df.columns.tolist())
        if st.button("Delete Column"):
            df = df.drop(columns=[col])
            if data_type == "Countries":
                st.session_state.df1 = df
            else:
                st.session_state.df2 = df
            st.success(f"Deleted column: {col}")
            st.dataframe(df)

# 4. Statistical View
elif menu.startswith("4"):
    st.header("Statistical View")
    df, data_type = get_data()

    st.subheader("Overall Statistics")
    st.dataframe(df.describe())

    col = st.selectbox("Select Column for Details", df.columns.tolist())
    st.subheader(f"Statistics for {col}")
    st.dataframe(df[col].describe())

# 5. Graphical Representation
elif menu.startswith("5"):
    st.header("Graphical Representation")
    df, data_type = get_data()

    chart_type = "bar" if data_type == "Countries" else "barh"

    fig, ax = plt.subplots(figsize=(10, 6))
    df.plot(kind=chart_type, ax=ax)
    ax.set_title(f"COVID-19 Data - {data_type}")
    plt.tight_layout()
    st.pyplot(fig)

# 6. Self Corona Test
elif menu.startswith("6"):
    st.header("COVID-19 Self Assessment Test")

    if st.button("Start Test"):
        st.write("For yes, select 'Yes', for no, select 'No'")

        q1 = st.radio("Are you having cold or dry cough?", ["No", "Yes"], key="q1")
        q2 = st.radio("Do you have headache or body-ache or chest pain?", ["No", "Yes"], key="q2")
        q3 = st.radio("Do you feel weakness, tired, uneasiness or shortness of breath?", ["No", "Yes"], key="q3")
        q4 = st.radio("Do you have sore throat, conjunctivitis, rashes, itching?", ["No", "Yes"], key="q4")

        if st.button("Get Results"):
            if q1 == "Yes" or q2 == "Yes" or q3 == "Yes" or q4 == "Yes":
                st.error("⚠️ You may have symptoms of coronavirus, get yourself tested now.")
            else:
                st.success("✅ You don't have coronavirus symptoms.")

# 7. Exit
elif menu.startswith("7"):
    st.header("Exit")
    st.write("You have opted to come out of the menu.")
    st.success("THANK YOU. HOPE TO SERVE YOU NEXT TIME")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.info("💡 COVID-19 Data Analysis Tool")
