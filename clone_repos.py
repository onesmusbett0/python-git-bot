import requests
import os
import subprocess

# Replace with your old GitHub username
OLD_USERNAME = "onesmuskipchumba0"

# Folder to clone repos into
CLONE_DIR = "github_repos"
os.makedirs(CLONE_DIR, exist_ok=True)

# GitHub API URL for public repos
url = f"https://api.github.com/users/{OLD_USERNAME}/repos?per_page=100"

response = requests.get(url)
repos = response.json()

for repo in repos:
    repo_name = repo['name']
    clone_url = repo['clone_url']
    print(f"Cloning {repo_name}...")
    subprocess.run(["git", "clone", clone_url, os.path.join(CLONE_DIR, repo_name)])

print("All repositories have been cloned!")
