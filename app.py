from flask import Flask, render_template, request
from models.summarizer import generate_summary

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/analyze", methods=["POST"])
def analyze():
    article = request.form["article"]
    summary = generate_summary(article)
    return render_template(
        "result.html",
        article=article,
        summary=summary
    )
if __name__ == "__main__":
    app.run(debug=True)
    
    
