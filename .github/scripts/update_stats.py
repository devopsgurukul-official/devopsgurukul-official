import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


USERNAME = "devopsgurukul-official"
START = "<!-- github-stats:start -->"
END = "<!-- github-stats:end -->"


def summarize_stats(user, pages):
    if user["login"] != USERNAME:
        raise ValueError("The API returned a different GitHub account")
    repositories = [
        repository
        for page in pages
        for repository in page
        if repository["private"] is False
        and repository["owner"]["login"] == USERNAME
    ]
    return {
        "repositories": len(repositories),
        "followers": user["followers"],
        "stars": sum(repository["stargazers_count"] for repository in repositories),
        "forks": sum(repository["forks_count"] for repository in repositories),
    }


def update_readme(content, stats, date):
    if content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("README must contain exactly one pair of statistics markers")
    start = content.index(START) + len(START)
    end = content.index(END)
    if start > end:
        raise ValueError("README statistics markers are out of order")
    table = (
        "\n\n| Public repositories | Followers | Stars received | Forks |\n"
        "| :---: | :---: | :---: | :---: |\n"
        f"| {stats['repositories']} | {stats['followers']} | "
        f"{stats['stars']} | {stats['forks']} |\n\n"
        f"Last refreshed: **{date} (UTC)**.\n\n"
    )
    return content[:start] + table + content[end:]


def main():
    user = json.loads(
        subprocess.check_output(["gh", "api", f"users/{USERNAME}"], text=True)
    )
    pages = json.loads(
        subprocess.check_output(
            [
                "gh", "api", "--paginate", "--slurp",
                f"users/{USERNAME}/repos?type=owner&per_page=100",
            ],
            text=True,
        )
    )
    readme = Path(__file__).resolve().parents[2] / "README.md"
    content = readme.read_text(encoding="utf-8")
    updated = update_readme(
        content,
        summarize_stats(user, pages),
        datetime.now(timezone.utc).date().isoformat(),
    )
    if updated != content:
        readme.write_text(updated, encoding="utf-8")
        print("Updated the public GitHub statistics.")
    else:
        print("Public GitHub statistics are already up to date.")


if __name__ == "__main__":
    main()
