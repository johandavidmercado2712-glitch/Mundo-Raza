import requests
import config
from models.dog import DogSearchModel


# Headers requeridos por The Dog API
HEADERS = {
    "x-api-key": config.Config.DOG_API_KEY
}


def get_all_breeds():
    url = f"{config.Config.DOG_API_URL}/breeds"
    response = requests.get(url, headers=HEADERS)
    return response.json()


def search_breed(query: DogSearchModel):

    url = f"{config.Config.DOG_API_URL}/breeds/search"
    params = {"q": query.raza}
    
    response = requests.get(url, headers=HEADERS, params=params)
    print(response)
    return response.json()