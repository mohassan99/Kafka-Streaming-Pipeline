# consumer_template.py

"""
Flask Consumer Server
---------------------
This service simulates a backend consumer that receives POST requests
and processes them with simulated CPU, memory, and time load.
"""

from flask import Flask, request, jsonify
import time  

app = Flask(__name__)

#Global list to simulate memory usage
load_list = []


#Define the /consume route
@app.route("/consume", methods=["POST"])
def consume():
    """
    This endpoint simulates a message consumer:
    - Accepts POST requests with JSON payload. 
      The JSON payload is of the format {"message": "load-i"}, where i is the message counter. 
      You may use this for logging purposes only.
    - Simulates CPU usage (e.g., looping or math operations).
    - Optionally simulates memory usage by appending to a global list.
    - Sleeps for a short time to simulate delay.
    """

    # Parse the incoming JSON data (used for logging only)
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    # Simulate CPU work
    _ = [x ** 2 for x in range(100000)]

    # Simulate memory pressure: the list is never cleared, so memory grows with traffic
    load_list.append("x" * 1_000_000)

    # Simulate a 100 ms processing delay
    time.sleep(0.1)

    return jsonify({"status": "consumed", "message": message}), 200

#Define the /health route
@app.route("/health", methods=["GET"])
def health():
    """
    Simple health check endpoint to confirm the service is alive.
    """
    return jsonify({"status": "UP"}), 200


#Run the Flask app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
