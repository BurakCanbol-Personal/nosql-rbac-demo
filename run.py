from flask import Flask, render_template
from app.routes.documents import documents_bp

app = Flask(__name__)
app.json.indent = 4  # Pretty-print JSON responses

@app.route("/")
def home():
    return "Home page of NOSQL-RBAC-demo Backend Project"

@app.route("/ui")
def ui():
    return render_template("index.html")

app.register_blueprint(documents_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)