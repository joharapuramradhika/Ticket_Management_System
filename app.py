from flask import Flask,render_template,request,redirect
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="TICKET_SYSTEM"
)

cursor = db.cursor()

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        sql = """
        INSERT INTO USERS(name, email, password)
        VALUES (%s, %s, %s)
        """

        values = (name, email, password)

        cursor.execute(sql, values)
        db.commit()

        
        return render_template("success.html")

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        sql = "SELECT * FROM USERS WHERE email=%s AND password=%s"

        cursor.execute(sql, (email, password))

        user = cursor.fetchone()

        if user:
            return render_template("dashboard.html", name=user[1])

        else:
            return "Invalid Email or Password"

    return render_template("login.html")


@app.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "POST":

        title = request.form["title"]
        priority = request.form["priority"]
        user_id = request.form["user_id"]

        sql = """
        INSERT INTO TICKETS(title, priority, status, user_id)
        VALUES(%s, %s, 'Open', %s)
        """

        cursor.execute(sql, (title, priority, user_id))
        db.commit()

        return render_template("ticket_success.html")
    return render_template("create.html")

@app.route("/view")
def view():

    cursor.execute("SELECT * FROM TICKETS")
    tickets = cursor.fetchall()
    
    return render_template("view.html", tickets=tickets)

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):

    if request.method == "POST":

        title = request.form["title"]
        priority = request.form["priority"]
        status = request.form["status"]

        sql = """
        UPDATE TICKETS
        SET TITLE=%s, PRIORITY=%s, STATUS=%s
        WHERE ID=%s
        """

        cursor.execute(sql, (title, priority, status, id))
        db.commit()

        return render_template("update_success.html")

    cursor.execute("SELECT * FROM TICKETS WHERE ID=%s", (id,))
    ticket = cursor.fetchone()

    return render_template("update.html", ticket=ticket)

@app.route("/delete/<int:id>")
def delete(id):

    sql = "DELETE FROM TICKETS WHERE ID=%s"

    cursor.execute(sql, (id,))
    db.commit()

    return redirect("/view")


@app.route("/search", methods=["GET", "POST"])
def search():

    if request.method == "POST":

        title = request.form["title"]

        cursor.execute(
            "SELECT * FROM TICKETS WHERE TITLE LIKE %s",
            ("%" + title + "%",)
        )

        tickets = cursor.fetchall()

        return render_template("view.html", tickets=tickets)

    return render_template("search.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)