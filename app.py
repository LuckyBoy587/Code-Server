from flask import Flask, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

DIRECTORY = r"C:\Users\kowsh\PycharmProjects\ML EDA"

@app.route('/<filename>')
def serve_file(filename):
    if filename[-3:] != ".py":
        filename += ".py"
    for root, dirs, files in os.walk(DIRECTORY):
        dirs[:] = [d for d in dirs if d not in ['.venv', '.idea']]
        if filename in files:
            filepath = os.path.join(root, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                return content, {'Content-Type': 'text/plain'}
    return "File not found", 404

if __name__ == '__main__':
    app.run(debug=True, port=6969)