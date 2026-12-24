import requests

username = input("Please input username: ")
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
        print(f"Email: {email} , Number of public repos: {data["public_repos"]}, Account created at: {data["created_at"]}")

get_user_data(username)