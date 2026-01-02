# Diabetes Prediction System 🏥

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Latest-orange.svg)](https://scikit-learn.org/)

A comprehensive end-to-end solution for predicting the likelihood of diabetes based on clinical parameters. This project leverages Machine Learning (Logistic Regression) to provide accurate predictions and offers a user-friendly interface for both patients and healthcare providers.

---

## 🚀 Features

- **Brain-Powered Predictions**: Uses a Logistic Regression pipeline with Polynomial Features for enhanced accuracy.
- **Dual Interface**:
  - **REST API**: Powered by Flask for seamless integration with other services.
  - **Interactive GUI**: Built with Streamlit for a smooth user experience.
- **User Management**: Integrated SQLite database for secure registration and login.
- **Smart Analytics**: In-depth Exploratory Data Analysis (EDA) visualized through Jupyter Notebooks.
- **Integrated Chatbot**: Immediate assistance and information about diabetes through an AI-driven chatbot.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Frontend**: Streamlit
- **Machine Learning**: Scikit-Learn, Joblib, NumPy, Pandas
- **Visualization**: Matplotlib, Seaborn
- **Database**: SQLite3

---

## 📂 Project Structure

```bash
├── api.py                  # Flask API entry point
├── requirements.txt        # Project dependencies
├── model_diabities         # Pre-trained ML model (Joblib)
├── diabetes.csv            # Dataset (Pima Indians Diabetes)
├── gui/                    # Streamlit Frontend
│   ├── login_register.py   # User Auth portal
│   ├── home.py             # Prediction Dashboard
│   └── database.py         # DB operations
├── chatBot/                # Chatbot Logic and Models
└── notebooks/              # EDA and Model Training (ipynb)
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/diabetes-prediction.git
cd diabetes-prediction
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the Backend API
```bash
python api.py
```

### 4. Launch the GUI
```bash
streamlit run gui/login_register.py
```

---

## 📊 Dataset

The model is trained on the **Pima Indians Diabetes Dataset**, which includes parameters such as:
- Pregnancies
- Glucose Level
- Blood Pressure
- Skin Thickness
- Insulin Level
- BMI
- Diabetes Pedigree Function
- Age

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 📬 Contact

Project Link: [https://github.com/your-username/diabetes-prediction](https://github.com/your-username/diabetes-prediction)

---
*Disclaimer: This tool is for educational purposes only and should not be used as a substitute for professional medical advice.*
