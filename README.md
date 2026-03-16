# 🏋️ AI Gym Calories Burn Predictor

## 📌 Project Description
The **AI Gym Calories Burn Predictor** is a machine learning web application that estimates the number of calories burned during a workout session. The system analyzes user workout parameters such as gender, age, height, weight, workout duration, heart rate, and body temperature to predict calorie expenditure.

The model is trained using the **Random Forest Regression algorithm** and deployed through a **Streamlit web interface**, allowing users to interactively enter workout details and receive instant predictions along with visual insights.

This project demonstrates how machine learning models can be integrated with a web-based dashboard to build practical applications for **fitness analytics and health monitoring**.

---

## 🎯 Objectives
- Predict calories burned during workouts using machine learning.
- Build an interactive web application for real-time predictions.
- Visualize prediction results through charts and dashboards.
- Demonstrate an end-to-end machine learning pipeline.

---

## ✨ Features
- Predict calories burned during exercise
- Interactive dashboard built with Streamlit
- Real-time predictions based on user inputs
- Visualization of calorie burn using gauge meters
- Simple and user-friendly interface

---

## 📊 Input Parameters
The prediction model uses the following inputs:

- Gender  
- Age  
- Height  
- Weight  
- Workout Duration  
- Heart Rate  
- Body Temperature  

---

## 📈 Output
The system predicts the **number of calories burned (kcal)** during a workout session.

The application also displays:
- Workout intensity level
- Calorie burn gauge visualization
- Fitness dashboard analytics

---

## 🧠 Machine Learning Model
The project uses the **Random Forest Regressor** algorithm.

### Why Random Forest?
- Handles complex relationships between variables
- Works well with tabular datasets
- Reduces overfitting using ensemble learning
- Provides strong predictive performance

---

## 📂 Project Structure
```
ML_Project
│
├── artifacts
│   ├── model.pkl
│   ├── preprocessor.pkl
│   ├── train.csv
│   └── test.csv
│
├── notebook
│   └── data
│       └── calories.csv
│
├── src
│   ├── components
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── pipeline
│   │   ├── train_pipeline.py
│   │   └── predict_pipeline.py
│   │
│   ├── logger.py
│   └── exception.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```
git clone https://github.com/yourusername/AI-Gym-Calorie-Predictor.git
```

Navigate to the project directory

```
cd ML_Project
```

Install dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Train the machine learning model

```
python -m src.pipeline.train_pipeline
```

Run the Streamlit application

```
streamlit run app.py
```

The application will open in your browser.

---

## 📊 Dataset
Dataset used: **Calories Burnt Prediction Dataset**

The dataset contains workout-related information and corresponding calories burned.

Example features include:
- Gender
- Age
- Height
- Weight
- Duration
- Heart Rate
- Body Temperature
- Calories

---

## 🛠 Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib

---

## 🔮 Future Improvements
- Add advanced machine learning models
- Implement workout recommendation system
- Add user profile and fitness tracking
- Improve visualization with advanced analytics

---

