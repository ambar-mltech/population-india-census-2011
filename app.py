import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("religion-wise-population.csv")

# Convert relevant columns to numeric (excluding 'State')
cols_to_convert = df.columns.drop('State')
# Clean and convert numeric columns (excluding 'State')
cols_to_convert = df.columns.drop('State')
df[cols_to_convert] = (
    df[cols_to_convert]
    .replace(',', '', regex=True)
    .apply(lambda col: pd.to_numeric(col.str.strip(), errors='coerce'))
)

# Streamlit App
st.title("India Religion-wise Population Percentage by State (2011)")

# Total national population
total_national_population = df['Total'].sum()

# State selection
state_selected = st.selectbox("Select a State", df['State'].unique())

# Filter the selected state
state_data = df[df['State'] == state_selected].iloc[0]

# Calculate ranks
df['Total_Rank'] = df['Total'].rank(ascending=False, method='min')
df['Hindu_Rank'] = df['Hindu'].rank(ascending=False, method='min')
df['Muslim_Rank'] = df['Muslim'].rank(ascending=False, method='min')

selected_total_rank = int(df[df['State'] == state_selected]['Total_Rank'].values[0])
selected_hindu_rank = int(df[df['State'] == state_selected]['Hindu_Rank'].values[0])
selected_muslim_rank = int(df[df['State'] == state_selected]['Muslim_Rank'].values[0])

# Display population info cards
st.subheader("Population Overview")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Total India Population", value=f"{int(total_national_population):,}")

with col2:
    st.metric(label="Total State Population", value=f"{int(state_data['Total']):,}")

with col3:
    percent_national = state_data['Total'] / total_national_population * 100
    st.metric(label="% of India's Population", value=f"{percent_national:.2f}%")

# Display rank info cards
st.subheader("Population Rank by Religion")
col4, col5, col6 = st.columns(3)

with col4:
    st.metric(label="State Rank by Total Population", value=f"#{selected_total_rank}")

with col5:
    st.metric(label="State Rank by Hindu Population", value=f"#{selected_hindu_rank}")

with col6:
    st.metric(label="State Rank by Muslim Population", value=f"#{selected_muslim_rank}")

# Calculate percentage for each religion
religions = ["Hindu", "Muslim", "Christian", "Sikh", "Buddhist", "Jain", "Others", "Not Stated"]
percentages = [(religion, state_data[religion] / state_data['Total'] * 100) for religion in religions]

# Create DataFrame for plotting
percent_df = pd.DataFrame(percentages, columns=["Religion", "Percentage"])

# Bar chart
fig = px.bar(percent_df, x="Religion", y="Percentage", text="Percentage", 
             title=f"Religion-wise Population Percentage in {state_selected} (2011 Census)")
fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
fig.update_layout(yaxis_range=[0, 100])

st.plotly_chart(fig)

# Show data table
st.subheader("Raw Numbers")
st.write(state_data[religions + ['Total']])

