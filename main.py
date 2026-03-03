from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():

    contex={
    "name":"vadim",
    "age":14,
    "title":"мой сайт",
    "products": ["keks", "bread", "orange", "oil"],
    "games": ["CS", "AS", "GTA", "WC", "MINECRAFT"]




    }
    return render_template("index.html", **contex)


if __name__ == '__main__':
    app.run(port=8080)
