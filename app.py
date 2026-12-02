# Activate the venv
# source venv/bin/activate pip 

# Install from github needs to run these commands
# python3 -m venv venv
# source venv/bin/activate
# pip install -r requirements.txt


from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
