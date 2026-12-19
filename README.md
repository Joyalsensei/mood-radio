# Mood Radio

Type a mood and get 5 songs that fit it, with 30-second previews. Save the ones you like.

## How it works

- Groq AI picks 5 real songs for your mood (`pick_songs` in `mood-radio/app.py`).
- The iTunes Search API gives a 30-second preview for each song.
- Saved songs are stored in SQLite (`mood-radio/saved.db`).

## Run it

1. Get a free API key from https://console.groq.com/keys.
2. In the `mood-radio` folder, install the packages:
   `.venv/Scripts/pip.exe install flask requests python-dotenv`
3. Make a file `mood-radio/.env` with one line:
   `GROQ_API_KEY=your_key_here`
4. Start the app:
   `.venv/Scripts/python.exe app.py`
5. Open http://127.0.0.1:5000 in your browser.

## What I learned

AI calls, a music API, and SQL.
