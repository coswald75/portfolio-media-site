# -*- coding: utf-8 -*-
"""Sample album module: the data shape the generator (build.py) consumes.

Each album module exposes ALBUM (metadata dict) and SONGS (list of dicts).
All content here is placeholder text.
"""

ALBUM = {
    "title": "Sample Album",
    "slug": "sample-album",
    "order": 1,
    "tagline": "Placeholder tagline",
    "blurb": "A placeholder album that shows the data shape used by the generator.",
    "cover": "/assets/sample-album/cover.jpg",
    "audio_prefix": "sample-album",
    "theme": {
        "--bg": "#101418",
        "--surface": "#171c22",
        "--ink": "#f2f4f7",
        "--link": "#7fb2ff",
    },
}

SONGS = [
    {
        "num": 1,
        "title": "Song One",
        "slug": "song-one",
        "kind": "song",
        "about": "Placeholder description of the song.",
        "thesis": "Placeholder one-sentence summary.",
        "facts": [("Form", "Placeholder"), ("Length", "0:00")],
        "blocks": [
            {"label": "Verse 1", "lines": ["Placeholder line one", "Placeholder line two"]},
        ],
        "moves": [{"label": "Step one", "text": "Placeholder explanation."}],
        "terms": [{"term": "placeholder term", "gloss": "Placeholder gloss."}],
        "questions": ["Placeholder question?"],
        "refs": [],
    },
]
