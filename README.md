🌐 AI Language Detector

A simple AI-powered Language Detection Web App and API built with Python, Flask, and langdetect.

The app detects the top 3 possible languages from any text and returns confidence scores with emoji flags.

It also includes a terminal client and a JSON API so other applications can use the language detector.

🚀 Features

✅ Detect language from user text
✅ Shows Top 3 possible languages
✅ Displays confidence percentage
✅ Emoji flags for visual identification
✅ Dark / Light theme toggle
✅ Copy detected language button
✅ Auto detect while typing
✅ API endpoint for developers
✅ Terminal client with rich table output

🧠 Example

Input:

Bonjour tout le monde

Output:

Language	Code	Confidence	Flag
French	fr	100%	🇫🇷
📂 Project Structure
language_detector_app
│
├── app.py
├── detect_language_terminal.py
│
├── templates
│   └── index.html
│
├── static
│
├── requirements.txt
└── README.md
⚙️ Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/language-detector.git
cd language-detector

Create virtual environment (optional but recommended):

python -m venv venv

Activate environment:

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt
▶️ Run the Web App

Start the Flask server:

python app.py

Open your browser:

http://127.0.0.1:5000

Paste any text to detect the language.

🔌 API Usage

Endpoint:

POST /api/detect

Example request:

POST http://127.0.0.1:5000/api/detect
Content-Type: application/json

Body:

{
"text": "Bonjour tout le monde"
}

Example response:

{
  "results": [
    {
      "language_code": "fr",
      "language_name": "French",
      "flag": "🇫🇷",
      "confidence": 100.0
    }
  ]
}
💻 Terminal Client

You can also detect languages directly from the terminal.

Run:

python detect_language_terminal.py

Example output:

Top Detected Languages

Language | Code | Confidence | Flag
French   | fr   | 100%       | 🇫🇷
📦 Requirements
Flask
langdetect
requests
rich

Example requirements.txt:

Flask
langdetect
requests
rich

Install with:

pip install -r requirements.txt
🌍 Deployment

You can deploy this project on:

• Render
• Railway
• Heroku
• PythonAnywhere
• VPS / Cloud server

Example production command:

gunicorn app:app
🛠 Built With
Python
Flask
langdetect
Rich (terminal UI)
📜 License

MIT License

👨‍💻 Author

Built by Bello Ibrahim

⭐ If you like this project, consider giving it a star on GitHub!

✅ After this, the next smart step is to also add:

.gitignore
requirements.txt
Render deployment config