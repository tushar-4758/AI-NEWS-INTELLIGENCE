from transformers import pipeline

# Summarization model
summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

# Question Answering model
qa_pipeline = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)


def generate_summary(article):
    article = article.strip()

    if len(article) < 100:
        return "Article is too short to summarize."

    # Limit article length
    words = article.split()
    article = " ".join(words[:900])

    summary = summarizer(
        article,
        max_length=150,
        min_length=50,
        do_sample=False,
        truncation=True
    )

    return summary[0]["summary_text"]


def ask_question(context, question):
    try:
        result = qa_pipeline(
            question=question,
            context=context
        )

        return result["answer"]

    except Exception as e:
        return f"Unable to answer the question. ({e})"