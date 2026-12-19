import os
import socket
import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def get_conn():
    return psycopg.connect(
        host=os.environ.get("POSTGRES_HOST", "db"),
        port=int(os.environ.get("POSTGRES_PORT", "5432")),
        dbname=os.environ.get("POSTGRES_DB", "appdb"),
        user=os.environ.get("POSTGRES_USER", "appuser"),
        password=os.environ.get("POSTGRES_PASSWORD", "changeme"),
    )


@app.route("/health")
def health():
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
        return jsonify({"status": "healthy"}), 200
    except Exception as exc:
        return jsonify({"status": "unhealthy", "error": str(exc)}), 500


@app.route("/")
def index():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, created_at TIMESTAMPTZ DEFAULT NOW());"
            )
            cur.execute("INSERT INTO visits DEFAULT VALUES;")
            cur.execute("SELECT COUNT(*) FROM visits;")
            total = cur.fetchone()[0]
        conn.commit()

    return jsonify(
        {
            "status": "ok",
            "service": "docker-3tier-api",
            "total_visits": total,
            "hostname": socket.gethostname(),
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
