import requests
import os
from dotenv import load_dotenv
import sys

load_dotenv()

username = input("Please input username: ")


def get_default_user():
    default_user = os.getenv("DEFAULT_USER")
    if not default_user:
        print("Look at .env.example and write your own .env file!")
        sys.exit(1)
    return default_user


if username == "":
    username = get_default_user()


def get_user_data(username):
    try:
        r = requests.get(f"https://api.github.com/users/{username}", timeout=5)
        r.raise_for_status()
    except requests.exceptions.Timeout:
        print("Server has timed out!")
    except requests.exceptions.ConnectionError:
        print("Connection error!")
    except requests.exceptions.HTTPError as err:
        if r.status_code == 404:
            print("Invalid username")
        elif r.status_code == 403:
            print("Max requests reached for the hour")
        else:
            print(f"Error {err} occurred")
    else:
        data = r.json()
        if data["email"] is None:
            email = "Email is not public"
        else:
            email = data["email"]
        print(
            f"Email: {email} , Number of public repos: {data['public_repos']}, Account created at: {data['created_at']}"
        )


get_user_data(username)


def five_recent_repos(username):
    payload = {"type": "all", "sort": "updated", "direction": "desc", "per_page": 5}
    try:
        r = requests.get(
            f"https://api.github.com/users/{username}/repos", timeout=5, params=payload
        )
        r.raise_for_status()
    except requests.exceptions.Timeout:
        print("Server has timed out!")
    except requests.exceptions.ConnectionError:
        print("Connection error!")
    except requests.exceptions.HTTPError as err:
        if r.status_code == 404:
            print("Invalid username")
        elif r.status_code == 403:
            print("Max requests reached for the hour")
        else:
            print(f"Error {err} occurred")
    else:
        if len(r.json()) == 0:
            print("This user has zero public repos")
        else:
            for repo in r.json():
                name = repo["name"]
                description = repo["description"]
                if description is None:
                    description = "No description for this repo"
                latest_update = repo["updated_at"]
                print(
                    f"Title of repo: {name}, Description: {description}, Last updated: {latest_update}"
                )


five_recent_repos(username)


# r = requests.get("https://api.github.com/users/dayantan12-lab", timeout=5)
# print(r.headers)
