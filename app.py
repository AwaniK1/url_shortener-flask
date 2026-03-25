from flask import Flask, render_template, request
from database import init_db
import random
import string

#create a Flask application
app = Flask(__name__)
#initialize the database
init_db()

def generate_short_code():
    characters = string.ascii_letters + string.digits
    shortened_code = ''
    for i in range(6):
        shortened_code = shortened_code + random.choice(characters)
    return shortened_code

#define a route for the home page
@app.route('/', methods=['GET', 'POST'])
def home():
    
    if request.method == 'POST':
        original_url = request.form['url']
        short_code = generate_short_code()
        print("Original URL: ", original_url)
        print("Short Code: ", short_code)

        return render_template('index.html', shorten_url=short_code)
    return render_template('index.html')


@app.route('/shorten', methods=['POST'])
def shorten_url():
    url = request.form['url']
    print("Received URL: ", url)
    return "URL received!"

#run the application
if __name__ == '__main__':
    app.run(debug=True)


