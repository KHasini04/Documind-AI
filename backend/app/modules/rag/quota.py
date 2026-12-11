"""Token-aware rate limiting, dynamic batching, and quota accounting for Gemini embeddings.

Process-local quota tracking limitations:
- Operates in-memory per Python process. In single-worker or sequential background workers,
  it provides authoritative protection. In multi-process distributed environments, a shared
  coordinator (such as Redis or database locks) would be required to aggregate cross-process consumption.
"""

from collections import deque
from collections.abc import Callable, Sequence
import math
import threading
import time
from typing import Any

from app.core.config import Settings, get_settings
from app.modules.rag.providers import EmbeddingProviderError


class DailyQuotaExhaustedError(EmbeddingProviderError):
    """Raised when the daily request limit (RPD) has been reached to prevent endless retries."""

    def __init__(self, count: int, limit: int) -> None:
        super().__init__("rate_limited")
        self.count = count
        self.limit = limit
        self.message = f"Daily embedding quota exhausted ({count}/{limit} requests). Halting execution."


def estimate_tokens(text: str) -> int:
    """Conservative token upper-bound for formatted embedding inputs."""
    if not text:
        return 0
    utf8_bytes = len(text.encode("utf-8"))
    words = len(text.split())
    byte_tokens = (utf8_bytes + 2) // 3
    char_tokens = (len(text) + 2) // 3
    return max(words, byte_tokens, char_tokens) + 4


def batch_by_tokens(
    inputs: Sequence[str],
    max_batch_size: int,
    max_batch_tokens: int,
) -> list[list[str]]:
    """Partition inputs into dynamic batches respecting both count and token limits."""
    batches: list[list[str]] = []
    current_batch: list[str] = []
    current_tokens = 0

    for text in inputs:
        cost = estimate_tokens(text)
        if current_batch and (
            len(current_batch) >= max_batch_size
            or current_tokens + cost > max_batch_tokens
        ):
            batches.append(current_batch)
            current_batch = []
            current_tokens = 0

        current_batch.append(text)
        current_tokens += cost

    if current_batch:
        batches.append(current_batch)
    return batches


class EmbeddingQuotaTracker:
    """Thread-safe, rolling-window tracker for embedding RPM, TPM, and RPD."""

    def __init__(
        self,
        settings: Settings | None = None,
        *,
        clock: Callable[[], float] = time.time,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._settings = settings or get_settings()
        self._clock = clock
        self._sleep = sleep
        self._lock = threading.Lock()

        # Rolling window storage: (timestamp, tokens)
        self._minute_window: deque[tuple[float, int]] = deque()
        self._day_window: deque[float] = deque()

    @property
    def max_rpm(self) -> int:
        return getattr(self._settings, "embedding_max_rpm", 80)

    @property
    def max_tpm(self) -> int:
        return getattr(self._settings, "embedding_max_tpm", 24000)

    @property
    def max_rpd(self) -> int:
        return getattr(self._settings, "embedding_max_rpd", 900)

    @property
    def max_batch_tokens(self) -> int:
        return getattr(self._settings, "embedding_max_batch_tokens", 6000)

    def _prune(self, now: float) -> None:
        tpm_window = getattr(self._settings, "embedding_tpm_window_seconds", 60.0)
        rpd_window = getattr(self._settings, "embedding_rpd_window_seconds", 86400.0)

        while self._minute_window and now - self._minute_window[0][0] >= tpm_window:
            self._minute_window.popleft()

        while self._day_window and now - self._day_window[0] >= rpd_window:
            self._day_window.popleft()

    def get_status(self) -> dict[str, int]:
        with self._lock:
            now = self._clock()
            self._prune(now)
            rpm = len(self._minute_window)
            tpm = sum(tokens for _, tokens in self._minute_window)
            rpd = len(self._day_window)
            return {
                "rpm": rpm,
                "max_rpm": self.max_rpm,
                "tpm": tpm,
                "max_tpm": self.max_tpm,
                "rpd": rpd,
                "max_rpd": self.max_rpd,
            }

    def acquire(self, token_cost: int) -> float:
        """Paces and acquires budget for a request of token_cost tokens.

        Returns the duration slept (if any). Raises DailyQuotaExhaustedError if RPD is exceeded.
        """
        with self._lock:
            total_slept = 0.0
            tpm_window = getattr(self._settings, "embedding_tpm_window_seconds", 60.0)

            while True:
                now = self._clock()
                self._prune(now)

                # Check daily quota
                if len(self._day_window) >= self.max_rpd:
                    raise DailyQuotaExhaustedError(len(self._day_window), self.max_rpd)

                current_rpm = len(self._minute_window)
                current_tpm = sum(t for _, t in self._minute_window)

                rpm_exceeded = current_rpm + 1 > self.max_rpm
                tpm_exceeded = current_tpm + token_cost > self.max_tpm

                if not rpm_exceeded and not tpm_exceeded:
                    # Budget granted
                    self._minute_window.append((now, token_cost))
                    self._day_window.append(now)
                    return total_slept

                # Calculate required sleep until oldest request ages out
                if self._minute_window:
                    oldest_ts = self._minute_window[0][0]
                    delay = max(0.01, (oldest_ts + tpm_window) - now + 0.01)
                else:
                    delay = 0.1

                self._sleep(delay)
                total_slept += delay


_SHARED_TRACKER: EmbeddingQuotaTracker | None = None
_TRACKER_LOCK = threading.Lock()


def get_shared_quota_tracker(settings: Settings | None = None) -> EmbeddingQuotaTracker:
    global _SHARED_TRACKER
    with _TRACKER_LOCK:
        if _SHARED_TRACKER is None:
            _SHARED_TRACKER = EmbeddingQuotaTracker(settings)
        return _SHARED_TRACKER


def reset_shared_quota_tracker(tracker: EmbeddingQuotaTracker | None = None) -> None:
    global _SHARED_TRACKER
    with _TRACKER_LOCK:
        _SHARED_TRACKER = tracker
