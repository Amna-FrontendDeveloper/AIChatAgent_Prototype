import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
from flask import Flask, render_template, request
import requests

app = Flask(__name__)
chat_history = []

# 🔑 Replace YOUR_API_KEY_HERE with your real API key (keep it secret!)
API_KEY = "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"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

@app.route("/")
def home():
    return render_template("index.html", chat_history=chat_history)
#Input text API ko send hota hai?
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.form["message"]
    print("User typed:", user_message)

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
#API ko send kahan ho raha hai?
    data = {
        "model": "gpt-oss-120b",
        "messages": [{"role": "user", "content": user_message}]
    }
#API JSON response return karti hai?
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        result = response.json()

        print("Full API response:", result)  # Debug line to see API output

        # Safely extract AI reply
        #JSON parse karke AI reply extract hota hai?
        if "choices" in result and len(result["choices"]) > 0:
            ai_reply = result["choices"][0]["message"]["content"]
        else:
            # If API returns error or missing data
            ai_reply = result.get("error", {}).get("message", "Sorry, no response from AI.")

    except Exception as e:
        print("Error:", e)
        ai_reply = "Error connecting to AI API."

    # Update chat history
    #Reply interface me readable format me show hota hai?
    chat_history.append({"user": user_message})
    chat_history.append({"ai": ai_reply})

    return render_template("index.html", chat_history=chat_history)


if __name__ == "__main__":
    app.run(debug=True)