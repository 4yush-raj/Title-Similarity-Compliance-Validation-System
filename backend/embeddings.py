from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_similarity(new_title, existing_titles):
    new_emb = model.encode(new_title, convert_to_tensor=True)
    max_score = 0

    for t in existing_titles:
        emb = model.encode(t, convert_to_tensor=True)
        score = util.cos_sim(new_emb, emb).item()
        max_score = max(max_score, score)

    return max_score