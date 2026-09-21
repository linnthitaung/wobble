# Wobble

> Small, focused APIs for developers.

[![Live API](https://img.shields.io/badge/Live%20API-Online-brightgreen)](https://wobble-f6ny.onrender.com/)
[![Docs](https://img.shields.io/badge/API-Docs-blue)](https://wobble-f6ny.onrender.com/docs)

Wobble is part of the **Pocket Series**, a collection of open-sourced lightweight developer tools. Each project is designed to make a common task a little simpler.

Every Pocket project focuses on doing one thing well, with a simple API, clear documentation, and an emphasis on being easy to use, understand, and build with.


## Live API

🌐 **API:** https://wobble-f6ny.onrender.com/

📖 **Interactive Docs:** https://wobble-f6ny.onrender.com/docs

> The free hosted instance may take a little longer to respond after a period of inactivity.

## 🐛 Wobble — Text Analysis API

Wobble analyzes text and returns useful writing statistics through a simple REST API.

### Current Features

* Character count
* Word count
* Sentence count
* Paragraph count
* Average word length
* Average sentence length

### Example

**Request**

```http
POST /analyze
Content-Type: application/json
```

```json
{
  "text": "Hello world. This is Wobble."
}
```

**Response**

```json
{
  "characters": 29,
  "words": 5,
  "sentences": 2,
  "paragraphs": 1,
  "average_word_length": 4.6,
  "average_sentence_length": 2.5
}
```

## Getting Started

### Requirements

* Python 3.10+
* pip

### Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/YOUR_USERNAME/wobble.git
cd wobble

python -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Run the API

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

Run the test suite with:

```bash
pytest
```

## Project Structure

```text
wobble/
├── app/
│   ├── main.py          # API endpoints
│   ├── models.py        # Request and response models
│   └── analyzer.py      # Text analysis logic
│
├── tests/
│   └── test_analyzer.py # Test suite
│
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── requirements.txt
```

## Roadmap

Wobble is currently in early development.

Planned improvements include:

* More robust text parsing
* Vocabulary and lexical statistics
* Repeated-word analysis
* Readability scores
* Text comparison
* Expanded API documentation
* Docker support
* Public deployment
* Additional tools in the Wobble family

## Philosophy

Wobble is built around a simple idea:

**Useful tools don't need to be complicated.**

As part of the Pocket Series, Wobble aims to stay focused, lightweight, and approachable while being practical enough for real-world use.

Every feature should have a purpose, and every part of the API should be easy to understand and use.

## License

Wobble is open source and available under the [MIT License](LICENSE).