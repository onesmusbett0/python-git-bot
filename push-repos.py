import os
import subprocess

# Your new GitHub username
NEW_USERNAME = "onesmusbett0"

# Folder where your cloned repos are
CLONE_DIR = "github_repos"  # change if different

# Save current working directory
original_cwd = os.getcwd()

# Loop through all folders in the clone directory
for repo_folder in os.listdir(CLONE_DIR):
    repo_path = os.path.join(CLONE_DIR, repo_folder)
    if not os.path.isdir(repo_path):
        continue

    print(f"\nProcessing repository: {repo_folder}")

    # Ask if you want to skip this repo
    skip = input("Do you want to skip this repository? (y/N): ").strip().lower()
    if skip == 'y':
        print(f"⏭ Skipping {repo_folder}")
        continue

    # Ask for description or skip
    desc = input("Enter a description for this repo (or press Enter to skip): ").strip()

    # Change to repo directory
    os.chdir(repo_path)

    # Create new repo on GitHub using gh
    create_command = ["gh", "repo", "create", f"{NEW_USERNAME}/{repo_folder}", "--public"]
    if desc:
        create_command += ["--description", desc]
    # Add any argument to skip confirmation
    create_command += ["--confirm"]

    subprocess.run(create_command)

    # Update remote URL
    subprocess.run(["git", "remote", "set-url", "origin", f"https://github.com/{NEW_USERNAME}/{repo_folder}.git"])

    # Push all branches and tags
    subprocess.run(["git", "push", "--all", "origin"])
    subprocess.run(["git", "push", "--tags", "origin"])

    print(f"✅ {repo_folder} pushed to GitHub!\n")

    # Restore original working directory
    os.chdir(original_cwd)

print("✅ All selected repositories have been processed and pushed to your new account!")
