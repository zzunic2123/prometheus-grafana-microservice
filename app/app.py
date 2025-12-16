from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import random

app = Flask(__name__)

# Metrics
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total Request Count",
    ["method", "endpoint", "status"]
)

ERROR_COUNT = Counter(
    "app_errors_total",
    "Total number of error responses",
    ["endpoint"]
)

LATENCY = Histogram(
    "app_request_latency_seconds",
    "Request latency in seconds",
    ["endpoint"]
)


@app.route("/")
def index():
    with LATENCY.labels(endpoint="/").time():
        REQUEST_COUNT.labels(method="GET", endpoint="/", status="200").inc()
        return "Hello"


@app.route("/health")
def health():
    with LATENCY.labels(endpoint="/health").time():
        REQUEST_COUNT.labels(method="GET", endpoint="/health", status="200").inc()
        return jsonify({"status": "ok"})


@app.route("/error")
def error():
    with LATENCY.labels(endpoint="/error").time():
        if random.random() < 0.1:
            REQUEST_COUNT.labels(method="GET", endpoint="/error", status="500").inc()
            ERROR_COUNT.labels(endpoint="/error").inc()
            return jsonify({"error": "simulated failure"}), 500

        REQUEST_COUNT.labels(method="GET", endpoint="/error", status="200").inc()
        return jsonify({"status": "success"})


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
