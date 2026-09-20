from app.analyzer import analyze_text


def test_basic_text():
    result = analyze_text("Hello world.")

    assert result["characters"] == 12
    assert result["words"] == 2
    assert result["sentences"] == 1
    assert result["paragraphs"] == 1


def test_multiple_sentences():
    result = analyze_text("Hello! How are you? I am fine.")

    assert result["words"] == 7
    assert result["sentences"] == 3


def test_multiple_paragraphs():
    text = "Hello world.\n\nThis is another paragraph."

    result = analyze_text(text)

    assert result["paragraphs"] == 2
    assert result["sentences"] == 2


def test_empty_text():
    result = analyze_text("")

    assert result["characters"] == 0
    assert result["words"] == 0
    assert result["sentences"] == 0
    assert result["paragraphs"] == 0
    assert result["average_word_length"] == 0
    assert result["average_sentence_length"] == 0


def test_average_word_length():
    result = analyze_text("Hello world.")

    assert result["average_word_length"] == 5


def test_average_sentence_length():
    result = analyze_text("Hello world. This is great.")

    assert result["average_sentence_length"] == 2.5