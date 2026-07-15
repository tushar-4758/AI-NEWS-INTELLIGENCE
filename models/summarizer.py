from transformers import pipeline

summarizer = pipeline(
    "summarization",
   model="sshleifer/distilbart-cnn-12-6"
)

def generate_summary(article):

    article = article.strip()

    if len(article) < 100:
        return "Article is too short to summarize."

    # Limit article length (approx. 900 words)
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