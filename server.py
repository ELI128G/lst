import os
from flask import Flask, render_template
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = "supersecret"
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def home():
    return render_template("index.html")

@socketio.on("message")
def handle_message(msg):
    print(f"Mesaj nou: {msg}")
    send(msg, broadcast=True)  # Trimite mesajul tuturor

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host="0.0.0.0", port=port)
