import time
from collections import defaultdict, deque

from fastapi import HTTPException, Request, status
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import get_settings


class InMemoryRateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.bucket = defaultdict(deque)
        self.limit = get_settings().rate_limit_per_minute

    async def dispatch(self, request: Request, call_next):
        now = time.time()
        client = request.client.host if request.client else "unknown"
        key = f"{client}:{request.url.path}"
        queue = self.bucket[key]

        while queue and now - queue[0] > 60:
            queue.popleft()

        if len(queue) >= self.limit:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded",
            )

        queue.append(now)
        return await call_next(request)
