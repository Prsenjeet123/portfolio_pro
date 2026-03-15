from django.core.cache import cache
import requests
from django.conf import settings


def fetch_github_repos():
    cached_repos = cache.get("github_repos")
    if cached_repos:
        return cached_repos

    username = getattr(settings, "GITHUB_USERNAME", "")
    if not username:
        return []

    url = f"https://api.github.com/users/{username}/repos"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        repos = response.json()

        cleaned_repos = []

        for repo in repos:
            if repo.get("fork"):
                continue

            cleaned_repos.append({
                "name": repo.get("name"),
                "description": repo.get("description") or "No description available.",
                "html_url": repo.get("html_url"),
                "homepage": repo.get("homepage"),
                "language": repo.get("language"),
                "stargazers_count": repo.get("stargazers_count", 0),
            })

        cache.set("github_repos", cleaned_repos[:6], timeout=60 * 30)

        return cleaned_repos[:6]

    except requests.RequestException:
        return []