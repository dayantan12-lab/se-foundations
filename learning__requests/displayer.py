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

print(send_request("GET", "https://api.github.com/users/does-not-exist-91238"))

# data = send_request("GET", url, timeout= 3)


def get_user_data(username):
    data = send_request("GET", f"https://api.github.com/users/{username}", timeout=5)
    if data["email"] is None:
        email = "Email is not public"
    else:
        email = data["email"]
    return email, data["public_repos"], data["created_at"]
    # main.py will use these values to print out a message


# print(get_user_data("dayantan12-lab"))


def five_recent_repos(username: str):
    payload = {"type": "all", "sort": "updated", "direction": "desc", "per_page": 5}
    data = send_request(
        "GET",
        f"https://api.github.com/users/{username}/repos",
        timeout=5,
        params=payload,
    )
    if len(data) == 0:
        return 0  # will get main.py to interpret this to display "This user has zero public repos"
    else:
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


# print(five_recent_repos("dayantan12-lab"))


def top_languages_used(username: str) -> dict:
    data = send_request(
        "GET", f"https://api.github.com/users/{username}/repos", timeout=5
    )
    language_count = {}
    for repo in data:
        if repo["language"] not in language_count:
            language_count[repo["language"]] = 1
        else:
            language_count[repo["language"]] += 1
    return language_count


# print(top_languages_used("octobox"))

