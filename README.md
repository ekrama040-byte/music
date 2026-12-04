# Music Playlist Engine

A playlist engine built with three linked lists, written from scratch in Python:
singly linked, doubly linked and circular singly linked.

Each playlist stores songs and keeps track of the selected song. You can add,
insert, remove, search, move between songs and reverse the playlist.
There is no audio or user interface, only the playlist logic.

## Files

```
tests/                  Tests for all three playlists
circular_playlist.py   Circular playlist (wraps from the last song to the first)
demo.py                Runs the example from the assignment
doubly_playlist.py              Doubly linked playlist (can also go back)
model.py               Song class (id, title, artist, album, duration)
singly_playlist.py              Singly linked playlist
Report.md               result analyzing regarding to the complexity
README.md                a clarification about the structure and how to run 
```

## What you need

- Python 3.8 or newer
- pytest, for the tests:

```bash
pip install pytest
```

## How to run

Run these from the project folder.

Demo:

```bash
python demo.py
```

Tests:

```bash
python -m pytest -v
```

## Example

```python
from model import Song
from doubly import DoublyLinkedList

playlist = DoublyLinkedList()
playlist.add_song(Song(1, "A", "Artist", "Album", 180))
playlist.add_song(Song(2, "B", "Artist", "Album", 240))

playlist.next_song()         
playlist.previous_song()      
playlist.display_playlist()
print(playlist.total_duration())   
```

## Notes

- Song IDs must be unique in a playlist, and duration must be a positive whole number.
  Breaking either rule raises a `ValueError`.
- An insert position outside the playlist, or an ID that isn't there, returns `False`.
  The playlist is not changed.
- In the singly and doubly playlists, moving past either end keeps the current song.
  The circular playlist moves from the last song back to the first.
