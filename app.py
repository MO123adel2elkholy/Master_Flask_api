from flask import Flask

app = Flask(__name__)


@app.route("/")
def Hello():
    return "<h1> Welocem To Flask Development </h1>"
