from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def say_hello():
    return \
"""Hello there....
You've reached the CICD hosted Flask Application
"""


@app.route("/toggle", methods=['GET'])
def switch_toggle_page():
    return render_template("index.html")


@app.route("/<filename>")
def render_page(filename):
    return render_template(filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    # app.run(host="0.0.0.0", port=5000, debug=True)