from dotenv import load_dotenv
from flask import Flask
import os
from flask_cors import CORS

from llm import dream

load_dotenv()
app = Flask(__name__)
CORS(app)


@app.route('/dream')
def dream_handler():
    s = dream()
    return {"story": s}


if __name__ == "__main__":
    app.run(port=5000, debug=False)
