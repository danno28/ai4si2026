# AI4SI Deployment Workshop – Participant Map (password protected)

Interactive knowledge graph of participants in the AI for Social Innovation Deployment Workshop (Geneva, 9–11 December 2026).

The participant data is **encrypted** (AES-256-GCM, key derived from the password with PBKDF2-SHA256, 600,000 iterations). The page asks for the password and decrypts the data in the visitor's browser. Without the password, the repository and the live site contain no readable participant information.

## Files in the repository
- `index.html` – the page and the password screen.
- `data.enc.js` – the encrypted participant data.
- `encrypt.py` – re-encrypts updated data (see below).
- `.gitignore` – keeps the unencrypted source file out of the repository.

**Never commit the password or the unencrypted participant file.**

## Publish with GitHub Pages
1. Upload `index.html`, `data.enc.js`, `encrypt.py`, `.gitignore` and this README to the root of a repository (or a `/docs` folder).
2. Settings → Pages → Build and deployment → Deploy from a branch → `main` and `/ (root)` (or `/docs`) → Save.
3. The site is live at `https://<your-username>.github.io/<repository-name>/` after a minute or two.
4. Share the link and the password through separate channels.

## Update the data or change the password
1. Edit the unencrypted `participants.json` (kept outside the repository).
2. Run `pip install cryptography`, then `python encrypt.py path/to/participants.json`.
3. Enter the password twice (a new password here changes it for everyone).
4. Commit the new `data.enc.js`.

## What the protection does and does not do
- It keeps the participant list unreadable to anyone without the password, including search engines and people browsing the repository.
- Anyone with the password can see and copy everything, and a shared password cannot be withdrawn from one person. Change it (step "Update") if it leaks.
- A short or guessable password can be broken offline by a determined attacker. For anything more sensitive than a workshop participant list, use a hosting service with real sign-in (for example Cloudflare Access, or GitHub Enterprise private Pages).
