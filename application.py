from flask import Flask

# AWS requires the variable to be named 'application'
application = Flask(__name__)

@application.route('/')
def home():
    return "<h1>Hello! This is the Foodie Bot Website running on AWS Beanstalk!</h1>"

if __name__ == '__main__':
    # This allows you to run it locally, but AWS uses the 'application' object directly
    application.run(port=8080)