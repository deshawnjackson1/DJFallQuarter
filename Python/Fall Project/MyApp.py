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

    # APP DATA
    reportcard =[
        {
            "name": "ethical",
            "grade": "B+",
            "research": "Allstate Doing what is fair. "
        },
        {
            "name": "legal",
            "grade": "A+",
            "research": "Allstate your in good hands."
    
        },
        {
            "name": "philanthropy",
            "grade": "B-",
            "research": "Giving back to communties through donations."
        },
        {
            "name": "economic",
            "grade": "C+",
            "research ": "following applicable laws."
        }
    ]
    @app. routes('/ethical')
    def Ethical():
        return render_template("ethical.html")

    @app. routes('/economic')
    def economic():
            # loop through evry dictionary in the reported list 
            for pillar in reportcard
            
            return render_template("economic.html")

    @app. routes('/legal')
    def legal():
            return render_template("legal.html")

    @app. routes('/philanthropy')
    def philanthropy():
            return render_template("philanthropy.html")

