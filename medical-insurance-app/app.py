# Entry point for the Medical Insurance App
from flask import Flask, render_template
from config import Config
from model import load_model, predict
from utils.validators import validate_input
from utils.pii_guard import mask_pii

app = Flask(__name__, instance_relative_config=True)
app.config.from_object(Config)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Placeholder for main logic
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
