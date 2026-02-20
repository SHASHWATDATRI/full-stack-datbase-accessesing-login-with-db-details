from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="finaldata",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    input_user = request.form.get('username')
    input_pass = request.form.get('password')

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            admin_sql = "SELECT * FROM admin_user WHERE username=%s AND password=SHA2(%s, 256)"
            cursor.execute(admin_sql, (input_user, input_pass))
            admin = cursor.fetchone()

            if admin:
                cursor.execute("SELECT * FROM reservations")
                res_data = cursor.fetchall()

                cursor.execute("SELECT * FROM reservation_rooms")
                room_data = cursor.fetchall()
                
                conn.close()
                return render_template('dashboard.html', reservations=res_data, rooms=room_data)
            else:
                conn.close()
                return "<h2 style='color:red; text-align:center; margin-top:50px;'>Access Denied: Galat ID ya Password!</h2>"
    
    except Exception as e:
        return f"Database Error: {e}"

if __name__ == '__main__':
    PORT = 5010
    print(f"\n[✔] Server is running on http://127.0.0.1:{PORT}")
    app.run(debug=True, port=PORT)