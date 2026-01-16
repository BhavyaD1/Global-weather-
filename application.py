from flask import Flask, render_template

application = Flask(__name__)

@application.route('/')
def home():
    # This tells Flask to look inside the 'templates' folder for index.html
    return render_template('index.html')

if __name__ == '__main__':
    application.run(port=8080)