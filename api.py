import re
from flask import Flask,request,jsonify
import joblib 
import numpy as np
from chatBot.methods import *
model=joblib.load('model_diabities')
app=Flask(__name__)

@app.route('/')
def home():
	return "Hello world"

@app.route('/predict_diabities',methods=['POST'])
def predict():
    d={
        0:'no',
        1:'yes'
    }
    
    Pregnancies=request.form.get('Pregnancies')
    Glucose=request.form.get('Glucose')
    BloodPressure=request.form.get('BloodPressure')
    # SkinThickness=request.form.get('SkinThickness')
    Insulin=request.form.get('Insulin')
    BMI=request.form.get('BMI')
    DiabetesPedigreeFunction=request.form.get('DiabetesPedigreeFunction')
    Age=request.form.get('Age')
    res=model.predict([[Pregnancies, Glucose, BloodPressure, 0, Insulin,BMI, DiabetesPedigreeFunction, Age]])[0]

    return jsonify({'Outcome':str(d[res])})

@app.route('/Bot',methods=['POST'])
def bot():
	txt=request.form.get('question')
	res=chatbot_response(txt)
	return jsonify({'text':str(res),'uid':"bot"})

if __name__ =='__main__':
	app.run(debug=True)