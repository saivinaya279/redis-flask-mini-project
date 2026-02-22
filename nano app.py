from flask import Flask, request, jsonify
import redis

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(host="localhost", port=6379, decode_responses=True)

# Create Profile
@app.route("/profiles", methods=["POST"])
def create_profile():
    data = request.json
    user_id = data["id"]

    r.hset(f"profile:{user_id}", mapping=data)
    return jsonify({"message": "Profile stored successfully"}), 201


# Get Profile
@app.route("/profiles/<user_id>", methods=["GET"])
def get_profile(user_id):
    profile = r.hgetall(f"profile:{user_id}")

    if not profile:
        return jsonify({"error": "Profile not found"}), 404

    return jsonify(profile)


if __name__ == "__main__":
    app.run(debug=True)