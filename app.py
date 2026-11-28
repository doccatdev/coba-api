# import library flask
from flask import Flask, jsonify

app = Flask(__name__)

# buat dummy 5 sensor kelembapan
data_sensor = [
    {"id": 1, "kelembapan": 50},
    {"id": 2, "kelembapan": 70},
    {"id": 3, "kelembapan": 68},
    {"id": 4, "kelembapan": 72},
    {"id": 5, "kelembapan": 60},
]


# Endpoint API /sensor
@app.route("/sensor", methods=["GET"])
def get_sensor():
    return jsonify(data_sensor)


# run / debug di port 5000
if __name__ == "__main__":
    app.run(debug=True, port=5000)
