# Wobble

> Small, focused APIs for developers.

Wobble is a collection of lightweight developer tools designed to make common tasks simpler.

Each Wobble project focuses on doing one thing well, with a simple API, clear documentation, and an emphasis on being easy to use and understand.

## 🐛 Wobble — Text Analysis API

The first tool in the Wobble family.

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

Each project aims to stay focused, lightweight, and approachable while still being practical enough to use in real applications.

## License

Wobble is open source and available under the [MIT License](LICENSE).