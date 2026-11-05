# import the Flask library into this file
from flask import Flask, render_template

# Create new flask app named "app"
app = Flask(__name__)

#  Create a home page for our flask app(website)
@app.route('/') # The route for the home page 
def Index():
    return render_template("index.html")

if __name__=='__main__':
    app.run(debug=True)