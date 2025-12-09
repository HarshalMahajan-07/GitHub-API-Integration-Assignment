from flask import Flask, request, jsonify, abort, send_file, redirect
import requests
from cache import Cache
import time



app = Flask(__name__)
cache = Cache(project_dir="cache.json", ttl=300)


GITHUB_API = "https://api.github.com"

@app.route("/")
def home():
    return redirect("/ui")

@app.route("/ui")
def ui():
    return send_file("index.html")


def safe_get(url, params=None, timeout=6):
    try:
        r = requests.get(url, params=params, timeout=timeout, headers={"Accept":"application/vnd.github.v3+json"})
        r.raise_for_status()
        data = r.json()
        if data is None:
            raise ValueError("Empty JSON")
        return data
    except requests.exceptions.Timeout:
        abort(504, "Upstream request timed out")
    except requests.exceptions.HTTPError as e:
        status = getattr(e.response, 'status_code', 502)
        abort(status, f"Upstream HTTP error: {str(e)}")
    except Exception as e:
        abort(502, f"Upstream request failed: {str(e)}")

@app.route("/users/<username>")
def get_user(username):
    key = f"user:{username}"
    cached = cache.get(key)
    if cached:
        return jsonify(cached)
    data = safe_get(f"{GITHUB_API}/users/{username}")
    minimal = {
        "login": data.get("login"),
        "id": data.get("id"),
        "name": data.get("name"),
        "public_repos": data.get("public_repos"),
        "followers": data.get("followers"),
        "following": data.get("following"),
        "created_at": data.get("created_at"),
        "url": data.get("html_url")
    }
    cache.set(key, minimal)
    return jsonify(minimal)

@app.route("/users/<username>/repos")
def list_repos(username):
    language = request.args.get("language")
    per_page = request.args.get("per_page", 30, type=int)
    page = request.args.get("page", 1, type=int)
    key = f"repos:{username}:{language}:{per_page}:{page}"
    cached = cache.get(key)
    if cached:
        return jsonify(cached)
    params = {"per_page": per_page, "page": page, "type": "owner", "sort": "updated"}
    data = safe_get(f"{GITHUB_API}/users/{username}/repos", params=params)
    filtered = []
    for r in data:
        repo_lang = r.get("language")
        if language and repo_lang and repo_lang.lower() != language.lower():
            continue
        entry = {
            "id": r.get("id"),
            "name": r.get("name"),
            "full_name": r.get("full_name"),
            "description": r.get("description"),
            "language": repo_lang,
            "stargazers_count": r.get("stargazers_count"),
            "forks_count": r.get("forks_count"),
            "updated_at": r.get("updated_at"),
            "html_url": r.get("html_url")
        }
        filtered.append(entry)
    cache.set(key, filtered)
    return jsonify(filtered)

@app.route("/repos/<owner>/<repo>")
def repo_detail(owner, repo):
    key = f"repo:{owner}/{repo}"
    cached = cache.get(key)
    if cached:
        return jsonify(cached)
    data = safe_get(f"{GITHUB_API}/repos/{owner}/{repo}")
    minimal = {
        "id": data.get("id"),
        "name": data.get("name"),
        "full_name": data.get("full_name"),
        "owner": {"login": data.get("owner", {}).get("login"), "id": data.get("owner", {}).get("id")},
        "description": data.get("description"),
        "language": data.get("language"),
        "open_issues": data.get("open_issues_count"),
        "watchers": data.get("watchers_count"),
        "stargazers": data.get("stargazers_count"),
        "forks": data.get("forks_count"),
        "created_at": data.get("created_at"),
        "updated_at": data.get("updated_at"),
        "html_url": data.get("html_url")
    }
    cache.set(key, minimal)
    return jsonify(minimal)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)