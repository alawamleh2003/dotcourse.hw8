from flask import Flask, render_template, request, session, redirect, url_for 

app = Flask(__name__)

app.secret_key = "ajgh$$##sgjagkhkhkj34983748947gg7654" 

@app.route("/", methods=["GET", "POST"]) 

def home():

    if "name" not in session:
        session["name"] = "Flask User"

    if "tel" not in session:
        session["tel"] = "!! Number not entered"


    if request.method == "POST": 
          name = request.form.get("name", "").strip()
          number = request.form.get("tel", "")
          if name:
              session["name"] = name 
              session.modified = True 

          if number:
              session["tel"] = number
              session.modified = True

    return render_template("index.html", name=session["name"],number=session["tel"])

    
@app.route("/reset",methods=["POST"])
def reset():
      session.pop("name",None)
      session.pop("tel",None)
      return redirect(url_for("home"))


app.run(debug=True)