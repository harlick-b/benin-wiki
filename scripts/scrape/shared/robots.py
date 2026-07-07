from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urlsplit, urlunsplit
from urllib.robotparser import RobotFileParser


@dataclass(frozen=True)
class RobotsDecision:
    allowed: bool
    robots_url: str
    status: str
    reason: str


def robots_url_for(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, "/robots.txt", "", ""))


def allowed_by_content(url: str, user_agent: str, robots_text: str, status_code: int) -> RobotsDecision:
    robots_url = robots_url_for(url)
    if status_code == 404:
        return RobotsDecision(True, robots_url, "missing", "robots.txt returned 404")
    if status_code >= 500 or status_code == 0:
        return RobotsDecision(False, robots_url, "unavailable", "robots.txt unavailable")
    if status_code >= 400:
        return RobotsDecision(False, robots_url, "blocked", f"robots.txt returned {status_code}")
    parser = RobotFileParser()
    parser.set_url(robots_url)
    parser.parse(robots_text.splitlines())
    allowed = parser.can_fetch(user_agent, url)
    return RobotsDecision(allowed, robots_url, "allowed" if allowed else "disallowed", "parsed robots.txt")
