# Mood Radio — plan

Updated: 17 Dec 2026

## Done

- Flask app with routes: `/` (form), `/songs` (5 songs + audio + Save), `/save`, `/saved`.
- Groq AI: `pick_songs(mood)` asks `openai/gpt-oss-20b` for real songs as "Song - Artist" lines.
- `/songs` loops over AI picks, looks each up on iTunes (`limit=1`), skips picks with no preview, shows audio + Save.
- `.env` holds `GROQ_API_KEY`; `load_dotenv()` loads it; `.gitignore` keeps `.env`, `.venv/`, `saved.db` out of git.
- `MOOD_WORDS` removed.
- Browser test passed: "happy" gives matching songs, audio plays, Save works, Saved lists the song.
- `README.md` updated (what it does, how it runs, `.env`).

## Current step

Ship it: get a live link, add it to README, write a short demo note.

## Next action

1. Pick a host (render.com or pythonanywhere free tier, ask the user first).
2. Put the app live and check `/songs` on the live link.
3. Add the live link to `README.md`.
4. Write a short demo note (3-4 lines: what to type, what to expect).

Done: always show 5 songs. Prompt asks for 7 picks, `shown` counter in `songs()` stops at 5. Test: "happy" gave 5 audio + 5 Save buttons.

## Later

- Mood map (graph of similar songs/artists) is parked in `IDEAS.md`.
