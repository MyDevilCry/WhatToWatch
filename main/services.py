import os

import requests
from dotenv import load_dotenv

load_dotenv()


def fetch_movie_data_from_tmdb(title,year=None):
    tmdb_api_key = os.getenv("TMDB_API_KEY")
    urls = [
        ("movie","https://api.themoviedb.org/3/search/movie"),
    ("tv","https://api.themoviedb.org/3/search/tv")
    ]
    params = {"api_key": tmdb_api_key, "query": title,"year": year}

    for media_type, url in urls:
        try:
            response = requests.get(url, params=params,timeout=10)
            status_code = response.status_code
            if status_code == 200:
                data = response.json()
            else:
               continue
        except requests.exceptions.RequestException as e:
            print(e)
            continue
        results = data.get("results") or []
        if results:
            movie_info = results[0]
            return {"description": movie_info.get("overview"),"id": movie_info.get("id"),"media_type": media_type}
    return None

def fetch_credits_data_from_tmdb(tmdb_id,media_type):
    tmdb_api_key = os.getenv("TMDB_API_KEY")
    url = f"https://api.themoviedb.org/3/{media_type}/{tmdb_id}/credits"
    params = {"api_key": tmdb_api_key}

    try:
        response = requests.get(url,params=params,timeout=10)
        status_code = response.status_code
        if not status_code == 200:
            return None
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(e)
        return None
    cast = data.get("cast") or []
    crew = data.get("crew") or []

    actors = []
    for person in cast[:5]:
            actors.append(person.get("name"))

    directors = []
    for person in crew:
        if person.get("job") == "Director":
            directors.append(person.get("name"))
    return {"actors": actors, "directors": directors}



def fetch_anime_data_from_kitsu(title,year=None):
    url = "https://kitsu.io/api/edge/anime"
    params = {"filter[text]": title,"page[limit]": 1,"filter[year]": year}
    headers = {"Accept": 'application/vnd.api+json'}

    try:
        response = requests.get(url,params=params,headers=headers, timeout=10,)
        response.raise_for_status()
        payload = response.json()
    except (requests.exceptions.RequestException,ValueError) as e:
        print(e)
        return None

    items = payload.get("data") or []
    if not items:
        return None
    return {"description": items[0].get("attributes").get("synopsis")}
















