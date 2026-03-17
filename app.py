from flask import Flask, render_template, request, jsonify, Response, stream_with_context
import requests
import json

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"  # Change to any model you have pulled

conversation_history = []

def check_ollama():
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=3)
        return r.status_code == 200
    except:
        return False

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    global conversation_history

    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    if not check_ollama():
        return jsonify({"error": "ollama_offline"}), 503

    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    payload = {
        "model": MODEL_NAME,
        "messages": conversation_history,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        assistant_message = result["message"]["content"]

        conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        return jsonify({
            "response": assistant_message,
            "model": MODEL_NAME
        })

    except requests.exceptions.Timeout:
        conversation_history.pop()
        return jsonify({"error": "Request timed out. The model may still be loading."}), 504
    except Exception as e:
        conversation_history.pop()
        return jsonify({"error": str(e)}), 500

@app.route("/status")
def status():
    online = check_ollama()
    models = []
    if online:
        try:
            r = requests.get("http://localhost:11434/api/tags", timeout=3)
            data = r.json()
            models = [m["name"] for m in data.get("models", [])]
        except:
            pass
    return jsonify({"online": online, "models": models, "current_model": MODEL_NAME})

@app.route("/clear", methods=["POST"])
def clear():
    global conversation_history
    conversation_history = []
    return jsonify({"status": "cleared"})

if __name__ == "__main__":
    print("=" * 50)
    print("  NOVA Chatbot — Powered by Ollama (No API Key)")
    print("=" * 50)
    if check_ollama():
        print("  ✅ Ollama is running!")
    else:
        print("  ⚠️  Ollama not detected. Start it with: ollama serve")
    print("  🌐 Open: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True)