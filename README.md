# Segue demo collection

What [Segue](https://github.com/NIH-Industries/segue-apple) plays until it's told where your own music is. Who made each track, and
its licence, is in [credits.json](credits.json) and on [the site](https://nih-industries.github.io/segue-demo).

**Don't copy this for your own collection.** It's public because its music is free to share. Keep yours behind a password or a key.

## Changing it

1. Change what's in `music/`, and `credits.json` to match. CC0 or CC BY only, confirmed by whoever made it
2. `./credits.py`
3. `bin/publish-demo` from segue-apple, given this folder. Never `segue scan` and `segue publish` alone, which would replace your
   own library and then publish it

The music is under the licences given for each track. Everything else is CC0.
