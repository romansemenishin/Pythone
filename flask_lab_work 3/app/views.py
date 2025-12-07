from app import app
from flask import render_template, request

@app.route('/')
def main():
    return render_template("base.html")

@app.route('/homepage')
def home():
    return "<h1>Це домашня сторінка (Home)</h1>"