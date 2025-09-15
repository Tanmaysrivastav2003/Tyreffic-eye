import streamlit as st
import pandas as pd
import numpy as np
import pickle
import folium
from streamlit_folium import folium_static

# --- Page Configuration ---
st.set_page_config(
    page_title="UK Road Accident Analysis",
    page_icon="🚗",
    layout="wide"
)

# --- Load Data and Model ---
# Use caching to speed up app loading
@st.cache_data
def load_data():
    # Load the dataset
    df = pd.read_csv('accident data (1).csv')
    # Basic cleaning
    df.dropna(subset=['Latitude', 'Longitude', 'Weather_Conditions', 'Road_Type'], inplace=True)
    df['Accident Date'] = pd.to_datetime(df['Accident Date'], format='%d-%m-%Y')
    return df

@st.cache_resource
def load_model():
    # Load the trained model
    with open('accident_severity_model.pkl', 'rb') as file:
        model = pickle.load(file)
    return model

df = load_data()
model = load_model()

# --- Dashboard Title ---
st.title("UK Road Accident Analysis & Prediction Dashboard")
st.markdown("This dashboard provides insights into road accidents in the UK and predicts accident severity based on various conditions.")


# --- Section 1: Actionable Insights through Filtering ---
st.header("Actionable Insights: Filter and Analyze")
st.sidebar.title("Filters")

# Create sidebar widgets for filtering
# Create sidebar widgets for filtering
weather = st.sidebar.selectbox(
    "Select Weather Condition:",
    options=['All'] + sorted([str(item) for item in df['Weather_Conditions'].unique()])
)
road_condition = st.sidebar.selectbox(
    "Select Road Surface Condition:",
    options=['All'] + sorted([str(item) for item in df['Road_Surface_Conditions'].unique()])
)
light_condition = st.sidebar.selectbox(
    "Select Light Condition:",
    options=['All'] + sorted([str(item) for item in df['Light_Conditions'].unique()])
)

# Filter the dataframe based on selection
filtered_df = df.copy()
if weather != 'All':
    filtered_df = filtered_df[filtered_df['Weather_Conditions'] == weather]
if road_condition != 'All':
    filtered_df = filtered_df[filtered_df['Road_Surface_Conditions'] == road_condition]
if light_condition != 'All':
    filtered_df = filtered_df[filtered_df['Light_Conditions'] == light_condition]

# Display key metrics based on filtered data
col1, col2, col3 = st.columns(3)
col1.metric("Total Accidents", f"{len(filtered_df):,}")
col2.metric("Total Casualties", f"{filtered_df['Number_of_Casualties'].sum():,}")
col3.metric("Number of Vehicles Involved", f"{filtered_df['Number_of_Vehicles'].sum():,}")


# --- Section 2: Geographic Hotspot Analysis (WHERE) ---
st.header("Where to Deploy Resources: Accident Hotspot Map")

# Create a heatmap
if not filtered_df.empty:
    map_center = [filtered_df['Latitude'].mean(), filtered_df['Longitude'].mean()]
    accident_map = folium.Map(location=map_center, zoom_start=10, tiles='CartoDB positron')
    
    heat_data = [[row['Latitude'], row['Longitude']] for index, row in filtered_df.iterrows()]
    folium.plugins.HeatMap(heat_data).add_to(accident_map)
    
    folium_static(accident_map, width=1200, height=500)
else:
    st.warning("No data available for the selected filters.")


# --- Section 3: Predictive Analytics (WHAT-IF SCENARIOS) ---
st.sidebar.title("Predict Accident Severity")
st.sidebar.markdown("Select conditions to predict the severity of a potential accident.")

# Create input widgets for the model's features in the sidebar
# Important: These must match the features the model was trained on!
light_cond_pred = st.sidebar.selectbox("Light Conditions", df['Light_Conditions'].unique())
num_casualties_pred = st.sidebar.slider("Number of Casualties", 1, 10, 1)
num_vehicles_pred = st.sidebar.slider("Number of Vehicles", 1, 10, 2)
road_surf_pred = st.sidebar.selectbox("Road Surface", df['Road_Surface_Conditions'].unique())
road_type_pred = st.sidebar.selectbox("Road Type", df['Road_Type'].unique())
urban_rural_pred = st.sidebar.selectbox("Area Type", df['Urban_or_Rural_Area'].unique())
weather_pred = st.sidebar.selectbox("Weather", df['Weather_Conditions'].unique())
month_pred = st.sidebar.slider("Month", 1, 12, 1)
day_of_week_pred = st.sidebar.slider("Day of Week (Mon=0, Sun=6)", 0, 6, 0)


if st.sidebar.button("Predict Severity"):
    # Create a dataframe from the user's inputs
    input_data = {
        'Light_Conditions': [light_cond_pred],
        'Number_of_Casualties': [num_casualties_pred],
        'Number_of_Vehicles': [num_vehicles_pred],
        'Road_Surface_Conditions': [road_surf_pred],
        'Road_Type': [road_type_pred],
        'Urban_or_Rural_Area': [urban_rural_pred],
        'Weather_Conditions': [weather_pred],
        'Month': [month_pred],
        'Day_of_Week': [day_of_week_pred]
    }
    input_df = pd.DataFrame(input_data)
    
    # One-hot encode the input dataframe
    # This is critical: must match the encoding from the training phase
    X_train_columns = pd.read_csv('accident data (1).csv', nrows=0) # Get columns from original file
    # We create a template from the original data's features to ensure consistency
    features_template = [
        'Light_Conditions', 'Number_of_Casualties', 'Number_of_Vehicles', 
        'Road_Surface_Conditions', 'Road_Type', 'Urban_or_Rural_Area', 
        'Weather_Conditions', 'Month', 'Day_of_Week'
    ]
    template_df = pd.DataFrame(columns=pd.get_dummies(df[features_template], drop_first=True).columns)
    
    # Encode the input using the template
    input_encoded = pd.get_dummies(input_df, drop_first=True)
    final_input = template_df.add(input_encoded, fill_value=0).fillna(0) # Align columns
    
    # Make the prediction
    prediction = model.predict(final_input)
    prediction_proba = model.predict_proba(final_input)
    
    st.sidebar.subheader("Prediction Result")
    st.sidebar.success(f"The predicted accident severity is: **{prediction[0]}**")
    
    # Display probabilities
    st.sidebar.write("Prediction Probabilities:")
    st.sidebar.write(f"- Slight: {prediction_proba[0][0]:.2%}")
    st.sidebar.write(f"- Serious: {prediction_proba[0][1]:.2%}")
    # Note: Check the order of your classes if you have a "Fatal" class.
    # The order is based on model.classes_