from flask import Flask,render_template
from Blueprints.auth_blueprint import auth

app = Flask(__name__)
app.register_blueprint(auth)

@app.route("/")
def indexPage_How():
    return render_template("index.html")


@app.route("/ping")
def helloWorld_API():
    return "Hello World"


if __name__ == "__main__":
    app.run(debug=True)