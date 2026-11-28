import time
import random
from flask import Flask, request, jsonify
from prometheus_client import Counter, Histogram, CONTENT_TYPE_LATEST, generate_latest

app = Flask(__name__)

HTTP_REQUESTS_TOTAL = Counter(
    "http_requests_total",
    "Total number of HTTP requests handled by the service",
    labelnames=("method", "status_code"),
)

HTTP_REQUEST_DURATION_SECONDS = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency in seconds",
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, float("inf")),
)


@app.before_request
def start_timer():
    request.start_time = time.time()


@app.after_request
def record_metrics(response):
    latency = time.time() - request.start_time
    HTTP_REQUESTS_TOTAL.labels(method=request.method, status_code=str(response.status_code)).inc()
    HTTP_REQUEST_DURATION_SECONDS.observe(latency)
    return response


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


@app.route('/')
def home():
    return jsonify({"status": "success", "message": "Welcome to the Order Service API!"})


@app.route('/api/checkout', methods=['POST'])
def checkout():
    # Simulate processing an order
    time.sleep(random.uniform(0.01, 0.1)) # Baseline latency [cite: 103]
    return jsonify({"status": "order_created", "order_id": random.randint(1000, 9999)})


@app.route('/api/simulate-traffic')
def simulate_traffic():
    """
    A helper endpoint that students can hit to generate irregular metrics.
    Simulates random background issues: latency spikes and internal errors. [cite: 8, 104]
    """
    roll = random.random()
    
    if roll < 0.15:
        # 15% chance of a severe database delay simulation
        time.sleep(random.uniform(0.6, 1.5))
        return jsonify({"status": "error", "error": "Database timeout"}), 500
    elif roll < 0.35:
        # 20% chance of a minor application slowdown
        time.sleep(random.uniform(0.2, 0.5))
        return jsonify({"status": "success", "message": "Processed with slight delay"})
    
    # Standard fast path
    time.sleep(random.uniform(0.005, 0.05))
    return jsonify({"status": "success", "message": "Fast response"})


if __name__ == '__main__':
    # Run on port 8080 as expected by standard Prometheus targets [cite: 60]
    app.run(host='0.0.0.0', port=8080)