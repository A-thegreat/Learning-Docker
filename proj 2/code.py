import os
import redis
from flask import Flask, jsonify, request

app = Flask(__name__)
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)


##Web applications use different HTTP methods when accessing URLs. You should familiarize yourself with the HTTP methods as you work with Flask. By default, a route only answers to GET requests. You can use the methods argument of the route() decorator to handle different HTTP methods.
@app.route('/notes', methods=['POST'])
def create_note():
    data = request.json
    id = cache.incr("note_counter")
    cache.set("note: " + str(id), json.dumps(data))
    title = data['title']
    import json
    cache.set(title, json.dumps(data))
    return jsonify({"message": "note created", "id": id}), 201

@app.route('/notes', methods=['GET'])
def get_note():
    note = cache.get("title")
    return jsonify({"title": note})

@app.route('/notes/<id>', methods=['GET'])
def get_one_note(id):
    note = cache.get("note:" + id)
    if note is None:
        return jsonify({"error": "not found"}), 404
    return jsonify({"note": note})

@app.route('/notes/<id>', methods=['DELETE'])
def delete_one_note(id):
    result = cache.delete("note:" + id)
    if result == 0:
        return jsonify({"error": "notfound"}), 404
    return jsonify({"note": note}), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)