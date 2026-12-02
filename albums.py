# -*- coding: utf-8 -*-
"""Aggregate every album into one ALBUMS list for the generator.

Each album module exposes ALBUM (metadata dict) and SONGS (list). Here we
attach the songs to the album record and sort by display `order`.
"""

import sample_album

_MODULES = [sample_album]

ALBUMS = sorted(
    [{**m.ALBUM, "songs": m.SONGS} for m in _MODULES],
    key=lambda a: a.get("order", 99),
)
