# Music Playlist Engine – Report

**Course:** Data Structures and Algorithms
**Name:** EKRAM AHMED 

## 1. What I built

basically, I have built a music playlist in Python using three kinds of linked list:

- **Singly linked list**: each song knows only the next song.
- **Doubly linked list**: each song knows the next song and the previous song.
- **Circular linked list**: like the singly list, but the last song points back to the first.

Each song has an attribute of (ID, title, artist, album, duration) and  a `Song` object in `model.py`. in my file structure .
Each list wraps every song in a `Node`, which holds the song and its links.
Every list keeps four things up to date: `head` (first song), `tail` (last song),
`current` (selected song) and `size` (number of songs).

I did not use Python lists or dictionaries to store the playlist. Everything is done
by following links from node to node.

## 2. How the lists look

```
Singly      [A] -> [B] -> [C] -> None

Doubly      None <- [A] <-> [B] <-> [C] -> None

Circular    [A] -> [B] -> [C]
             ^              |
             +--------------+
```

In the singly and doubly lists the end points to `None`, so the playlist stops at C.
In the circular list C points back to A, so the playlist goes round and round.

### Example: deleting B while B is selected

```
Before:   A -> B -> C        selected: B

1. Find B, and remember the song before it (A).
2. B is selected, so select the song after it:   selected: C
3. Make A skip over B:        A -> C
4. Cut B's link:              B -> None

After:    A -> C             selected: C
```

In the doubly list I also set `C.prev = A`, so the backward links stay correct.
If the deleted song has no song after it, the song before it is selected instead.
In the circular list the song after the last one is the first one, so deleting a
selected last song selects the first song.

### Example: reversing

```
Before:   A -> B -> C
After:    C -> B -> A
```

I walk through the list once and turn every arrow around, then swap `head` and `tail`.
The songs themselves never move, only the arrows change. Because of that, the
selected song stays selected after reversing.

## 3. How fast is each operation?

**n** is the number of songs.

- **O(1)** means the work does not depend on how many songs there are (one step).
- **O(n)** means the work grows with the number of songs (it visits every song).

| Operation | Singly | Doubly | Circular | Why |
|---|---|---|---|---|
| add_song | O(n) | O(n) | O(n) | checks every song for a duplicate ID first |
| insert_song | O(n) | O(n) | O(n) | duplicate check, plus walking to the position |
| remove_song | O(n) | O(n) | O(n) | has to find the song |
| search_song | O(n) | O(n) | O(n) | looks at every title |
| current_song | O(1) | O(1) | O(1) | `current` is already stored |
| next_song | O(1) | O(1) | O(1) | follows one `next` arrow |
| previous_song | – | O(1) | – | follows one `prev` arrow |
| display_playlist | O(n) | O(n) | O(n) | prints every song |
| total_duration | O(n) | O(n) | O(n) | adds every song |
| reverse_playlist | O(n) | O(n) | O(n) | turns every arrow once |

**Extra memory:** every operation uses only a few variables while running, so O(1),
except `search_song`. It returns the matching songs in a list, so it needs space
for the k matches, O(k).

**Things to know about these numbers:**

- Adding at the end would be one step, because `tail` is stored. It becomes O(n)
  only because the duplicate-ID check has to look at every song (sets and
  dictionaries are not allowed).
- `previous_song` is only in the doubly list. A singly or circular list has no
  backward arrow, so going back would mean starting again from the head, O(n).

## 4. Memory

Every arrow (link) takes 8 bytes on a normal 64-bit computer.

| List | Arrows in each node |
|---|---|
| Singly | 1 (`next`) |
| Doubly | 2 (`prev`, `next`) |
| Circular | 1 (`next`) |

So a doubly node uses 8 bytes more than the others. For 10,000 songs that is about
80 KB extra, which is very small. The songs themselves take the same space in all three.

## 5. Testing

I tested everything with pytest. The tests are in the `tests` folder and run with
`python -m pytest -v`.

| File | Tests | Result |
|---|---|---|
| test_singly.py | 26 | all passed |
| test_doubly.py | 12 | all passed |
| test_circular.py | 14 | all passed |
| **Total** | **52** | **all passed** |

The tests check, for every list:

- an empty playlist and a playlist with one song
- adding and inserting at the start, middle and end
- rejecting a duplicate ID, a bad duration and a bad position
- removing the first, middle, last and only song, and a song that does not exist
- what gets selected when the selected song is deleted
- search ignoring upper and lower case, total duration and display
- reversing, while keeping the selected song
- the full example from the assignment: 620 s, delete B, 380 s, reverse to C, A

Each list also has its own checks:

- **Singly:** the last song points to `None`, and "next" at the end stays on the last song.
- **Doubly:** reading the list backwards gives the same songs in reverse order after
  every change, and "previous" at the start stays on the first song.
- **Circular:** the last song always points back to the first, "next" goes from C to A,
  and display, search and total stop after one full loop instead of running forever.

The demo (`python demo.py`) prints the same results as the example in the assignment.

## 6. Comparing the three lists

| | Singly | Doubly | Circular |
|---|---|---|---|
| Arrows per node | 1 | 2 | 1 |
| Go to next song | 1 step, stops at end | 1 step, stops at end | 1 step, wraps to first |
| Go to previous song | must start again from head | 1 step | must start again from head |
| Good for | playing straight through | playlist with a back button | repeat-all mode |

**My choice for a playlist with a back button: the doubly linked list.**

Every node remembers the song before it, so going back is a single step. In the other
two lists, going back means walking from the first song again, which gets slower as
the playlist grows. The price is one extra arrow per node (8 bytes), which is small.
The only extra work is that every insert and delete must update both arrows,
`next` and `prev`. If I also wanted repeat-all, I could make the doubly list circular
by pointing the last song to the first and the first song back to the last.