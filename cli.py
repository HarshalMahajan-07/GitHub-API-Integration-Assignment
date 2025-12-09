import argparse
import requests
import sys
from cache import Cache

GITHUB_API = "https://api.github.com"

def safe_get(url, params=None, timeout=6):
    try:
        r = requests.get(url, params=params, timeout=timeout, headers={"Accept":"application/vnd.github.v3+json"})
        r.raise_for_status()
        data = r.json()
        if data is None:
            raise ValueError("Empty JSON")
        return data
    except requests.exceptions.Timeout:
        print("Error: upstream request timed out", file=sys.stderr)
        sys.exit(2)
    except requests.exceptions.HTTPError as e:
        status = getattr(e.response, 'status_code', 502)
        print(f"HTTP error {status}: {e}", file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"Request failed: {e}", file=sys.stderr)
        sys.exit(2)

def list_repos(username, language=None, per_page=30, page=1):
    params = {"per_page": per_page, "page": page, "type": "owner", "sort": "updated"}
    data = safe_get(f"{GITHUB_API}/users/{username}/repos", params=params)
    out = []
    for r in data:
        repo_lang = r.get("language")
        if language and repo_lang and repo_lang.lower() != language.lower():
            continue
        out.append(f"{r.get('full_name')} | {repo_lang} | ⭐ {r.get('stargazers_count')} | forks {r.get('forks_count')}")
    for line in out:
        print(line)

def repo_detail(owner, repo):
    data = safe_get(f"{GITHUB_API}/repos/{owner}/{repo}")
    lines = [
        f"Full name: {data.get('full_name')}",
        f"Description: {data.get('description')}",
        f"Language: {data.get('language')}",
        f"Stars: {data.get('stargazers_count')}",
        f"Forks: {data.get('forks_count')}",
        f"Open issues: {data.get('open_issues_count')}",
        f"URL: {data.get('html_url')}",
    ]
    print("\n".join(lines))

def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest='cmd')
    a = sp.add_parser('list')
    a.add_argument('username')
    a.add_argument('--language')
    a.add_argument('--per_page', type=int, default=30)
    a.add_argument('--page', type=int, default=1)
    b = sp.add_parser('repo')
    b.add_argument('owner')
    b.add_argument('repo')
    args = p.parse_args()
    if args.cmd == 'list':
        list_repos(args.username, language=args.language, per_page=args.per_page, page=args.page)
    elif args.cmd == 'repo':
        repo_detail(args.owner, args.repo)
    else:
        p.print_help()

if __name__ == '__main__':
    main()