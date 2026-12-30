# GitHub Profile Summary (CLI)
 
Type in a GitHub username and get a quick summary of that profile: public email, when the account was created, number of public repos, the 5 most recently updated repos and the languages used. The data comes from the GitHub REST API.
 
## Setup
 
Requires Python 3.10 or newer.
 
1. Clone the repo and go into the project folder:
 
   ```powershell
   git clone https://github.com/dayantan12-lab/se-foundations.git
   cd se-foundations/github_profile_summary
   ```
 
2. Create and activate a virtual environment:
 
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
 
   On Mac/Linux, activate with `source .venv/bin/activate`.
 
3. Install the packages:
 
   ```powershell
   python -m pip install -r ../requirements.txt
   ```
 
4. Optional: set a default username. Copy `.env.example` to a new file called `.env` and change the value:
 
   ```text
   DEFAULT_USER=your-github-username
   ```
 
## Usage
 
```powershell
python main.py
```
 
Type a username, or press Enter to use the default from `.env`.
 
**Output:**
 
```text
Please input username (Type Enter for default): dayantan12-lab
 
Username: dayantan12-lab
Email: Email is not public
Created On: 2025-12-29T14:48:13Z
Public_repos: 2
5 Most Recently Updated Repos: [{'name': 'se-foundations', 'description': 'My journey to learning software engineering fundamentals', 'latest_update': '2026-12-03T03:29:38Z'}, {'name': 'webflyx', 'description': 'No description for this repo', 'latest_update': '2026-07-13T09:35:38Z'}]
Top languages used for 100 repos: {'Python': 1, 'Unknown': 1}
```
 
## When something goes wrong
 
Each of these prints one short message instead of a traceback:
 
| Problem | Message |
|---|---|
| Username does not exist | `Invalid username inputted!` |
| GitHub refuses the request (403, usually the hourly limit) | `Max requests reached!` |
| GitHub takes too long to reply | `Server has timed out!` |
| No internet connection | `Connection error!` |
| Any other error from GitHub | `Github has run into an error. Status code: ...` |
| Enter pressed with no default set | `Look at .env.example and write your own .env file!` |
 
## Tests
 
```powershell
python -m pytest
```
 
The tests replace the real request with a fake one (mocking), so they run without internet and do not use up GitHub's request limit.
 
## How it is organised
 
- `main.py`: asks for the username, prints the summary and handles errors
- `retriever.py`: sends the requests to GitHub and returns the data
- `models.py`: the custom errors
- `test_retriever.py`: the tests
 
## Good to know
 
- Languages are counted by each repo's main language, for up to 100 repos. `Unknown` means GitHub lists no language for that repo.
- No GitHub account or token is needed. Without a token, GitHub limits how many requests you can make per hour.
 