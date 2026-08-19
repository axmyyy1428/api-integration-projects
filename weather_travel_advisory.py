import requests
def get_location(city):
    geo_url="https://geocoding-api.open-meteo.com/v1/search"
    geo_Pram={
        "name": city,
        "count":1,
        "format":"json"
    }
    response=requests.get(geo_url,params=geo_Pram,timeout=5)
    response.raise_for_status()
    result=response.json()
    if"results" not in result or len(result["results"]) == 0:
        return None, None, None
    lat=result["results"][0]["latitude"]
    log=result["results"][0]["longitude"]
    country=result["results"][0]["country"]
    
    return lat,log,country

def get_weather(lat,log):
    weather_url="https://api.open-meteo.com/v1/forecast"
    weather_pram={
        "longitude":log,
        "latitude":lat,
        "current_weather":"true",
    }
    weather_agent={
        "user_agent":"WeatherAppIntegration/1.0",
        "Accept": "application/json"
    }
    response=requests.get(weather_url,params=weather_pram,headers=weather_agent,timeout=5)
    response.raise_for_status()
    result=response.json()
    tem=result["current_weather"]["temperature"]
    wind=result["current_weather"]["windspeed"]
    return tem,wind

def main():
    print("=====================================================")
    print("    🌍 SMART TRAVEL WEATHER & ADVISORY SYSTEM 🌍    ")
    print("=====================================================")
    input_city=input('Enter city name: ').strip()
    
    try:
        lat, log, country=get_location(input_city)
        if lat == None:
            print('City not found! ')
            return
        tem, wind=get_weather(lat, log)

#output
        print(f"🔍 Locating {input_city}'...")
        print(f'📍 Found: {input_city}, {country} (Lat: {lat}, Lon: {log})')
        print(f"🌐 Fetching live metrics & forecast...")
        print("---------------------------------------------------")
        print(f'            📊 LIVE WEATHER REPORT')
        print("---------------------------------------------------")
        print(f'• City           : {input_city}, {country}')
        print(f'• Temperature    : {tem}°C')
        print(f'• Wind Speed     : {wind}km/h')
        print("---------------------------------------------------")
        print('             💡 TRAVEL ADVISORY:')
        print("---------------------------------------------------")
        if tem > 35 and  wind > 20 :
            print(f'⚠️ Advisory: High Temperature! Keep staff hydrated.')
            print(f"💨 Advisory: High Winds! Avoid outdoor setup")
        elif tem > 35 :
            print(f'⚠️ Advisory: High Temperature! Keep staff hydrated.')
        elif wind > 20 :
            print(f"💨 Advisory: High Winds! Avoid outdoor setup")
        else:
            print(f"✅ Weather is pleasant for outdoor activities. ")
        print("---------------------------------------------------")
    except requests.exceptions.ConnectionError:
        print('❌ Connection Error: Internet is disconnected or server unreachable.')
    except requests.exceptions.HTTPError:
        print('❌ HTTP Error: Server responded with status code error.')
    except requests.exceptions.Timeout:
        print("\n❌ Timeout Error: Server response time limit exceeded.")
    except requests.exceptions.RequestException as err:
        print(f"\n❌ Unexpected Network Error: {err}")

# Program execution entry point
if __name__ == "__main__":
    main()
