from collections import defaultdict, deque
from threading import Lock
from time import monotonic

from fastapi import HTTPException, Request, status


class InMemoryRateLimiter:
    """Small local-development limiter; use a shared backend before multi-worker deployment."""

    def __init__(self) -> None:
        self._requests: dict[str, deque[float]] = defaultdict(deque)
        self._lock = Lock()

    def check(self, key: str, *, limit: int, window_seconds: int) -> None:
        now = monotonic()
        with self._lock:
            requests = self._requests[key]
            while requests and requests[0] <= now - window_seconds:
                requests.popleft()
            if len(requests) >= limit:
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Too many requests. Please try again later.",
                    headers={"Retry-After": str(window_seconds)},
                )
            requests.append(now)

    def clear(self) -> None:
        with self._lock:
            self._requests.clear()


auth_rate_limiter = InMemoryRateLimiter()


def rate_limit(limit: int, window_seconds: int):
    def dependency(request: Request) -> None:
        client_host = request.client.host if request.client else "unknown"
        auth_rate_limiter.check(
            f"{request.url.path}:{client_host}", limit=limit, window_seconds=window_seconds
        )

    return dependency
