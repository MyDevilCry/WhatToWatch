from django.conf import settings
import requests


def fetch_movie_data_from_tmdb(title,media_type,year=None):
    tmdb_search = {
    "movie": ("https://api.themoviedb.org/3/search/movie" , "primary_release_year"),
    "tv" : ("https://api.themoviedb.org/3/search/tv", "first_air_date_year"),
    }


    params = {"api_key": settings.TMDB_API_KEY, "query": title,}
    url, year_param = tmdb_search[media_type]
    if year:
        params[year_param]=year

    try:
        response = requests.get(url, params=params, timeout=10)
        status_code = response.status_code
        if not status_code == 200:
            return None
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(e)
        return None
    results = data.get("results") or []
    if results:
        first = results[0]
        return {
            "description": first.get("overview"),
            "id": first.get("id"),
            "media_type": media_type,
        }
    return None



def fetch_credits_data_from_tmdb(tmdb_id,media_type):
    url = f"https://api.themoviedb.org/3/{media_type}/{tmdb_id}/credits"
    params = {"api_key": settings.TMDB_API_KEY}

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
















