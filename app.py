# app.py
from flask import Flask, render_template, request, redirect, url_for, session, flash
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import User
from werkzeug.security import check_password_hash

DB_URL = "sqlite:///usuarios.db"

app = Flask(__name__)
app.secret_key = "cambia_esto_por_una_clave_segura"  # en producción usar variable de entorno

# DB
engine = create_engine(DB_URL, echo=False)
Session = sessionmaker(bind=engine)

def obtener_usuario_por_username(username):
    db = Session()
    user = db.query(User).filter_by(username=username).first()
    db.close()
    return user

@app.route("/")
def index():
    if session.get("username"):
        return redirect(url_for("home"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = obtener_usuario_por_username(username)

        if not user:
            flash("Usuario no existe")
            return render_template("login.html")

        if not check_password_hash(user.password_hash, password):
            flash("Contraseña incorrecta")
            return render_template("login.html")

        # Datos correctos
        session["username"] = user.username
        return redirect(url_for("home"))

    return render_template("login.html")


@app.route("/home")
def home():
    if not session.get("username"):
        return redirect(url_for("login"))
    return render_template("home.html", username=session["username"])

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
