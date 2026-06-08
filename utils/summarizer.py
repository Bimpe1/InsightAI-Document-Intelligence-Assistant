from collections import Counter
import re


def generate_summary(text, num_sentences=5):

    sentences = re.split(r'(?<=[.!?]) +', text)

    words = re.findall(r'\w+', text.lower())

    word_freq = Counter(words)

    sentence_scores = {}

    for sentence in sentences:

        score = 0

        for word in re.findall(r'\w+', sentence.lower()):
            score += word_freq[word]

        sentence_scores[sentence] = score

    summary_sentences = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:num_sentences]

    return " ".join(summary_sentences)