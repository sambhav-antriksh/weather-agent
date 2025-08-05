import streamlit as st
import requests

# Set your OpenWeatherMap API key here
API_KEY = 'a49743f7c7d906bbc9f1c4c516f9e772'

def get_weather(city):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        weather = {
            'city': data['name'],
            'temp': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'description': data['weather'][0]['description'].capitalize(),
            'humidity': data['main']['humidity'],
            'wind_speed': data['wind']['speed']
        }
        return weather
    else:
        return None

# ====================
# Streamlit UI Section
# ====================

st.title('☁️ Weather Insight Agent')
st.write('Get current weather information for any city')

city_input = st.text_input('Enter city name:')

if city_input:
    weather = get_weather(city_input)
    if weather:
        st.subheader(f"Weather in {weather['city']}")
        st.write(f"**Temperature:** {weather['temp']} °C")
        st.write(f"**Feels Like:** {weather['feels_like']} °C")
        st.write(f"**Description:** {weather['description']}")
        st.write(f"**Humidity:** {weather['humidity']}%")
        st.write(f"**Wind Speed:** {weather['wind_speed']} m/s")
    else:
        st.error('City not found. Please check the name and try again.')
else:
    st.info("👆 Please enter a city name above to get the weather update.")
