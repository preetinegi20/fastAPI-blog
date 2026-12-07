from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


posts : list[dict] = [
    {
        "id": 1,
        "author": "Preeti",
        "title": "Getting Started with FastAPI",
        "content": "FastAPI is a modern, fast web framework for building APIs with Python.",
        "date_posted": "2026-11-29",
    },
    {
        "id": 2,
        "author": "negi",
        "title": "Why I Switched to uv",
        "content": "Using uv makes managing Python dependencies and virtual environments effortless.",
        "date_posted": "2026-11-28",
    },
]

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1>{posts[0]['title']}</h1>"


@app.get("/api/posts")
def get_posts():
    return posts
