from flask import flask
@app.route('/')
def home():
    return "welcome to cafe app";

    if __name__=="__main__":
        app.run(debug=True)