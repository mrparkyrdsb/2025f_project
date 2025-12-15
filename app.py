from flask import Flask
app = Flask(__name__)
# YOOO THIS SHIT IS LITTTTTT

@app.route('/')
def index():
    return "Welcome to our Flask Web Application!"

if __name__ == '__main__':
    app.run(debug=True)

