import streamlit as st

import os




# Set the title of the web page
st.title("Diabities Prediction Using AI")
with st.sidebar: 
    st.image(r'gui\30738medtec-futuristic-650.jpg')
    st.title('Diabities Prediction')
    st.info('This application is originally developed from the Machine learning model.')

st.info("Diabetes prediction using AI is a cutting-edge application that harnesses the power of artificial intelligence to analyze data and identify individuals at risk of developing diabetes. By analyzing various factors like genetics, lifestyle, and medical history, AI algorithms can provide early warnings, enabling proactive healthcare interventions. This technology holds great promise in preventing and managing diabetes more effectively")

st.text("")
st.text("")
c1,c2,c3=st.columns(3)
with c1:
    st.text("")
with c2:
    if(st.button("Get Start")):
        os.system("streamlit run gui\login_register.py")
with c3:
    st.text("")
    