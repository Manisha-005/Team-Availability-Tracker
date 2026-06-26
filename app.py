from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

# -----------------------------
# Database Initialization
# -----------------------------

def init_db():

    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS team(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            role TEXT,
            available INTEGER
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM team")

    count = cursor.fetchone()[0]

    if count == 0:

        members = [

            ("Alex Rivers","Senior Developer",1),

            ("Samantha Chen","UI/UX Designer",0),

            ("Jordan Taylor","Project Manager",1),

            ("Maria Garcia","Marketing Lead",0),

            ("David Wilson","Backend Developer",1),

            ("Emily Johnson","QA Engineer",1),

            ("James Brown","DevOps Engineer",0),

            ("Sophia Miller","HR Manager",1)

        ]

        cursor.executemany(

            "INSERT INTO team(name,role,available) VALUES(?,?,?)",

            members

        )

    conn.commit()
    conn.close()


init_db()

# -----------------------------
# Home
# -----------------------------

@app.route("/")
def home():

    return render_template("index.html")

# -----------------------------
# Get Team Members
# -----------------------------

@app.route("/get_members")
def get_members():

    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute("""

        SELECT id,name,role,available

        FROM team

    """)

    rows = cursor.fetchall()

    conn.close()

    members=[]

    for row in rows:

        members.append({

            "id":row[0],
            "name":row[1],
            "role":row[2],
            "available":bool(row[3])

        })

    return jsonify(members)

# -----------------------------
# Toggle Availability
# -----------------------------

@app.route("/toggle/<int:id>",methods=["POST"])
def toggle(id):

    conn=sqlite3.connect("team.db")
    cursor=conn.cursor()

    cursor.execute(

        """

        UPDATE team

        SET available = CASE

        WHEN available=1 THEN 0

        ELSE 1

        END

        WHERE id=?

        """,

        (id,)

    )

    conn.commit()
    conn.close()

    return jsonify({"success":True})

# -----------------------------
# Dashboard Statistics
# -----------------------------

@app.route("/stats")
def stats():

    conn=sqlite3.connect("team.db")
    cursor=conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM team")
    total=cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM team WHERE available=1"
    )
    available=cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM team WHERE available=0"
    )
    busy=cursor.fetchone()[0]

    conn.close()

    return jsonify({

        "total":total,

        "available":available,

        "busy":busy

    })

# -----------------------------

if __name__=="__main__":

    app.run(debug=True)