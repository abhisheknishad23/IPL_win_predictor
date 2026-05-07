Overview
This is a Machine Learning-based Win Predictor for the Indian Premier League (IPL). 
The application provides real-time winning probabilities for the chasing team based on various match parameters.
It helps cricket enthusiasts and analysts understand how factors like required run rate, wickets lost, and venue 
impact the final outcome of a high-pressure T20 game.

Features
Real-time Prediction: Get instant win percentages as you update match data.

Dynamic Inputs: Adjust parameters like Target, Current Score, Overs, and Wickets.

Comprehensive Coverage: Includes all major IPL teams and venues.

User-Friendly UI: A clean and interactive dashboard built using Streamlit.

Tech Stack
Language: Python
Libraries: Pandas, NumPy, Scikit-Learn

Model: Logistic Regression / XGBoost (Accuracy: ~80%+)

Web Framework: Streamlit

Data Source: kaggle

How it Works
The model is trained on historical ball-by-ball data to calculate:

Current Run Rate (CRR)
Required Run Rate (RRR)

Win Probability based on the chasing team's current situation.

Installation & Usage
Clone the repository:

git clone https://github.com/abhisheknishad23/IPL_win_predictor.git
Install dependencies:

pip install streamlit
Run the app:
streamlit run app.py