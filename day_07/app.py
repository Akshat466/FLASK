from flask import Flask, render_template, request, redirect, url_for, session
from functools import wraps
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///memory.db"
app.secret_key = "secret123"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(50) , nullable = False)
    role=db.Column(db.String(50) , nullable = False)
    email=db.Column(db.String(50) , nullable = False)
    password=db.Column(db.String(50) , nullable = False)

class Task(db.Model):
    tid = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(50) , nullable = False)
    task = db.Column(db.Text , nullable = False)
    user_id = db.Column(db.String(50),db.ForeignKey("user.id"))   

def admin_reqired(func):
    @wraps(func)
    def wrapper(*args,**kwags):
        if not session.get("role"):
            return redirect(url_for("login"))


        if session.get("role")== "admin":
            return redirect(url_for("login"))
        
        return func(*args,**kwags)
    return wrapper
    
def is_logged_in(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        if not  session.get("user"):
            return redirect(url_for("login"))
        return func (*args,**kwargs)
    return wrapper




@app.route("/")
def home():
    return "HOME PAGE"



@app.route("/login",methods=["GET","POST"])
def login():
    isAdmins = {"Akshat":True}

    if "user" in session:
        user = User.query.filter(User.username==session.get("user")).first()

        if not user:
            session.pop("user",None)
            return redirect(url_for("login"))

        if user and user.role == "admin": #type:ignore
            return render_template("user/adminpage.html",error="",username=session["user"])
        else:
            return render_template("user/userpage.html",error="",username=session["user"])

    
    if request.method == "POST":
        name= request.form.get("name")
        password = request.form.get("password")

        user = User.query.filter(User.username == str(name).lower()).first()
        if user:
            if user.role=="admin":
                if user.username == str(name).lower() and user .password ==  password:
                    session["user"] = str(name).lower()
                    session["role"] = "admin"
                    return render_template("user/adminpage.html",error="",username=session["user"])
                else:
                     return render_template("user/login.html",error="INVELID USERNAME OR PASSWORD")
            else:
                 if user.username == str(name).lower() and user .password ==  password:
                    session["user"] = str(name).lower()
                    session["role"] = "user"
                    return render_template("user/userpage.html",error="",username=session["user"])
                 else:
                    return render_template("user/login.html",error="INVELID USERNAME OR PASSWORD")
        else:        
            return render_template("user/login.html",error="UNAUTHORIZED USER")

    return render_template("user/login.html",error="")      

@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect(url_for("login"))

@app.route("/user/add_user",methods=["GET","POST"])
@admin_reqired
def add_user():

    if request.method == "POST":

        name=  request.form.get("name")
        role=  request.form.get("role")
        email=  request.form.get("email")
        password=  request.form.get("password")

        user = User.query.filter(User.username == str(name).lower()).first()
        if not user:
            user = User()
            user.username= str(name).lower()
            user.role= str(role).lower()
            user.email= str(email)
            user.password= str(password)

            db.session.add(user)
            db.session.commit()
            return render_template("/user/userAdd.html",error="",message="USER ADDED SUCCESSFULLY")
        else:
            return render_template("/user/userAdd.html",error=" ALREADY REGISTERED",message="")
    return render_template("/user/userAdd.html",error="",messag="")    

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)            