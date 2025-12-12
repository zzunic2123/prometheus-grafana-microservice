from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Metrics
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total Request Count",
    ["method", "endpoint"]
)

LATENCY = Histogram(
    "app_request_latency_seconds",
    "Request latency in seconds",
    ["endpoint"]
)


@app.route("/")
def index():
    REQUEST_COUNT.labels(method="GET", endpoint="/").inc()
    with LATENCY.labels(endpoint="/").time():
        return "Hello"


@app.route("/health")
def health():
    REQUEST_COUNT.labels(method="GET", endpoint="/health").inc()
    with LATENCY.labels(endpoint="/health").time():
        return jsonify({"status": "ok"})


@app.route("/metrics")
def metrics():
    # Expose Prometheus metrics
    data = generate_latest()
    return data, 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    # Run local dev server
    app.run(host="0.0.0.0", port=5000, debug=True)
