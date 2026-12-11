
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to DeploySphere!</h1>
    <p>My first DevOps CI/CD project.</p>
    <p>Application is running successfully.</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "application": "DeploySphere",
        "status": "Healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
