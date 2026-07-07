from __future__ import annotations

import time
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class HttpResponse:
    url: str
    status: int
    headers: dict[str, str]
    body: bytes


class HttpClient:
    def __init__(self, user_agent: str, timeout_seconds: int = 20, min_delay_seconds: float = 10.0) -> None:
        self.user_agent = user_agent
        self.timeout_seconds = timeout_seconds
        self.min_delay_seconds = min_delay_seconds
        self._last_request_at: dict[str, float] = {}

    def fetch(self, url: str) -> HttpResponse:
        host = Request(url).host or ""
        previous = self._last_request_at.get(host)
        if previous is not None:
            elapsed = time.monotonic() - previous
            if elapsed < self.min_delay_seconds:
                time.sleep(self.min_delay_seconds - elapsed)
        self._last_request_at[host] = time.monotonic()

        request = Request(url, headers={"User-Agent": self.user_agent})
        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                return HttpResponse(
                    url=response.geturl(),
                    status=response.status,
                    headers=dict(response.headers.items()),
                    body=response.read(),
                )
        except HTTPError as error:
            return HttpResponse(
                url=url,
                status=error.code,
                headers=dict(error.headers.items()) if error.headers else {},
                body=error.read(),
            )
        except URLError as error:
            return HttpResponse(url=url, status=0, headers={}, body=str(error.reason).encode("utf-8"))
