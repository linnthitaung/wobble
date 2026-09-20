import re


def analyze_text(text: str) -> dict:
    # Count characters
    characters = len(text)

    # Find words without punctuation
    words = re.findall(r"\b[\w'-]+\b", text)
    word_count = len(words)

    # Find sentences
    sentences = re.findall(r"[^.!?]+(?:[.!?]+|$)", text)
    sentences = [sentence for sentence in sentences if sentence.strip()]
    sentence_count = len(sentences)

    # Count paragraphs
    paragraphs = text.split("\n\n")
    paragraphs = [paragraph for paragraph in paragraphs if paragraph.strip()]
    paragraph_count = len(paragraphs)

    # Average word length
    if word_count > 0:
        total_letters = sum(len(word) for word in words)
        average_word_length = round(total_letters / word_count, 2)
    else:
        average_word_length = 0

    # Average sentence length
    if sentence_count > 0:
        average_sentence_length = round(
            word_count / sentence_count,
            2
        )
    else:
        average_sentence_length = 0

    return {
        "characters": characters,
        "words": word_count,
        "sentences": sentence_count,
        "paragraphs": paragraph_count,
        "average_word_length": average_word_length,
        "average_sentence_length": average_sentence_length,
    }