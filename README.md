# GitHub API Integration – Assignment

This project is a small API integration application built as part of the Assignment. It uses the GitHub public REST API to fetch user information, list repositories with filtering, and view detailed data for a single repository. The application provides both API endpoints and a simple frontend UI.

---

## Features

- Fetch data from multiple GitHub API endpoints  
- File-based caching system with TTL to reduce repeated API calls  
- Clean JSON API responses  
- Filtering support (e.g., filter repositories by language)  
- Detailed single-item view for repositories  
- Error handling for invalid responses, timeouts, and network issues  
- Simple HTML UI for viewing GitHub users and their repositories  
- CLI tool for quick terminal usage  
- Automatic redirect from `/` to `/ui` for easy access to the frontend  

---

## Endpoints Used

| Purpose                  | Endpoint                                             |
|-------------------------------------------------------------------------------- |
| Fetch user details       | `GET https://api.github.com/users/{username}`        |
| List user repositories   | `GET https://api.github.com/users/{username}/repos`  |
| Fetch detailed repo info | `GET https://api.github.com/repos/{owner}/{repo}`    |

---

## Local Setup Instructions

### 1. Clone or download the project
```
git clone <your-repo-link>
cd <project-folder>
```

### 2. Create and activate a virtual environment
Windows:
```
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. (Optional) Add GitHub API Token
Windows:
```
set GITHUB_TOKEN=your_token
```

Mac/Linux:
```
export GITHUB_TOKEN=your_token
```

### 5. Run the server
```
python app.py
```

Backend is available at:
```
http://127.0.0.1:5000
```

---

## API Endpoints

### 1. Get user info
```
GET /users/{username}
```

### 2. List repositories (with optional filter)
```
GET /users/{username}/repos
GET /users/{username}/repos?language=Python
```

### 3. Detailed repository view
```
GET /repos/{owner}/{repo}
```

---

## Frontend UI

A simple HTML interface is included:

```
http://127.0.0.1:5000/ui
```

The base URL `/` automatically redirects to `/ui`.

---

## Filters Implemented

| Filter     | Description                                                        |
|------------|--------------------------------------------------------------------|
| `language` | Displays repositories only from the specified programming language |
---

## Error Handling

The application covers:

- Network errors  
- Timeouts  
- Invalid or malformed API responses  
- Missing fields  
- GitHub rate limiting  

Errors return HTTP status codes such as:

- 502  
- 504  
- 404  

---

## Caching

Responses are cached in a local JSON file:

```
cache.json
```

Cache entries expire automatically after the configured TTL.

---

## Project Structure

```
app.py            - Flask API server
cache.py          - File-based cache utility
cli.py            - CLI tool for GitHub data
index.html        - Frontend UI
requirements.txt  - Dependencies
README.md         - Documentation
cache.json        - Auto-created cache file
```

---

## Assumptions

- Public GitHub API is used without authentication unless a token is added  
- Rate limits may apply without a token  
- Designed as a lightweight API integration demo  
- All data is returned exactly as provided by GitHub  

---

## Author

Harshal Mahajan  

