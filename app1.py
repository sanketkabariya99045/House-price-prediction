import streamlit as st
import pandas as pd
import pickle

# ----------------------------------------------------
# PAGE STYLE: BACKGROUND IMAGE + BLACK TEXT + LARGE INPUTS
# ----------------------------------------------------
page_style = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1501183638710-841dd1904471");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/* Transparent header */
[data-testid="stHeader"] {
    background-color: rgba(0,0,0,0);
}

/* Make main header and labels black and larger */
h1, h2, h3, h4, h5, h6, label, .stNumberInput label, .stTextInput label, .stSelectbox label {
    color: black !important;
    font-size: 24px !important;  /* Increased font size by ~3x */
}

/* Make input text inside fields larger */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    width: 700px !important;
    font-size: 20px !important;  /* Larger input text */
}

.block-container {
    background: rgba(255, 255, 255, 0.85);
    padding: 2rem;
    border-radius: 14px;
}
</style>
"""
st.markdown(page_style, unsafe_allow_html=True)

# ----------------------------------------------------
# LOAD DATA & MODEL
# ----------------------------------------------------
data = pd.read_csv("data.csv")  # your dataset file
model = pickle.load(open("linear_model.pkl", "rb"))

first = data.iloc[2]  # first row default values

# ----------------------------------------------------
# PAGE TITLE
# ----------------------------------------------------
st.title("🏡 House Price Prediction App")
st.write("Fill all the details below to predict the house price.")

# ----------------------------------------------------
# TWO COLUMN LAYOUT FOR INPUTS
# ----------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    id_val = st.text_input("ID", value=str(first["id"]))
    date = st.text_input("Date", value=str(first["date"]))
    bedrooms = st.number_input("Bedrooms", value=int(first["bedrooms"]))
    bathrooms = st.number_input("Bathrooms", value=float(first["bathrooms"]))
    sqft_living = st.number_input("Sqft Living", value=float(first["sqft_living"]))
    sqft_lot = st.number_input("Sqft Lot", value=float(first["sqft_lot"]))
    floors = st.number_input("Floors", value=float(first["floors"]))
    waterfront = st.number_input("Waterfront", value=int(first["waterfront"]))
    view = st.number_input("View", value=int(first["view"]))
    condition = st.number_input("Condition", value=int(first["condition"]))
    grade = st.number_input("Grade", value=int(first["grade"]))
    sqft_above = st.number_input("Sqft Above", value=float(first["sqft_above"]))
    sqft_basement = st.number_input("Sqft Basement", value=float(first["sqft_basement"]))

with col2:
    yr_built = st.number_input("Year Built", value=int(first["yr_built"]))
    yr_renovated = st.number_input("Year Renovated", value=int(first["yr_renovated"]))
    zipcode = st.text_input("Zipcode", value=str(first["zipcode"]))
    lat = st.number_input("Latitude", value=float(first["lat"]))
    long = st.number_input("Longitude", value=float(first["long"]))
    sqft_living15 = st.number_input("Sqft Living15", value=float(first["sqft_living15"]))
    sqft_lot15 = st.number_input("Sqft Lot15", value=float(first["sqft_lot15"]))
    sale_year = st.number_input("Sale Year", value=int(first["sale_year"]))
    sale_month = st.number_input("Sale Month", value=int(first["sale_month"]))
    house_age = st.number_input("House Age", value=int(first["house_age"]))
    was_renovated = st.number_input("Was Renovated", value=int(first["was_renovated"]))
    age_since_renovation = st.number_input("Age Since Renovation", value=int(first["age_since_renovation"]))
    sqft_living_per_floor = st.number_input("Sqft Living Per Floor", value=float(first["sqft_living_per_floor"]))
    bath_per_bed = st.number_input("Bathrooms per Bedroom", value=float(first["bath_per_bed"]))

# ----------------------------------------------------
# PREPARE DATA FOR PREDICTION
# ----------------------------------------------------
input_data = pd.DataFrame([{
    "id": id_val,
    "date": date,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "sqft_living": sqft_living,
    "sqft_lot": sqft_lot,
    "floors": floors,
    "waterfront": waterfront,
    "view": view,
    "condition": condition,
    "grade": grade,
    "sqft_above": sqft_above,
    "sqft_basement": sqft_basement,
    "yr_built": yr_built,
    "yr_renovated": yr_renovated,
    "zipcode": zipcode,
    "lat": lat,
    "long": long,
    "sqft_living15": sqft_living15,
    "sqft_lot15": sqft_lot15,
    "sale_year": sale_year,
    "sale_month": sale_month,
    "house_age": house_age,
    "was_renovated": was_renovated,
    "age_since_renovation": age_since_renovation,
    "sqft_living_per_floor": sqft_living_per_floor,
    "bath_per_bed": bath_per_bed
}])
 
if st.button("Predict Price"):
    try:
        prediction = model.predict(input_data)[0]
        st.markdown(f"<h3 style='color:black; font-size:24px;'>🏡 Predicted Price: ${prediction:,.2f}</h3>", unsafe_allow_html=True)
    except Exception as e:
        st.error(f"❌ Error: {e}")
