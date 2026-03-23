from flask import Flask, render_template, request
from database import init_db

app = Flask(__name__)
init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten_url():
    url = request.form['url']
    print("Received URL: ", url)
    return "URL received!"


if __name__ == '__main__':
    app.run(debug=True)