from __future__ import annotations

import time
from collections import defaultdict, deque


class FloodGuard:
    """In-memory sliding-window detector; state resets when the process restarts."""

    def __init__(self, limit: int, window: float) -> None:
        self.limit = limit
        self.window = window
        self.events: dict[tuple[int, int], deque[float]] = defaultdict(deque)

    def is_flood(self, chat_id: int, user_id: int, now: float | None = None) -> bool:
        timestamp = time.monotonic() if now is None else now
        queue = self.events[(chat_id, user_id)]
        cutoff = timestamp - self.window
        while queue and queue[0] <= cutoff:
            queue.popleft()
        queue.append(timestamp)
        return len(queue) > self.limit
