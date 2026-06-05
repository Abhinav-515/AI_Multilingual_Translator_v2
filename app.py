from flask import Flask, request, jsonify, render_template
from database import initialize_database, save_translation
from translator import translate_text

# Create Flask app
app = Flask(__name__)

# Initialize database when app starts
initialize_database()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Translation API
@app.route("/translate", methods=["POST"])
def translate():

    data = request.get_json()

    text = data.get("text", "")

    if not text:
        return jsonify({"error": "No text provided"}), 400

    result = translate_text(text)

    # Save translation to database
    save_translation(
        text,
        result["source_language"],
        result["english"],
        result["hindi"],
        result["telugu"],
        result["odia"]
    )

    return jsonify(result)


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)