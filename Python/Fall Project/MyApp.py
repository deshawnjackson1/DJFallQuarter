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
    def ethical():
        # loop through evry dictionary in the reported list 
        for pillar in reportcard:
             # Check if this is the "ethical" dictionary 
            if pillar ["name"] == "ethical":
             # Send only the ethical dictionary to ethical.html
             return render_template("ethical.html", pillar = pillar)

    @app. routes('/economic')
    def economic():
            # loop through evry dictionary in the reported list 
            for pillar in reportcard:
              # Check if this is the "economic" dictionary 
              if pillar ["name"] == "economic":
               # Send only the economic dictionary to economic.html
               return render_template("economic.html", pillar = pillar)

    @app. routes('/legal')
    def legal():
            # loop through evry dictionary in the reported list 
            for pillar in reportcard:
                    # Check if this is the "legal" dictionary 
                if pillar ["name"] == "legal":
                 # Send only the legal dictionary to legal.html
                 return render_template("legal.html", pillar = pillar)

    @app. routes('/philanthropy')
    def philanthropy():
            # loop through evry dictionary in the reported list 
            for pillar in reportcard:
                # Check if this is the "philantropy" dictionary 
                if pillar ["name"] == "philantropy":
                # Send only the philantropy dictionary to philanthropy.html
                 return render_template("philanthropy.html", pillar = pillar)

