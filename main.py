import sqlite3
con = sqlite3.connect('forum.db')
cursor = con.cursor()
#cursor.execute('''DROP TABLE IF EXISTS users''')
#cursor.execute('''CREATE TABLE IF NOT EXISTS users(
#    name TEXT,
#    login TEXT,
#    password TEXT
#)''')
#cursor.execute('''CREATE TABLE IF NOT EXISTS messages(
#    login TEXT,
#    text TEXT
#)''')
#cursor.execute('''INSERT INTO users (name, login, password) 
#               VALUES (?,?,?)''', ['Саша', 'zxc', '123'])
#con.commit()
#cursor.execute('''SELECT * FROM messages''')
#data = cursor.fetchall()
#print(data)
#cursor.execute('''SELECT * FROM users''')
#data = cursor.fetchall()
#print(data)

def register_user(name,login,password):
    con = sqlite3.connect('forum.db')
    cursor = con.cursor()
    cursor.execute('''SELECT * FROM users WHERE login = (?)''', [login])
    data = cursor.fetchall()
    if len(data) != 0:
        cursor.close()
        con.close()
        return 0
    else:
        cursor.execute('''INSERT INTO users (name, login, password) 
               VALUES (?,?,?)''', [name, login, password])
        con.commit()
        cursor.close()
        con.close()
        return 1
    return 'ERROR'

def login_user(login,password):
    con = sqlite3.connect('forum.db')
    cursor = con.cursor()
    cursor.execute('''SELECT * FROM users WHERE 
    login = (?) AND password = (?)''',[login, password])
    data = cursor.fetchall()
    if len(data) == 0:
        cursor.close()
        con.close()
        return 0
    else:
        cursor.close()
        con.close()
        return data[0][0]
    return 'ERROR'

def add_msg(login, text):
    con = sqlite3.connect('forum.db')
    cursor = con.cursor()
    cursor.execute('''INSERT INTO messages (login, text) 
               VALUES (?,?)''', [ login, text])
    con.commit()
    cursor.close()
    con.close()

def get_msg():
    con = sqlite3.connect('forum.db')
    cursor = con.cursor()
    cursor.execute('''SELECT * FROM messages''')
    data = cursor.fetchall()
    cursor.close()
    con.close()
    return data
#print(register('name','login','password'))
#print(login('login','password'))
#add_msg('zxc', 'text1')
#cursor.execute('''SELECT * FROM users''')
#data = cursor.fetchall()
#print(data)
#cursor.execute('''SELECT * FROM messages''')
#data = cursor.fetchall()
#print(data)

from flask import Flask, session, request, render_template, redirect, url_for
app = Flask(__name__)

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == "GET":
        session['login'] = ''
        session['name'] = ''
        return render_template('login.html')
    if request.method == "POST":
        login = request.form.get('login')
        password = request.form.get('password')
        name_user = login_user(login,password)
        #print(name_user)
        if name_user:
            session['name'] = name_user
            session['login'] = login
            return redirect(url_for('main'))
        return render_template('login.html', msg='Дурак не правильные буквы')
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == "GET":
        return render_template('registr.html')
    if request.method == "POST":
        name = request.form.get('name')
        login = request.form.get('login')
        password = request.form.get('password')
        if register_user(name,login,password):
            return redirect(url_for('login'))
        return render_template('registr.html')
@app.route('/', methods=['GET','POST'])
def index():
    session['login'] = ''
    session['name'] = ''
    return render_template('index.html')
@app.route('/main', methods=['GET','POST'])
def main():
    if request.method == "GET":
        if session['login'] == '':
            return redirect(url_for('login'))
        msgs = get_msg()
        return render_template('main.html', msgs=msgs)
    if request.method == "POST":
        text = request.form.get('text')
        if len(text) != 0 and len(text) < 200:
            add_msg(session['login'], text)
            return redirect(url_for('main'))
    return redirect(url_for('main'))
app.config['SECRET_KEY'] = 'qweqweqweqwe111111'
app.run(debug=True, host="192.168.8.172")
#cursor.execute('''SELECT * FROM messages''')
#data = cursor.fetchall()
#print(data)