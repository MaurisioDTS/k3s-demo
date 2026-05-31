import os
import time
from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host="redis", port=6379)

name = os.getenv("NAME", "World")


def get_hits():
    retries = 5
    while retries > 0:
        try:
            return cache.incr("hits")
        except redis.exceptions.ConnectionError:
            time.sleep(0.5)
            retries -= 1
    return 0


@app.route("/")
def hello():
    hits = get_hits()
    return f"Hello {name}! I have been seen {hits} times.\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
