# Say it, see it

An installable web app for practising everyday words and phrases by seeing, hearing and repeating them.
Plain HTML, no build tools. After any change run `python3 build.py`, which renews `sw.js` so installed copies update.

- Cards, photos and progress are kept on the device. Nothing is sent to a server by the app.
- Changes to cards, pictures and settings sit behind an admin PIN kept on the device. It prevents accidental changes; it is not strong security.
- On Android, word checking uses the browser's own speech recognition, which may process audio online.
- Font: Andika (SIL Open Font License, see `fonts/LICENSE.txt`). Built-in photos are AI-generated.
