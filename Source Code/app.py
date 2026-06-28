import streamlit as st
from MultiApp import MultiApp
from apps import ML_Model,app3,app5 # import your app modules here
from PIL import Image
app = MultiApp()
img = Image.open('home.jpeg')
if img.mode != 'RGB':
    img = img.convert('RGB')
st.image(img,width=250)
st.header('Welcome to the Web App Of Gradute Admission Prediction Model')		
st.subheader('Below is the navigation option to redirect to the Predication Model Page and Visualization Page')
app.add_app("Home Page",app5.app)
app.add_app("Prediction Model", ML_Model.app)
app.add_app("Visualization",app3.app)
app.run()


     


	 
	 
	 