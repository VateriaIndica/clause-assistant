# answer_engine.py: searches first, then answers using only what it found.
import re
from search_engine import client, MODEL, search

def answer(question):
    """Answer from the clauses only, and check the citations are real."""
    hits = search(question, top=4)
    sources = "\n\n".join(f"[{h['id']}] {h['title']}: {h['text']}" for h in hits)
    reply = client.models.generate_content(
        model=MODEL,
        contents="Answer the question using ONLY the sources. Put the clause number in "
                 "square brackets after each fact, like [52.249-4]. If the sources do not "
                 "answer it, reply exactly: I don't know from these clauses.\n\n"
                 f"SOURCES\n{sources}\n\nQUESTION\n{question}",
    )
    text = reply.text or ""
    cited = set(re.findall(r"\[(\d+\.\d+-\d+)\]", text))
    invented = cited - {h["id"] for h in hits}
    return {"text": text, "hits": hits, "cited": sorted(cited), "invented": sorted(invented)}
