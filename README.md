# Mood Radio

Type a mood and get 5 songs that fit it, with 30-second previews. Save the ones you like.

Live app: https://mood-radio.onrender.com

## Try it (30-second demo)

1. Open https://mood-radio.onrender.com.
2. Type a mood, for example `happy` or `rainy night`, and press the button.
3. You get 5 songs. Press play on the preview, then press **Save** on a song you like.
4. Open **Saved** to see your list.

The first visit can take up to 1 minute if the free host is asleep. Wait and it loads.

## How it works

- Groq AI asks for 7 real songs for your mood (`pick_songs` in `mood-radio/app.py`).
- The iTunes Search API gives a 30-second preview for each song.
- The app shows the first 5 songs that have a preview.
- Saved songs are stored in SQLite (`mood-radio/saved.db`).

## Run it

1. Get a free API key from https://console.groq.com/keys.
2. In the `mood-radio` folder, install the packages:
   `.venv/Scripts/pip.exe install -r requirements.txt`
3. Make a file `mood-radio/.env` with one line:
   `GROQ_API_KEY=your_key_here`
4. Start the app:
   `.venv/Scripts/python.exe app.py`
5. Open http://127.0.0.1:5000 in your browser.

## Hosting

The app runs on Render.com (free plan). The code is on GitHub.
Render uses the `mood-radio` folder as the root:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Environment variable: `GROQ_API_KEY`

Note: on the free plan, `saved.db` is not permanent. Saved songs can be lost when the host restarts.

## What I learned

AI calls, a music API, SQL, and how to push code to GitHub and deploy it.
