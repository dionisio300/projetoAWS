# python -m venv venv
# venv/scripts/activate
# pip install flask
# pip install python-dotenv
from flask import *
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
