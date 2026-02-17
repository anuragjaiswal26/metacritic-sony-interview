# Metacritic PS4 Parser

A Flask-based web application that parses and serves top PlayStation 4 games data from Metacritic with their review scores.

## Project Overview

This project provides a REST API to fetch and search for top PS4 games with their Metacritic scores. It includes:
- A web server powered by Flask
- An HTML parser using BeautifulSoup to extract game data
- Unit tests to validate functionality

## Project Structure

### `app.py`
Flask web application that provides REST API endpoints to access PS4 games data. Routes requests to the parser module and returns JSON responses.

### `parser.py`
Contains the core parsing logic:
- `fetch_top_ps4_games()`: Reads an HTML file and extracts game data
- `parse_html(html)`: Parses HTML content using BeautifulSoup to extract game titles and scores from Metacritic HTML structure

The parser expects a `sample_page.html` file in the project directory containing Metacritic PS4 games data.

### `test-parser.py`
Unit tests validating the parser functionality including:
- Return type validation
- Data structure verification
- Game count and content checks

## Setup

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
source venv/bin/activate  # On macOS/Linux
venv\Scripts\activate     # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Required Files
- `sample_page.html`: Place your Metacritic PS4 games HTML page in the project root directory

## Running the Application

Start the Flask server:
```bash
python app.py
```

The server will start on `http://127.0.0.1:5001`

## API Endpoints

### Get All Games
**Request:**
```
GET /games
```

**Response:**
```json
[
  {"title": "Red Dead Redemption 2", "score": 97},
  {"title": "God of War", "score": 94},
  ...
]
```

### Get Specific Game by Title
**Request:**
```
GET /games/<game_title>
```

**Example:**
```
http://127.0.0.1:5001/games/Red%20Dead%20Redemption%202
```

**Response:**
```json
{"title": "Red Dead Redemption 2", "score": 97}
```

**Error Response (404):**
```json
{"error": "Game not found"}
```

## Running Tests

Run the test suite:
```bash
python -m pytest test-parser.py
```

Or run directly:
```bash
python test-parser.py
```

## Dependencies

- **Flask**: Web framework for building the REST API
- **BeautifulSoup4**: HTML parsing library
- **pytest**: Testing framework (optional, for running tests)
