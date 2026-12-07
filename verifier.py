"""Vérifie que tout tourne avant de coder : python verifier.py (tout doit être ✅)."""
import requests


def verifier(nom: str, test) -> None:
    try:
        print(f"✅ {nom} : {test()}")
    except Exception as erreur:
        print(f"❌ {nom} : pas prêt ({type(erreur).__name__}). Le modèle se télécharge peut-être encore :"
              " regardez le terminal de docker compose, puis relancez ce script.")


def qdrant() -> str:
    requests.get("http://localhost:6333", timeout=5).raise_for_status()
    requests.get("http://localhost:6333/dashboard", timeout=5).raise_for_status()
    return "OK, interface sur http://localhost:6333/dashboard"


def embedding() -> str:
    r = requests.post("http://localhost:8101/v1/embeddings", json={"input": ["test"]}, timeout=120)
    r.raise_for_status()
    return f"vecteur de {len(r.json()['data'][0]['embedding'])} nombres"


def reranker() -> str:
    r = requests.post("http://localhost:8102/v1/rerank", timeout=120, json={
        "query": "Quelle est la capitale de la France ?",
        "documents": ["Paris est la capitale de la France.", "Le chat dort sur le canapé."],
    })
    r.raise_for_status()
    scores = {x["index"]: round(x["relevance_score"], 3) for x in r.json()["results"]}
    return f"bonne phrase {scores[0]}, mauvaise phrase {scores[1]}"


def llm() -> str:
    r = requests.post("http://localhost:8103/v1/chat/completions", timeout=300, json={
        "messages": [{"role": "user", "content": "Dis bonjour en trois mots."}], "max_tokens": 300,
    })
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()[:80]


verifier("Qdrant", qdrant)
verifier("Embedding", embedding)
verifier("Reranker", reranker)
verifier("LLM", llm)
