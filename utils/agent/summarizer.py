import random
import re

def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()

def expand_text(base, topic):
    expansions = [
        f"This research contributes to the evolving landscape of {topic} by exploring innovative frameworks and system designs.",
        f"Several experiments demonstrate how data-driven approaches can improve performance in {topic} related tasks.",
        f"The findings highlight the importance of scalability, robustness, and interpretability in {topic} systems.",
        f"Comparative evaluations reveal significant improvements over traditional techniques used in {topic}.",
        f"Future research may focus on optimization, ethical considerations, and real-world deployment of {topic} technologies."
    ]
    return base + " " + " ".join(random.sample(expansions, 3))

def summarize_text(abstract, topic):
    abstract = clean_text(abstract)

    if len(abstract) < 100:
        abstract = f"This study investigates {topic} using modern computational and analytical approaches. It highlights challenges, methodologies, and potential impacts."

    sentences = abstract.split('.')
    intro = expand_text(sentences[0], topic)
    methodology = expand_text(sentences[1] if len(sentences) > 1 else sentences[0], topic)
    conclusion = expand_text(sentences[2] if len(sentences) > 2 else sentences[-1], topic)

    return {
        "intro": intro,
        "methodology": methodology,
        "conclusion": conclusion
    }
