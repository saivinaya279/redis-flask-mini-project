from flask import Flask, request, jsonify
import redis

app = Flask(__name__)
r = redis.Redis(host="localhost", port=6379, decode_responses=True)

# -------------------------------
# MINI PROJECT 1 — USER PROFILE
# -------------------------------

@app.route("/profiles", methods=["POST"])
def create_profile():
    data = request.json
    user_id = data["id"]
    r.hset(f"profile:{user_id}", mapping=data)
    return jsonify({"message": "Profile stored successfully"}), 201


@app.route("/profiles/<user_id>", methods=["GET"])
def get_profile(user_id):
    profile = r.hgetall(f"profile:{user_id}")
    if not profile:
        return jsonify({"error": "Profile not found"}), 404
    return jsonify(profile)


# -------------------------------
# MINI PROJECT 2 — KYC QUEUE
# -------------------------------

@app.route("/kyc/enqueue", methods=["POST"])
def enqueue_kyc():
    data = request.json
    r.lpush("kyc:queue", data["id"])
    return jsonify({"message": "KYC added to queue"})


@app.route("/kyc/next", methods=["POST"])
def next_kyc():
    kyc_id = r.rpop("kyc:queue")
    if not kyc_id:
        return jsonify({"message": "Queue empty"})
    return jsonify({"next_kyc": kyc_id})


# -------------------------------
# MINI PROJECT 3 — LEADERBOARD
# -------------------------------

@app.route("/leaderboard/<user>/score", methods=["POST"])
def update_score(user):
    score = int(request.json["score"])
    r.zadd("leaderboard:coding", {user: score})
    return jsonify({"message": "Score updated"})


@app.route("/leaderboard/top10", methods=["GET"])
def top10():
    leaders = r.zrevrange("leaderboard:coding", 0, 9, withscores=True)
    return jsonify(leaders)


print("🚀 Redis API Server Running...")
app.run(debug=True)