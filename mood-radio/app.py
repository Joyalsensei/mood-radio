from flask import Flask, render_template, request
import requests
import psycopg2
from markupsafe import escape
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

def pick_songs(mood):
	url = "https://api.groq.com/openai/v1/chat/completions"
	headers = {"Authorization": "Bearer " + os.getenv("GROQ_API_KEY", "")}
	prompt = 'Pick 7 real songs that fit the mood "' + mood + '". Give one song per line in the form: Song Title - Artist. No numbers, no extra text.'
	body = {"model": "openai/gpt-oss-20b", "messages": [{"role": "user", "content": prompt}], "max_tokens": 1500}
	data = requests.post(url, headers=headers, json=body).json()
	lines = data["choices"][0]["message"]["content"].strip().splitlines()
	return [line.strip() for line in lines if line.strip()]


@app.route("/")
def home():
	return render_template("index.html")

@app.route("/songs", methods=["POST"])
def songs():
	mood = request.form.get("mood", "")
	url = "https://itunes.apple.com/search"
	html = "<h1>Songs for " + mood + "</h1>"
	shown = 0
	for line in pick_songs(mood):
		params = {"term": line, "entity": "song", "limit": 1}
		results = requests.get(url, params=params).json()["results"]
		if not results or "previewUrl" not in results[0]:
			continue
		song = results[0]

		html += song["trackName"] + " - " + song["artistName"] + "<br>"
		html += '<audio controls src="' + song["previewUrl"] + '"></audio>'
		html += '<form action="/save" method="post"><input type="hidden" name="name" value="' + str(escape(song["trackName"])) + '"><button>Save</button></form>'
		shown += 1
		if shown == 5:
			break
	html += '<br><a href="/">Back</a>'
	return html



@app.route("/save", methods=["POST"])
def save():
	name = request.form.get("name","")
	conn = psycopg2.connect(os.getenv("DATABASE_URL"))
	cur = conn.cursor()
	cur.execute("CREATE TABLE IF NOT EXISTS saved (id SERIAL PRIMARY KEY, name TEXT)")
	cur.execute("INSERT INTO saved(name) VALUES (%s)", (name,))
	conn.commit()
	cur.close()
	conn.close()
	return '<a href="/">Back</a>'


@app.route("/saved")
def saved():
	conn = psycopg2.connect(os.getenv("DATABASE_URL"))
	cur.conn.cursor()
	cur.execute("CREATE TABLE IF NOT EXISTS saved (id SERIAL PRIMARY KEY, name TEXT)")
	cur.execute("SELECT name FROM saved")
	rows = cur.fetchall()
	cur.close()
	conn.close()
	html ="<h1>Saved songs</h1>"
	for row in rows:
		html += row[0] + "<br>"
	return html


if __name__ == "__main__":
	app.run(debug=True)