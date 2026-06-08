from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def search_chunks(query, chunk_records, top_k=3):

    chunk_texts = [record["content"] for record in chunk_records]

    vectorizer = TfidfVectorizer()

    all_text = chunk_texts + [query]

    tfidf_matrix = vectorizer.fit_transform(all_text)

    similarity_scores = cosine_similarity(
        tfidf_matrix[-1],
        tfidf_matrix[:-1]
    )[0]

    top_indices = np.argsort(similarity_scores)[-top_k:][::-1]

    results = []

    for idx in top_indices:
        results.append(chunk_records[idx])

    return results