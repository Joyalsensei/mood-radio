# Mood Radio — plan

Updated: 19 Dec 2026

## Done

- Flask app with routes: `/` (form), `/songs` (5 songs + audio + Save), `/save`, `/saved`.
- Groq AI: `pick_songs(mood)` asks `openai/gpt-oss-20b` for real songs as "Song - Artist" lines.
- `/songs` loops over AI picks, looks each up on iTunes (`limit=1`), skips picks with no preview, shows audio + Save.
- `.env` holds `GROQ_API_KEY`; `load_dotenv()` loads it; `.gitignore` keeps `.env`, `.venv/`, `saved.db` out of git.
- `MOOD_WORDS` removed.
- Browser test passed: "happy" gives matching songs, audio plays, Save works, Saved lists the song.
- `README.md` updated (what it does, how it works, run steps, live link, demo note, hosting).
- Always show 5 songs: prompt asks for 7 picks, `shown` counter in `songs()` stops at 5. Test: "happy" gave 5 audio + 5 Save buttons.
- `requirements.txt` added (flask, requests, python-dotenv, gunicorn).
- Code pushed to GitHub: https://github.com/Joyalsensei/mood-radio (first commit blocked once: chat log had the old key; chat log removed from git).
- Live on Render: https://mood-radio.onrender.com. Tested: `/` gives 200, `POST /songs` with "happy" gives 5 songs.

## Done — shipped

Mood Radio is live. Next projects are in `IDEAS.md`.

- Fixed a crash on `/saved`: line 65 changed from `cur.conn.cursor()` to `cur = conn.cursor()`. Checked locally: `/saved` returns 200.

## Now — make Mood Radio better (in order)

Current step: 2. Songs and Saved pages still need the stylesheet link.

1. Done: `static/style.css` is made and linked in `templates/index.html`; the extra `<!doctype html>` line is removed. Home page is dark and centered.
2. Look: add the same link to `/songs` and `/saved` pages; add a Back link on `/saved`.
3. Songs: escape `mood` in the `/songs` heading; tune prompt for more variety.
4. Saved list: show a message when empty; store artist and preview link too.
5. Mood map: add `/map` route and `templates/map.html`; add `/api/similar` route (Groq + iTunes -> JSON); draw graph with vis-network from CDN; add a Map link on home page.
6. Docs and ship: update README to Postgres, new Groq key, push, deploy on Render.

Mood map design: `/map` renders `templates/map.html`. `/api/similar?q=NAME` calls Groq for 5 similar artists (one artist name per line), looks each up on iTunes for a preview, returns `{"nodes": [{"id", "label", "preview"}], "edges": [{"from", "to"}]}`. `map.html` uses vis-network from CDN: seed node id 1, other nodes ids 2..n, edges `{from: 1, to: i}`. A Map link is on the home page.

## Later

- Mood map (graph of similar songs/artists) is parked in `IDEAS.md`.
- Make a new Groq key before sharing the app widely (old key was seen in chat).
- Saved songs now use Postgres (`DATABASE_URL`). `README.md` still says SQLite; update it to match.
