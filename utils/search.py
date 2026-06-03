from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def search_chunks(query, chunks):

    vectorizer = TfidfVectorizer()

    all_text = chunks + [query]

    tfidf_matrix = vectorizer.fit_transform(all_text)

    similarity_scores = cosine_similarity(
        tfidf_matrix[-1],
        tfidf_matrix[:-1]
    )

    best_match_index = similarity_scores.argmax()

    return chunks[best_match_index]