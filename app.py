from flask import Flask, render_template, request, send_file
from agent.researcher import fetch_research_papers
from agent.summarizer import summarize_text
from agent.dataset_extractor import extract_datasets

from agent.audio_generator import text_to_audio
from agent.trend_graph import generate_trend_graph

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")


# ✅ SEARCH ROUTE (Handles both GET & POST)
@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'GET':
        return render_template("index.html")

    topic = request.form.get('topic')
    papers = fetch_research_papers(topic)

    results = []
    for paper in papers:
        summary = summarize_text(paper['abstract'], topic)
        datasets = extract_datasets(paper['abstract'], topic)
        audio = text_to_audio(summary['intro'])  # Unique audio per paper

        results.append({
            "title": paper['title'],
            "link": paper['link'],
            "summary": summary,
            "datasets": ", ".join(datasets),
            "dataset_list": datasets,
            "audio": audio
        })

    # 📊 Generate research trend graph
    trend_graph = generate_trend_graph(topic)

    return render_template(
        "results.html",
        topic=topic,
        results=results,
        trend_graph=trend_graph
    )







if __name__ == "__main__":
    app.run(debug=True)
