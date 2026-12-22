from flask import Flask
app =Flask(__name__)
@app.route('/')
def welcome():
    return " <center> <Big> Qs_Flaskapp</big></center><hr welcome to python Mini Suit!></hr>"
if __name__=="__main__":
    app.run(port='5006',debug=True)