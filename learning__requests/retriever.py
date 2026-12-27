import models
import requests


def send_request(method: str, url: str, timeout: int = 3, **kwargs):
    try:
        response = requests.request(method, url, timeout=timeout, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError:
        status = response.status_code
        if status == 404:
            raise models.UrlNotFoundError
        elif status == 403:
            raise models.MaxRequestError
        else:
            raise  


# data = send_request("GET", url, timeout= 3)


def get_user_data(username):
    data = send_request("GET", f"https://api.github.com/users/{username}", timeout=5)
    if data["email"] is None:
        email = "Email is not public"
    else:
        email = data["email"]
    return email, data["public_repos"], data["created_at"]
    # main.py will use these values to print out a message


def five_recent_repos(username: str):
    payload = {"type": "all", "sort": "updated", "direction": "desc", "per_page": 5}
    data = send_request(
        "GET",
        f"https://api.github.com/users/{username}/repos",
        timeout=5,
        params=payload,
    )
    recent_repos = []
    for repo in data:
            name = repo["name"]
            description = repo["description"]
            if description is None:
                description = "No description for this repo"
            latest_update = repo["updated_at"]
            recent_repos.append(
                {
                    "name": name,
                    "description": description,
                    "latest_update": latest_update,
                }
            )
    return recent_repos



def top_languages_used(username: str) -> dict:
    data = send_request(
        "GET", f"https://api.github.com/users/{username}/repos", timeout=5, params={"per_page": 100}
    )
    language_count = {}
    for repo in data:
        language = repo["language"] 
        if language is None:
            language = "Unknown"
        if language not in language_count:
            language_count[language] = 1
        else:
            language_count[language] += 1 




    return language_count


if __name__ == "__main__":
    print(top_languages_used("dayantan12-lab"))


