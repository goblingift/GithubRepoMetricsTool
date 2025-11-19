import requests

# 1. Enter GitHub organization name here:
# "aws-samples", "Azure-Samples", "GoogleCloudPlatform".
GITHUB_ORG = "XXXXXXXXXXXXXXXXXXXX" 

# 2. Enter your GitHub personal access token here:
TOKEN = "XXXXXXXXXXXXXXXXXXXX"
PER_PAGE = 100
KEYWORDS = ("sample", "example", "demo", "tutorial")

def get_repos_page(page):
    url = f"https://api.github.com/orgs/{GITHUB_ORG}/repos"
    headers = {"Authorization": f"token {TOKEN}"}
    params = {"per_page": PER_PAGE, "page": page}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

def main():
    page = 1
    total_stars = 0
    total_forks = 0
    total_watchers = 0
    filtered_repos = 0
    repoUrl = ""
    while True:
        print(page)
        repos = get_repos_page(page)
        if not repos:
            break
        for repo in repos:
            repo_name_lower = repo['name'].lower()
            description = repo.get('description') or ""
            description_lower = description.lower()
            if any(keyword in repo_name_lower for keyword in KEYWORDS) or any(keyword in description_lower for keyword in KEYWORDS):
                total_stars += repo.get('stargazers_count', 0)
                total_forks += repo.get('forks_count', 0)
                repoUrl = repo.get('html_url', '')

                # Convert repoUrl from web URL to API URL
                api_repo_url = repoUrl.replace("https://github.com/", "https://api.github.com/repos/")
                
                # Call the API URL again to get full details including subscribers_count (watchers)
                headers = {"Authorization": f"token {TOKEN}"}
                response2 = requests.get(api_repo_url, headers=headers)
                response2.raise_for_status()
                repo_details = response2.json()
                total_watchers += repo_details.get('subscribers_count', 0)

                filtered_repos += 1
        page += 1
    print(f"Total stars for filtered repositories: {total_stars}")
    print(f"Total forks for filtered repositories: {total_forks}")
    print(f"Total watchers for filtered repositories: {total_watchers}")
    print(f"Number of repositories matching filter: {filtered_repos}")

if __name__ == "__main__":
    main()