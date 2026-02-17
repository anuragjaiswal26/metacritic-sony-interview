from flask import Flask, jsonify
from parser import fetch_top_ps4_games

app = Flask(__name__)

@app.route("/games", methods=["GET"])
def get_games():
    games = fetch_top_ps4_games()
    return jsonify(games)

@app.route("/games/<string:title>", methods=["GET"])
def get_game_by_title(title):
    games = fetch_top_ps4_games()
    
    # Simple search for the game title
    for game in games:
        if game["title"].lower() == title.lower():
            return jsonify(game)

    return jsonify({"error": "Game not found"}), 404

if __name__ == "__main__":
    print("Server starting on http://127.0.0.1:5001")
    app.run(debug=True, port=5001)