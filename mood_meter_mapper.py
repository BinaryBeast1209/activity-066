import streamlit as st

# Define the threshold mapping
thresholds = {
    'low': (0, 30),
    'cautious': (31, 50),
    'neutral': (51, 70),
    'optimistic': (71, 90),
    'high': (91, 100)
}

# Define the mood labels
mood_labels = {
    'low': 'Sad',
    'cautious': 'Concerned',
    'neutral': 'Neutral',
    'optimistic': 'Hopeful',
    'high': 'Happy'
}

# Create the Streamlit app
st.title('Mood Meter Mapper')

# Create a live slider for the trust score
trust_score = st.slider('Trust Score', min_value=0, max_value=100, value=50)

# Create quick scenario buttons
scenarios = ['Low', 'Medium', 'High']
selected_scenario = st.selectbox('Quick Scenario', scenarios)
if selected_scenario == 'Low':
    trust_score = 20
elif selected_scenario == 'Medium':
    trust_score = 50
elif selected_scenario == 'High':
    trust_score = 80

# Determine the mood label based on the trust score
for mood, threshold in thresholds.items():
    if threshold[0] <= trust_score <= threshold[1]:
        mood_label = mood_labels[mood]
        break

# Create a visual mood card
st.write(f'### Your Mood: {mood_label}')
if mood_label == 'Sad':
    st.image('https://via.placeholder.com/100x100?text=Sad+Face')
elif mood_label == 'Concerned':
    st.image('https://via.placeholder.com/100x100?text=Concerned+Face')
elif mood_label == 'Neutral':
    st.image('https://via.placeholder.com/100x100?text=Neutral+Face')
elif mood_label == 'Hopeful':
    st.image('https://via.placeholder.com/100x100?text=Hopeful+Face')
elif mood_label == 'Happy':
    st.image('https://via.placeholder.com/100x100?text=Happy+Face')

# Create a rules legend
st.write('### Rules Legend')
for mood, threshold in thresholds.items():
    st.write(f'{mood_labels[mood]}: {threshold[0]}-{threshold[1]}')