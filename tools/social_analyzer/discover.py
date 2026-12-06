"""Discovery: similar channels/tools, open-source projects (GitHub, GitLab, Hugging Face).

Only metadata is returned. Nothing found is installed or executed.
"""
from __future__ import annotations

import requests

import gemini_client as gc

TIMEOUT = 30


def github_repos(query: str, n: int = 10) -> list[dict]:
    r = requests.get(
        "https://api.github.com/search/repositories",
        params={"q": query, "sort": "stars", "order": "desc", "per_page": n},
        headers={"Accept": "application/vnd.github+json"},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return [
        {
            "source": "github", "name": x["full_name"], "url": x["html_url"],
            "stars": x["stargazers_count"], "language": x.get("language"),
            "license": (x.get("license") or {}).get("spdx_id"),
            "updated": (x.get("pushed_at") or "")[:10], "description": x.get("description") or "",
        }
        for x in r.json().get("items", [])
    ]


def gitlab_projects(query: str, n: int = 10) -> list[dict]:
    r = requests.get(
        "https://gitlab.com/api/v4/projects",
        params={"search": query, "order_by": "star_count", "sort": "desc", "per_page": n,
                "visibility": "public", "simple": "true"},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return [
        {
            "source": "gitlab", "name": x["path_with_namespace"], "url": x["web_url"],
            "stars": x.get("star_count"), "updated": (x.get("last_activity_at") or "")[:10],
            "description": x.get("description") or "",
        }
        for x in r.json()
    ]


def huggingface(query: str, kind: str = "models", n: int = 10) -> list[dict]:
    """kind: models | datasets | spaces"""
    r = requests.get(
        f"https://huggingface.co/api/{kind}",
        params={"search": query, "sort": "downloads", "direction": -1, "limit": n},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return [
        {
            "source": f"huggingface-{kind}", "name": x.get("id"),
            "url": f"https://huggingface.co/{kind}/{x.get('id')}",
            "downloads": x.get("downloads"), "likes": x.get("likes"),
            "updated": (x.get("lastModified") or "")[:10],
        }
        for x in r.json()
    ]


def open_source(query: str, n: int = 10) -> list[dict]:
    """Union of GitHub, GitLab and Hugging Face, each source failing alone."""
    out: list[dict] = []
    for fn in (lambda: github_repos(query, n), lambda: gitlab_projects(query, n),
               lambda: huggingface(query, "models", n), lambda: huggingface(query, "spaces", n)):
        try:
            out += fn()
        except requests.RequestException as exc:
            out.append({"source": "error", "name": str(exc)[:200]})
    return out


def similar_channels(channel: str, topic: str) -> dict:
    """Gemini + Google grounding: channels and tools covering the same topic."""
    prompt = (
        f"ابحث واعطني قنوات ومنصات وأدوات مشابهة لـ: {channel}. الموضوع: {topic}. "
        "رتب حسب الصلة. لكل واحدة: الاسم، الرابط، إيه اللي بيقدمه، ليه مشابهة. "
        "اعتمد على مصادر موجودة بس."
    )
    answer, sources = gc.web_search(prompt)
    return {"query": prompt, "answer": answer, "sources": sources}
