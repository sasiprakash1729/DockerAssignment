from flask import Flask
import os
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = int(os.getenv("REDIS_PORT", "6379"))
redis_password = os.getenv("REDIS_PASSWORD", "")
student_name = os.getenv("STUDENT_NAME", "Sasiprakash")

client = redis.Redis(
    host=redis_host,
    port=redis_port,
    password=redis_password if redis_password else None,
    decode_responses=True,
)

@app.route("/")
def index():
    visits = client.incr("page_visits")
    return (
        f"<h1>Visit Counter App</h1>"
        f"<p>Hello {student_name}! Total visits: <strong>{visits}</strong></p>"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
