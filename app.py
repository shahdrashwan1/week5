from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, select, insert

app = Flask(__name__)
app.secret_key = "sama_secret_key"

# --- الربط باستخدام mysqlconnector ---
# إذا كان عندك كلمة سر، ضعيها بعد النقطتين (root:password)
DATABASE_URL = "mysql+mysqlconnector://postgres:123456@localhost/cyber_db"

engine = create_engine(DATABASE_URL)
metadata = MetaData()

# تعريف الجدول
users = Table(
   "users", metadata,
   Column("id", Integer, primary_key=True),
   Column("name", String(100)),
   Column("email", String(100), unique=True),
   Column("password", String(100)),
   Column("level", String(50))
)

# إنشاء الجدول تلقائياً
metadata.create_all(engine)

@app.route('/')
def index():
   return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
   if request.method == 'POST':
       email = request.form.get('email')
       password = request.form.get('password')
       query = select(users).where(users.c.email == email, users.c.password == password)
       with engine.connect() as conn:
           user_record = conn.execute(query).fetchone()
           if user_record:
               return redirect(url_for('courses'))
           else:
               flash("Error in login")
   return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
   if request.method == 'POST':
       name = request.form.get('name')
       email = request.form.get('email')
       password = request.form.get('password')
       level = request.form.get('level')

       stmt = insert(users).values(name=name, email=email, password=password, level=level)
       try:
           with engine.connect() as conn:
               conn.execute(stmt)
               conn.commit()
           return redirect(url_for('login'))
       except Exception as e:
           print(f"Error: {e}")
   return render_template('register.html')

@app.route('/courses')
def courses():
   return render_template('courses.html')

if __name__ == '__main__':
   app.run(debug=True)