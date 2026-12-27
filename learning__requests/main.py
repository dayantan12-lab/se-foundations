import retriever
import os
from dotenv import load_dotenv
import models
import sys
import requests

load_dotenv()

# GOAL: user inputs username, catch errors, display info 
# info to be displayed, email, number of public repos, when the account was created
# recent_repos they updated 
# top languages they used for 100 repos
def get_default_user():
    default_user = os.getenv("DEFAULT_USER")
    if not default_user:
        print("Look at .env.example and write your own .env file!")
        sys.exit(1)
    return default_user

def main():
    username = input("Please input username (Type Enter for default): ")
    if username == "":
        username = get_default_user()

    try: 
        email, public_repos, created_at = retriever.get_user_data(username)
        recent_repos = retriever.five_recent_repos(username)
        language_count = retriever.top_languages_used(username)
    except models.UrlNotFoundError:
        print("Invalid username inputted!")
        sys.exit(1)
    except models.MaxRequestError:
        print("Max requests reached!")
        sys.exit(1)
    except requests.exceptions.Timeout:
        print("Server has timed out!")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("Connection error!")
        sys.exit(1)
    except requests.exceptions.HTTPError as err:
        print(f"Github has run into an error. Status code: {err.response.status_code}")
        sys.exit(1)
    else:
        print(f"""
Username: {username}
Email: {email}
Created On: {created_at}
Public_repos: {public_repos}
5 Most Recently Updated Repos: {recent_repos}
Top languages used for 100 repos: {language_count}
        """)


if __name__ == "__main__":
    main()