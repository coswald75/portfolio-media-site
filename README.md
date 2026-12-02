# Static media-site generator (snapshot)

**Read-only snapshot, archived, not maintained, not the live repository.**
Generated output, artwork, audio, album content and deployment configuration were removed;
only the generator and a placeholder sample album remain.

## What it does

A single-file Python static-site generator (`build.py`) that turns plain Python data modules (one per album)
into a complete static site: an index page, one page per album and per track, an about and privacy page,
Open Graph metadata, and a podcast RSS feed. Audio files are referenced from object storage (R2) by URL.

Supporting scripts:

* `assemble_episode.py` interleaves spoken intros and audio tracks into one MP3 with chapter markers and cover art (via `ffmpeg`).
* `youtube_build.py` generates per-track and per-album video descriptions from the same data.
* `worker.js` is a thin Cloudflare Worker that serves the static assets and redirects legacy URLs.

## Data model

Each album module exposes `ALBUM` (metadata and theme colors) and `SONGS` (list of records with lyrics, notes, terms and references).
See `sample_album.py` for the shape and `albums.py` for the registry.

## Stack

Python 3 standard library, HTML/CSS generated from templates in code, Cloudflare Workers and R2, ffmpeg.

## Usage (when content is supplied)

```
python3 build.py        # writes ./public
```
