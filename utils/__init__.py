
import requests

key = '642HYMEB9RKZ8CYP64VUPUSBY'
BASE_URL = 'https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}'

user_id = 12345
path = '/users/{id}'

def find_weather(city: str) -> dict:
    """This function is used to find the weather for the given city"""
    params = {
        'unitGroup': 'metric',
        'include': 'current',
        'key': key,
        'contentType': 'json',
    }
    response = requests.get(BASE_URL.format(city=city), params=params)
    result = response.json()["days"][0]
    print("api call result is ",result["conditions"],result["description"])
    return result




