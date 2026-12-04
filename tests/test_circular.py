import pytest
from model import Song
from circular_playlist import CircularLinkedList


def setup():
    a = Song(1, "A", "Artist", "Album", 180)
    b = Song(2, "B", "Artist", "Album", 240)
    c = Song(3, "C", "Artist", "Album", 200)
    pl = CircularLinkedList()
    for s in (a, b, c):
        pl.add_song(s)
    return pl, a, b, c


def is_circle(pl):
    # the tail must point back to the head
    return pl.tail.next is pl.head


def test_empty():
    pl = CircularLinkedList()
    assert pl.head is None and pl.tail is None and pl.current is None
    assert pl.current_song() is None
    assert pl.next_song() is None
    assert pl.remove_song(1) is False
    assert pl.total_duration() == 0
    assert list(pl) == []


def test_add():
    pl, a, b, c = setup()
    assert list(pl) == [a, b, c]
    assert pl.current_song() is a
    assert is_circle(pl)


def test_one_song_points_to_itself():
    pl = CircularLinkedList()
    pl.add_song(Song(1, "A", "X", "Y", 100))
    assert pl.head.next is pl.head


def test_add_rejects_bad_input():
    pl, a, b, c = setup()
    with pytest.raises(ValueError):
        pl.add_song(Song(1, "Copy", "X", "Y", 100))     # duplicate id
    with pytest.raises(ValueError):
        Song(9, "Bad", "X", "Y", 0)                     # bad duration
    assert len(pl) == 3


def test_insert():
    pl, a, b, c = setup()
    d, e, f = (Song(i, t, "X", "Y", 100) for i, t in ((4, "D"), (5, "E"), (6, "F")))
    pl.insert_song(0, d)          # head
    pl.insert_song(2, e)          # middle
    pl.insert_song(5, f)          # tail
    assert list(pl) == [d, a, e, b, c, f]
    assert pl.current_song() is a
    assert is_circle(pl)


def test_insert_bad_position():
    pl, a, b, c = setup()
    d = Song(4, "D", "X", "Y", 100)
    assert pl.insert_song(-1, d) is False
    assert pl.insert_song(10, d) is False
    assert list(pl) == [a, b, c]


def test_remove_head_middle_tail():
    pl, a, b, c = setup()
    pl.add_song(Song(4, "D", "X", "Y", 100))
    pl.remove_song(1)             # head
    pl.remove_song(3)             # middle
    pl.remove_song(4)             # tail
    assert list(pl) == [b]
    assert is_circle(pl)


def test_remove_missing_and_only():
    pl, a, b, c = setup()
    assert pl.remove_song(99) is False
    for i in (1, 2, 3):
        pl.remove_song(i)
    assert pl.head is None and pl.tail is None and pl.current is None


def test_remove_current():
    pl, a, b, c = setup()
    pl.next_song()                # on B
    pl.remove_song(2)
    assert pl.current_song() is c # successor
    pl.remove_song(3)
    assert pl.current_song() is a # tail's successor is the head


def test_next_wraps_around():
    pl, a, b, c = setup()
    assert pl.next_song() is b
    assert pl.next_song() is c
    assert pl.next_song() is a          # C -> A


def test_loops_stop():
    # if a loop never stopped, these would hang or give too many songs
    pl, a, b, c = setup()
    assert len(list(pl)) == 3
    assert pl.total_duration() == 620
    assert pl.search_song("b") == [b]
    assert pl.search_song("none") == []


def test_display(capsys):
    pl, a, b, c = setup()
    pl.display_playlist()
    out = capsys.readouterr().out
    assert out.count("title:") == 3     # each song printed once


def test_reverse():
    pl, a, b, c = setup()
    pl.next_song()                
    pl.reverse_playlist()
    assert list(pl) == [c, b, a]
    assert pl.current_song() is b
    assert is_circle(pl)


def test_brief_example():
    pl, a, b, c = setup()
    pl.next_song()
    pl.remove_song(2)
    assert list(pl) == [a, c] and pl.current_song() is c
    assert pl.total_duration() == 380
    pl.reverse_playlist()
    assert list(pl) == [c, a] and pl.current_song() is c