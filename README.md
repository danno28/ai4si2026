# AI4SI 2026 – Participant Map

Interactive knowledge graph of the participants in the **AI for Social Innovation Deployment Workshop** (Geneva, 9–11 December 2026). It shows who is in the room by organization type, issue area and attendance.

**Live site:** https://danno28.github.io/ai4si2026/ (available once GitHub Pages is switched on)

## How the protection works
The participant data is **encrypted** (AES-256-GCM; the key comes from the password via PBKDF2-SHA256 with 600,000 iterations). The page asks for the password and decrypts the data in the visitor's browser. Without the password, neither this repository nor the live site contains readable participant information.

**Never commit the password or the unencrypted participant file.**

## Files
| File | Purpose |
|---|---|
| `index.html` | The page: password screen and the interactive map (D3 v7 from cdnjs, fonts from Google Fonts). |
| `data.enc.js` | The encrypted participant data. |
| `encrypt.py` | Re-encrypts updated data into `data.enc.js`. |
| `robots.txt` | Asks search engines not to crawl the site (the page also carries `noindex`). |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are. |
| `.gitignore` | Keeps the unencrypted source file (`participants.json`, `not-for-github/`) out of the repository. |

The unencrypted `participants.json` is kept **outside** this repository, in a `not-for-github/` folder next to the repository folder.

## Publish with GitHub Pages
1. Settings → Pages → Build and deployment → *Deploy from a branch* → `main` / `/ (root)` → Save.
2. After a minute or two the site is live at https://danno28.github.io/ai4si2026/.
3. Share the link and the password through **separate** channels.

Note: GitHub Pages from a **private** repository needs a paid GitHub plan (Pro, Team or Enterprise). On a free plan the repository has to be public; that is safe for the participant data because it is only stored encrypted.

## Update the data or change the password
1. Edit `../not-for-github/participants.json`.
2. Install the dependency once: `pip install cryptography`.
3. From this folder, run `python encrypt.py ../not-for-github/participants.json`.
4. Enter the password twice. A new password changes it for everyone.
5. Commit and push the new `data.enc.js`. Pages redeploys automatically.

## Preview locally
```bash
python3 -m http.server 8000
```
Then open http://localhost:8000.

## What the protection does and does not do
- It keeps the participant list unreadable to anyone without the password, including search engines and people browsing the repository.
- Anyone with the password can see and copy everything, and a shared password cannot be withdrawn from one person. Change it (see above) if it leaks.
- A short or guessable password can be broken offline by a determined attacker. For anything more sensitive than a workshop participant list, use hosting with real sign-in (for example Cloudflare Access).
