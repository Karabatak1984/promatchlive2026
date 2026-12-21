import os
import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")
BASE = "https://v3.football.api-sports.io"

def api_get(endpoint, params):
    key = os.environ.get("APIFOOTBALL_KEY")
    if not key:
        return None, ({"error": "API anahtarı tanımlanmamış."}, 503)

    r = requests.get(
        f"{BASE}/{endpoint}",
        headers={"x-apisports-key": key},
        params=params,
        timeout=25
    )
    return r.json(), None

@app.get("/")
def index():
    return send_from_directory("static", "index.html")

@app.get("/api/fixtures")
def fixtures():
    date = request.args.get("date")
    if not date:
        return jsonify(error="Tarih gerekli."), 400

    data, err = api_get("fixtures", {"date": date})
    if err:
        return jsonify(err[0]), err[1]
    return jsonify(data)

@app.get("/api/fixture/<int:fixture_id>")
def fixture(fixture_id):
    data, err = api_get("fixtures", {"id": fixture_id})
    if err:
        return jsonify(err[0]), err[1]
    rows = data.get("response", [])
    if not rows:
        return jsonify(error="Maç bulunamadı."), 404
    return jsonify(rows[0])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
