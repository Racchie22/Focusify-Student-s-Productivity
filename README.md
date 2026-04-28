# Focusify-Student-s-Productivity
Focusify is a machine learning-based web application that analyzes student habits and predicts productivity and addiction levels based on behavioral patterns.

Features:
Predicts productivity score using regression
Classifies addiction level (Low / Medium / High)
Interactive dashboard with EDA insights
Personalized improvement suggestions
Feature engineering based on behavioral psychology

Models Used :

Random Forest Regressor (Productivity Prediction), 
Random Forest Classifier (Addiction Prediction)

Model Performance:

R² Score: 0.76

MAE: 9.89

MSE: 166.48

Classification Accuracy: ~92%

Dataset (uploaded in repo):
Rows: 10000
Columns : 13

The dataset contains student behavioral data including: 
Screen Time,
Study Hours,
Sleep Hours,
Notifications,
Focus & Distraction Scores,
Coffee Consumption,
Break Patterns,
and more...

Includes noise, missing values, and outliers to simulate real-world data.

🛠️ Tech Stack:
Python,
Streamlit,
Scikit-learn,
Pandas & NumPy,
Matplotlib & Seaborn

💡Key Insight:
The model shows that study efficiency and digital distractions significantly impact productivity, with notifications and screen time being major negative factors.

Future Improvements:
Deploy online (Streamlit Cloud),
Add real-time data tracking,
Improve model accuracy with advanced techniques

👨‍💻 Author:

Rachit Agrawal
