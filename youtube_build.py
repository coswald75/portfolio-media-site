# -*- coding: utf-8 -*-
"""Generate YouTube descriptions from the same album data that builds the site
(the 'clone the website onto YouTube' step). Per-song + full-album descriptions
pulled from lyrics/references/study-layer. Video rendering is a later stage."""
import sys, importlib, os

SITE = "https://example.com"
MODS = {  # album-slug -> module name
    "sample-album": "sample_album",
}

def song_desc(album, s):
    L = []
    L.append(f"{s['title']} — Media Site (Official Lyric Video)")
    L.append("")
    L.append(s.get("about") or s.get("thesis") or "")
    L.append("")
    if s.get("refs"):
        L.append("\U0001F4D6 References: " + " · ".join(s["refs"]))
    terms = s.get("terms") or []
    if terms:
        L.append("")
        L.append("\U0001F511 In this song:")
        for t in terms[:3]:
            L.append(f"• {t['term']} — {t['gloss']}")
    disc = s.get("discussion") or s.get("questions") or []
    if disc:
        L.append("")
        L.append("\U0001F4AC Discussion: " + disc[0])
    L.append("")
    L.append(f"\U0001F310 Lyrics, references & study notes: {SITE}/{album['slug']}/{s['slug']}")
    L.append(f"▶ Subscribe: https://youtube.com/@example\n▶ Full album playlist: [PLAYLIST URL]")
    L.append("\U0001F3A7 Stream everywhere (Spotify/Apple): [SMART LINK]")
    L.append("")
    tag = "".join(w.capitalize() for w in album['title'].split())
    L.append(f"#MediaSite #{tag} #Music #Lyrics")
    return "\n".join([x for x in L if x is not None]).strip()

def album_desc(album):
    L = [f"{album['title']} — Full Album (Media Site)", "", album.get("blurb","").strip(), "",
         "Tracklist:"]
    for s in album["songs"]:
        L.append(f"[TIME]  {s['num']}. {s['title']}")
    L += ["", f"\U0001F310 Lyrics, references & full study notes for every song: {SITE}/{album['slug']}/",
          "\U0001F3A7 Stream everywhere: [SMART LINK]", "",
          "Original songs with lyrics and notes.",
          "#MediaSite #FullAlbum #Music"]
    return "\n".join(L).strip()

slug = sys.argv[1] if len(sys.argv) > 1 else "sample-album"
m = importlib.import_module(MODS[slug])
album = {**m.ALBUM, "songs": m.SONGS}
out = os.path.join("_youtube_build", slug)
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "_ALBUM.txt"), "w") as f: f.write(album_desc(album))
for s in album["songs"]:
    with open(os.path.join(out, f"{s['num']:02d}-{s['slug']}.txt"), "w") as f:
        f.write(song_desc(album, s))
print(f"wrote {len(album['songs'])} song descriptions + 1 album description to _youtube_build/{slug}/\n")
print("="*70, "\nSAMPLE — track 2:\n", "="*70, sep="")
print(song_desc(album, album["songs"][1]))
