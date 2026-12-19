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

## Later

- Mood map (graph of similar songs/artists) is parked in `IDEAS.md`.
- Make a new Groq key before sharing the app widely (old key was seen in chat).
- On Render free plan `saved.db` can reset on restart. A real database would fix that.
