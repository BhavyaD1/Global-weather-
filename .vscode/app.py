from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello! This is the Foodie Bot Website.</h1><p>My pipeline built this!</p>"

if __name__ == '__main__':
    app.run(port=8080)