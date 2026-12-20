from flask import Flask, render_template, request, jsonify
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
	try:
		data = requests.post(url, headers=headers, json=body, timeout=30).json()
		content = data["choices"][0]["message"]["content"]
	except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
		return []
	lines = content.strip().splitlines()
	return [line.strip() for line in lines if line.strip()]


@app.route("/")
def home():
	return render_template("index.html")

@app.route("/songs", methods=["POST"])
def songs():
	mood = request.form.get("mood", "")
	url = "https://itunes.apple.com/search"
	html = "<h1>Songs for " + str(escape(mood)) + "</h1>"
	shown = 0
	for line in pick_songs(mood):
		params = {"term": line, "entity": "song", "limit": 1}
		try:
			results = requests.get(url, params=params, timeout=30).json()["results"]
		except (requests.RequestException, ValueError, KeyError, TypeError):
			continue
		if not results or "previewUrl" not in results[0]:
			continue
		song = results[0]
		track = str(escape(song["trackName"]))
		artist = str(escape(song["artistName"]))
		preview = str(escape(song["previewUrl"]))
		html += track + " - " + artist + "<br>"
		html += '<audio controls src="' + preview + '"></audio>'
		html += '<form action="/save" method="post"><input type="hidden" name="name" value="' + track + '"><button>Save</button></form>'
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
	cur = conn.cursor()
	cur.execute("CREATE TABLE IF NOT EXISTS saved (id SERIAL PRIMARY KEY, name TEXT)")
	cur.execute("SELECT name FROM saved")
	rows = cur.fetchall()
	cur.close()
	conn.close()
	html = "<h1>Saved songs</h1>"
	for row in rows:
		html += str(escape(row[0] or "")) + "<br>"
	return html

@app.route("/map")
def map_page():
	return render_template("map.html")

@app.route("/api/similar")
def api_similar():
	artist = request.args.get("q", "").strip()
	if not artist:
		return jsonify({"nodes": [], "edges": []})
	url = "https://api.groq.com/openai/v1/chat/completions"
	headers = {"Authorization": "Bearer " + os.getenv("GROQ_API_KEY", "")}
	prompt = f"List 5 artists similar to {artist}. Give one artist name per line , no numbers or extra text."
	body = {"model": "openai/gpt-oss-20b", "messages": [{"role": "user", "content": prompt}]}
	nodes = [{"id": 1, "label": artist}]
	edges = []
	try:
		res = requests.post(url, headers=headers, json=body, timeout=30).json()
		content = res["choices"][0]["message"]["content"]
	except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
		return jsonify({"nodes": nodes, "edges": edges})
	similar_artists = [line.strip() for line in content.splitlines() if line.strip()]

	for i, sim_artist in enumerate(similar_artists[:5], start=2):
		try:
			itunes_res = requests.get(
				"https://itunes.apple.com/search",
				params={"term": sim_artist, "entity": "song", "limit": 1},
				timeout=30,
			).json().get("results", [])
		except (requests.RequestException, ValueError, TypeError):
			itunes_res = []

		preview = itunes_res[0].get("previewUrl", "") if itunes_res else ""
		nodes.append({"id": i, "label": sim_artist, "preview": preview})
		edges.append({"from": 1, "to": i})

	return jsonify({"nodes": nodes, "edges": edges})


if __name__ == "__main__":
	app.run(debug=True)
