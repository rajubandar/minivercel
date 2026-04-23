from flask import Flask, request, jsonify, render_template
import os
import subprocess
import uuid

app = Flask(__name__)

BASE_DIR = "repos"
os.makedirs(BASE_DIR, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    repo_url = data.get("repo")

    if not repo_url:
        return jsonify({"error": "No repo provided"}), 400

    try:
        # -------- Step 1: create unique folder --------
        project_id = str(uuid.uuid4())[:8]
        project_path = os.path.join(BASE_DIR, project_id)

        # -------- Step 2: clone repo --------
        subprocess.run(
            ["git", "clone", repo_url, project_path],
            check=True
        )

        return jsonify({
            "status": "success",
            "message": f"Cloned into {project_path}",
            "project_id": project_id
        })

    except subprocess.CalledProcessError:
        return jsonify({
            "status": "error",
            "error": "Failed to clone repo"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)