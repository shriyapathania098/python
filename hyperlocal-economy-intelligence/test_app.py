import streamlit as st
import pandas as pd

#st.title("My first app")
#st.write("Hello Everyone")

## Some basic elements
st.title("Main Title")
st.header("section Header")
st.subheader("Sub Section")
st.text("This is plain text")
st.write("Most Flexible work with text, charts ,tables, data")

##
df = pd.read_csv("hyperlocal_economy_processed.csv")
st.dataframe(df)

# Select box 
city = st.selectbox("Select your city",df['city'].unique())

##side bar
age = st.slider("Select Age",18,60)

# buttons
if st.button("Click Me"):
    st.write("Button Clicked")

# side bar: for filteration
st.sidebar.title("Filters")
city = st.sidebar.selectbox("cities",df["city"])

# charts in streamlit
st.line_chart(df["monthly_rent"])