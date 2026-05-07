import streamlit as st
import pickle
import pandas as pd

# Teams aur Cities list
teams = ['Sunrisers Hyderabad', 'Mumbai Indians', 'Royal Challengers Bangalore',
         'Kolkata Knight Riders', 'Punjab Kings', 'Chennai Super Kings',
         'Rajasthan Royals', 'Delhi Capitals', 'Gujarat Titans', 'Lucknow Super Giants']

cities = ['Bangalore', 'Chandigarh', 'Delhi', 'Mumbai', 'Kolkata', 'Jaipur',
          'Hyderabad', 'Chennai',
          'Ahmedabad',   'Dharamshala',
          'Visakhapatnam', 'Pune', 'Raipur',
          'Bengaluru',
          'Lucknow', 'Guwahati', 'Mohali']

# Load model
pipe = pickle.load(open('pipe.pkl', 'rb'))

st.title('IPL Win Predictor')

col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox('Select Batting Team', sorted(teams))
with col2:
    bowling_team = st.selectbox('Select Bowling Team', sorted(teams))

selected_city = st.selectbox('Select Host City', sorted(cities))

target = st.number_input('Target Score', step=1)

col3, col4, col5 = st.columns(3)

with col3:
    score = st.number_input('Current Score', step=1)
with col4:
    overs = st.number_input('Overs Completed', min_value=0.0, max_value=20.0, step=0.1)
with col5:
    wickets = st.number_input('Wickets Fallen', min_value=0, max_value=10, step=1)

if st.button('Predict Probability'):
    # Logic Calculations
    runs_left = target - score
    balls_left = 120 - int(overs * 6)
    wickets_left = 10 - wickets
    crr = score / overs if overs > 0 else 0
    rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

    # Input DataFrame
    input_df = pd.DataFrame({
        'batting_team': [batting_team],
        'bowling_team': [bowling_team],
        'city': [selected_city],
        'runs_left': [runs_left],
        'balls_left': [balls_left],
        'wickets': [wickets_left],
        'total_runs_x': [target],
        'crr': [crr],
        'rrr': [rrr]
    })
    #st.write(input_df)


    # Prediction
    result = pipe.predict_proba(input_df)

    loss = result[0][0]
    win = result[0][1]

    # Result Display
    st.header(f"{batting_team}: {round(win * 100)}%")
    st.header(f"{bowling_team}: {round(loss * 100)}%")

