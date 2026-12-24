import streamlit as st
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt


# Login
Login_opsion = st.sidebar.radio("Login/Singup", ("Login", "Singup"))
if Login_opsion == "Login":
    with st.sidebar.form("Login"):
        st.write("🫆Login Here")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        # Every form must have a submit button.
        submitted = st.form_submit_button("Login")
        if submitted:
            pass
else:
     with st.sidebar.form("Signup"):
        st.write("🫆Signup Here")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        email = st.text_input("Email")
        # Every form must have a submit button.
        submitted = st.form_submit_button("Singup")
        if submitted:
            pass
   
# Banner 
st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ59nGnHD9xZf0BAx3h5TyGqNbLD77x5VipyJZE7H8PWQ&s=10", use_container_width=True)
st.title(":zap: Telegram Dashboard")

# Metrics
col1, col2 = st.columns(2)
col1.metric(label="🥳Telegram Members", value="4000", delta="+100")
col2.metric(label="🥳Website Members", value="2000", delta="+10")

# Statistics
with st.expander("Statistics"):
   fig, ax= plt.subplots(1, 1, figsize=(10, 5))
   sns.histplot(np.random.randn(100), ax=ax)
   st.pyplot(fig)

# User Info
with st.expander("😉User Profile:"):
    col1, col2= st.columns(2)
    col1.text_input("Name:")
    col2.text_input("Location:")
    enable = st.toggle("Activate feature")
    if enable:
        st.write("Feature activated!")
        
    picture = st.camera_input("Take a picture", disabled=not enable)

    if picture:
        st.image(picture)