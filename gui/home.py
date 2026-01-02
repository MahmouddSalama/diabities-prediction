import streamlit as st

st.title("Diabities Prediction Using AI")
with st.sidebar: 
    st.image(r'gui\30738medtec-futuristic-650.jpg')
    st.title('Diabities Prediction')
    st.info('This application is originally developed from the Machine learning model.')

    st.info("Diabetes prediction using AI is a cutting-edge application that harnesses the power of artificial intelligence to analyze data and identify individuals at risk of developing diabetes. By analyzing various factors like genetics, lifestyle, and medical history, AI algorithms can provide early warnings, enabling proactive healthcare interventions. This technology holds great promise in preventing and managing diabetes more effectively")

c1,c2=st.columns(2)
with c1:
    st.text_input("Pregnancies")
    st.text_input("Glucose")
    st.text_input("BloodPressure")
    st.text_input("SkinThickness")

with c2:
    st.text_input("Insulin")
    st.text_input("BMI")
    st.text_input("DiabetesPedigreeFunction")
    st.text_input("Age")
    
v1,v2,v3=st.columns(3)
with v1:
    st.text("")
with v2:
    if(st.button("Predict")):
        pass
with v3:
    st.text("")