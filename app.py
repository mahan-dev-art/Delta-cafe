from flask import *
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# this is a class for create my data base
class Menu(db.Model):
    id = db.Column(db.Integer , primary_key = True)
    name = db.Column(db.String(50) , nullable = False)
    desc = db.Column(db.String(50) , nullable = False)
    price = db.Column(db.String , nullable = False)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("index.html")
    
@app.route("/menu")
def menu():
    menu = Menu.query.all()
    return render_template("menu.html" , menu = menu)
      
@app.route("/branches")
def branches():
    return render_template("branches.html")
    
@app.route("/Delta-admin" , methods = ["POST" , "GET"])
def Delta_admin():
    if request.method == "POST":
        menu = Menu(
            name = request.form["name"],
            desc = request.form["desc"],
            price = request.form["price"]
        )
        
        db.session.add(menu)
        db.session.commit()
        
        return redirect("/Delta-admin")
    menu = Menu.query.all()
    return render_template("Delta-admin.html" , menu = menu)

@app.route("/test")
def test():
    return render_template("test.html")
    
if __name__ == "__main__":
    app.run(debug=True , host="0.0.0.0")
