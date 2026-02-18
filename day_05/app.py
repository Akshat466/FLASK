from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///memory.db"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique = True ,nullable=False)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = (db.String(200))
    content =(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey(User.id),nullable=False)


@app.route("/")
def home():
    return "<p>HOME</p>"

@app.route("/user/show")
def show_user():
    users = User.query.all()
    for user in users:
        id = user.id
        name = user.name
        role = user.role
        email = user.email
        print(f"{id} {name} {role} {email}")
    return render_template("show_user.html", users=users)



@app.route("/user/add")
def add_user():
    name = request.args.get("name")
    role = request.args.get("role")
    email = request.args.get("email")

    user = User()
    user.name = name
    user.role = role
    user.email = email

    db.session.add(user)
    db.session.commit()

    return f"<p>User {user.name} added successfully</p>"

@app.route("/post")
def post():
    user = User(name="Alice",email='alice@xy.com',role="editor")
    db.session.add(user)
    db.session.commit()
    post=Post(title= "news post",content="here is a breaking news",user_id=user.id)
    db.session.add(post)
    db.session.commit()

    return f"{Post.title},{Post.user_id}"

@app.route("/post_by/<name>")
def post_by(name):
    user = User.query.filter_by(name==name)

    if user:
        post=post(title="User post",content=f"this post is created by {user.name}",user_id= user.id)
        db.session.add(post)
        db.session.commit()
        return f"{post.title},{post.contnent}"
    return f"no user found"

@app.route("/add")
def add():
    admin=User(name="lokesh", role= "Admin",email="admin@gmail.com")
    try:
        db.session.add(admin)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return f"email already exist {e}"
    return "<p> data added !</p>"    

@app.route("/show_post")
def show_post():
    page=request.args.get('page',1,type='int')
    posts=db.session.query(User,Post).join(User,Post.user_id==User.id).paginate(page = 1,per_page=2)

    print(posts)
    for post in posts:
        print(f"{post.title} by {post.User.name}")
    return render_template("posts.html",posts=posts)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)