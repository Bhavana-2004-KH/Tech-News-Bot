from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# Replace this with your real OpenRouter API key
OPENROUTER_API_KEY = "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"

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "mistralai/mixtral-8x7b-instruct",  # You can change to another OpenRouter-supported model if you like
        "messages": [
            {
                "role": "system",
                "content": "You are TechNewsBot — an AI assistant that provides the latest updates, news summaries, and insights from the world of technology. Focus on AI, gadgets, cybersecurity, software, startups, and innovations."
            },
            {"role": "user", "content": user_input}
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=data
    )

    if response.status_code == 200:
        reply = response.json()["choices"][0]["message"]["content"]
        return jsonify({"reply": reply})
    else:
        return jsonify({"reply": "Sorry, something went wrong while fetching tech news."})

if __name__ == "__main__":
    app.run(debug=True)
