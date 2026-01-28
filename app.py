from flask import Flask, render_template,request,redirect

app = Flask(__name__)

import sqlite3

import dotenv
from dotenv import load_dotenv
import os

load_dotenv()

PAGE_PATH = os.getenv('PAGE_PATH','/')

def init():
    conn = sqlite3.connect("data.db")
    conn.execute('''CREATE TABLE IF NOT EXISTS msgs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    msg TEXT)
                 ''')
        
    conn.commit()
    conn.close

init() 
@app.route(PAGE_PATH)
def index():
    conn = sqlite3.connect("data.db")
    msgs = conn.execute("SELECT msg FROM msgs ORDER BY id DESC").fetchall()
    # цикл 
    conn.close()
    return render_template('index.html',msgs=msgs)

@app.route("/send", methods=['POST'])
def send():
    msg = request.form['msg']
    
    conn = sqlite3.connect("data.db")
    conn.execute(f"INSERT INTO msgs (msg) VALUES ('{msg}')")
    conn.commit()
    conn.close()
    return redirect(PAGE_PATH)


    
if __name__=="__main__":
    app.run(debug=True)
    