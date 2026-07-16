from models.summarizer import generate_summary
from models.gemini import ask_ai

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    article = request.form["article"]

    # Generate summary
    summary = generate_summary(article)

    # Get question from the form (if any)
    question = request.form.get("question", "").strip()

    # Default answer
    answer = ""

    # If user asked a question, generate an answer
    if question:
        answer = ask_ai(article, question)

    return render_template(
        "result.html",
        article=article,
        summary=summary,
        question=question,
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)