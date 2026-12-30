from prometheus_client import Counter, Gauge, Histogram, make_asgi_app
import time

HTTP_REQUESTS_TOTAL = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method", "route", "status_code"],
)

HTTP_REQUEST_DURATION_SECONDS = Histogram(
    "http_request_duration_seconds",
    "HTTP request processing duration in seconds",
    ["method", "route"],
)

HTTP_REQUESTS_IN_PROGRESS = Gauge(
    "http_requests_in_progress",
    "Number of HTTP requests currently being processed",
    ["method"],
)

metrics_app = make_asgi_app()

class PrometheusMetricsMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["path"].startswith("/metrics"):
            await self.app(scope, receive, send)
            return

        method = scope["method"]
        status_code = "500"
        start_time = time.perf_counter()

        HTTP_REQUESTS_IN_PROGRESS.labels(method=method).inc()

        async def send_wrapper(message):
            nonlocal status_code

            if message["type"] == "http.response.start":
                status_code = str(message["status"])

            await send(message)

        try:
            await self.app(scope, receive, send_wrapper)
        finally:
            duration = time.perf_counter() - start_time

            route = scope.get("route")
            route_name = getattr(route, "path", "unmatched")

            HTTP_REQUESTS_TOTAL.labels(
                method=method,
                route=route_name,
                status_code=status_code,
            ).inc()

            HTTP_REQUEST_DURATION_SECONDS.labels(
                method=method,
                route=route_name,
            ).observe(duration)

            HTTP_REQUESTS_IN_PROGRESS.labels(method=method).dec()