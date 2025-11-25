# Content Generation Service with Caching

This project provides a simple Flask API for generating content based on a user-provided topic. A key feature of this service is the implementation of a caching layer using SQLite and Flask-SQLAlchemy to store generated responses and avoid redundant calls to the external AI model (OpenAI).

# 🚀 Getting Started

# Prerequisites

- Python 3.x
- Your OpenAI API Key

# Installation

1. Clone the repository:
   git clone [https://github.com/EmeryPA-Code/mynx-public]
   cd mynx-public

2. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate # On macOS/Linux

3. Install dependencies:
   pip install -r requirements.txt

4. Set Environment Variables: Create a .env file in the project root (mynx-public/) and add your OpenAI API Key:
   OPENAI_API_KEY=your_secret_key_here

# 🛠️ Usage

1. Initialize the Database
   The application uses an SQLite database (cache.db) for caching. Run the setup script to create the necessary table (cache_entry):
   python setup_db.py

2. Run the Application Server
   Start the Flask application. The server will run on http://127.0.0.1:5001/:
   python -m src.app

3. Test the API with curl
   Open a new terminal window and run the following command to test the content generation:
   curl -X POST -H "Content-Type: application/json" -d '{"topic": "Content strategies for TikTok in 2026"}' http://127.0.0.1:5001/generate

# 🧠 Caching Mechanism

The core logic resides in the /generate endpoint, which uses a database lookup strategy to optimize performance and control costs:

- Cache Miss (First Request)
  When a unique topic is received for the first time:

1. The system queries the cache_entry table.
2. No match is found.
3. The service calls the OpenAI API to generate content.
4. The generated content is saved to the cache.db.
5. The response is returned with the key "source": "openai".

- Cache Hit (Subsequent Requests)
  When the exact same topic is received again:

1. The system queries the cache_entry table.
2. A match is found.
3. The service skips the OpenAI API call entirely.
4. The stored content is returned directly from the database.
5. The response is returned with the key "source": "cache".
