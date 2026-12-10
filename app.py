import os
from flask import Flask
import redis

app = Flask(__name__)

redis_host = os.environ.get("REDIS_HOST", "localhost")
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)


@app.route("/")
def index():
    count = r.incr("parcel_count")
    return f"Parcels processed: {count}"


@app.route("/health")
def health():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5007)

