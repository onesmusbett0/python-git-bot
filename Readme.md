# Python Git Bot
## Description

This project is a solution to a problem i faced recently. I lost my github account and couldn't recover it. I created this simple bot to transfer all my projects from my github account to my new account. This was very helpful since i did not have the projects saved locally.

## 1. "clone_repos.py"

This file clones all the repos of a specified user in the "OLD_USERNAME" variable and stores them in "github_repos" folder. All you need is to install requests library ` pip install requests`.  Then run the file with `python clone_repos.py`

## 2. "push-repos.py"
This file will push all the repos that had been cloned. It will ask for options to skip and enter a description for each repo to be pushed. The repos pushed are in the `github_repos` folder. This also uses the `requests` library and github API. This also requires `gh` installed for creating repos locally from your computer. When al requirements have been met you can then run `python push-repos.py` to push them. The `NEW_USERNAME` variable is the username of your new account.

## Requirements.
* Python
* Requests library.
* gh installed on computer.

## Contributions

### Clone the repo
`git clone https://github.com/onesmusbett0/python-git-bot`
### Create a branch
`git checkout -b MY_NEW_BRANCH`
### Make changes and push to github.
`git push -u origin MY_NEW_BRANCH`

