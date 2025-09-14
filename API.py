import requests
import os

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY") or "YOUR_API_KEY"

def fetch_api_data(url, params=None):
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            print(f" Error: Received status code {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f" Network error: {e}")
        return None

def show_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    data = fetch_api_data(url)
    if data:
        print("\n🃏 Joke:")
        print(f"{data['setup']}")
        print(f"{data['punchline']}")

def show_trivia():
    url = "https://opentdb.com/api.php"
    params = {"amount": 1, "type": "multiple"}
    data = fetch_api_data(url, params)
    if data and data["response_code"] == 0:
        q = data["results"][0]
        print("\n Trivia:")
        print(f"Q: {q['question']}")
        options = q["incorrect_answers"] + [q["correct_answer"]]
        for i, opt in enumerate(sorted(options), 1):
            print(f"{i}. {opt}")
        print(f" Answer: {q['correct_answer']}")

def show_cat_fact():
    url = "https://catfact.ninja/fact"
    data = fetch_api_data(url)
    if data:
        print("\n Cat Fact:")
        print(data["fact"])

def show_weather():
    city = input(" Enter city name: ").strip()
    if not OPENWEATHER_API_KEY or OPENWEATHER_API_KEY == "YOUR_API_KEY":
        print(" Please set your OpenWeatherMap API key.")
        return
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }
    data = fetch_api_data(url, params)
    if data and "main" in data:
        print(f"\n Weather in {data['name']}:")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Condition: {data['weather'][0]['description'].title()}")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Wind Speed: {data['wind']['speed']} m/s")
    else:
        print(" Could not retrieve weather data.")

def main():
    while True:
        print("\n API Playground")
        print("1. Get a Joke")
        print("2. Get a Trivia Question")
        print("3. Get a Cat Fact")
        print("4. Get Weather Info")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_joke()
        elif choice == "2":
            show_trivia()
        elif choice == "3":
            show_cat_fact()
        elif choice == "4":
            show_weather()
        elif choice == "5":
            print(" Exiting. Happy coding!")
            break
        else:
            print(" Invalid choice. Try again.")

if __name__ == "__main__":
    main()
