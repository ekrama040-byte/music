import pytest
from model import Song
from doubly_playlist import DoublyLinkedList


def setup():
    song_1 = Song(1, "A", "Teddy Afro", "Ethiopia", 180)
    song_2 = Song(2, "B", "Aster Aweke", "Kabu", 240)
    song_3 = Song(3, "C", "Mahmoud Ahmed", "Ere Mela Mela", 200)
    pl = DoublyLinkedList()
    for song in (song_1, song_2, song_3):
        pl.add_song(song)
    return pl, song_1, song_2, song_3


def backwards(pl):
    songs, node = [], pl.tail
    while node:
        songs.append(node.song)
        node = node.prev
    return songs


def links_ok(pl):
    return backwards(pl) == list(pl)[::-1]


def test_empty():
    pl = DoublyLinkedList()
    assert pl.head is None and pl.tail is None and pl.current is None
    assert pl.current_song() is None
    assert pl.next_song() is None
    assert pl.previous_song() is None
    assert pl.remove_song(1) is False
    assert pl.total_duration() == 0


def test_add():
    pl, song_1, song_2, song_3 = setup()
    assert list(pl) == [song_1, song_2, song_3]
    assert pl.current_song() is song_1
    assert pl.head.prev is None and pl.tail.next is None
    assert links_ok(pl)


def test_add_rejects_bad_input():
    pl, song_1, song_2, song_3 = setup()
    with pytest.raises(ValueError):
        pl.add_song(Song(1, "Copy", "Gigi", "Gigi", 100))
    with pytest.raises(ValueError):
        Song(9, "Bad", "Tilahun Gessesse", "Tizita", 0)
    assert len(pl) == 3


def test_insert():
    pl, song_1, song_2, song_3 = setup()
    song_4 = Song(4, "D", "Tilahun Gessesse", "Tizita", 100)
    song_5 = Song(5, "E", "Gigi", "Gigi", 100)
    song_6 = Song(6, "F", "Mulatu Astatke", "Ethio Jazz", 100)
    pl.insert_song(0, song_4)
    pl.insert_song(2, song_5)
    pl.insert_song(5, song_6)
    assert list(pl) == [song_4, song_1, song_5, song_2, song_3, song_6]
    assert pl.current_song() is song_1
    assert links_ok(pl)


def test_insert_bad_position():
    pl, song_1, song_2, song_3 = setup()
    song_4 = Song(4, "D", "Tilahun Gessesse", "Tizita", 100)
    assert pl.insert_song(-1, song_4) is False
    assert pl.insert_song(10, song_4) is False
    assert list(pl) == [song_1, song_2, song_3]


def test_remove_head_middle_tail():
    pl, song_1, song_2, song_3 = setup()
    pl.add_song(Song(4, "D", "Tilahun Gessesse", "Tizita", 100))
    pl.remove_song(1)
    pl.remove_song(3)
    pl.remove_song(4)
    assert list(pl) == [song_2]
    assert pl.head is pl.tail
    assert links_ok(pl)


def test_remove_missing_and_only():
    pl, song_1, song_2, song_3 = setup()
    assert pl.remove_song(99) is False
    for i in (1, 2, 3):
        pl.remove_song(i)
    assert pl.head is None and pl.tail is None and pl.current is None


def test_remove_current():
    pl, song_1, song_2, song_3 = setup()
    pl.next_song()
    pl.remove_song(2)
    assert pl.current_song() is song_3
    pl.remove_song(3)
    assert pl.current_song() is song_1


def test_next_and_previous():
    pl, song_1, song_2, song_3 = setup()
    assert pl.next_song() is song_2
    assert pl.next_song() is song_3
    assert pl.next_song() is song_3
    assert pl.previous_song() is song_2
    assert pl.previous_song() is song_1
    assert pl.previous_song() is song_1


def test_search_total_display(capsys):
    pl, song_1, song_2, song_3 = setup()
    assert pl.search_song("b") == [song_2]
    assert pl.search_song("none") == []
    assert pl.total_duration() == 620
    pl.display_playlist()
    out = capsys.readouterr().out
    assert "Title: A" in out and "Title: C" in out


def test_reverse():
    pl, song_1, song_2, song_3 = setup()
    pl.next_song()
    pl.reverse_playlist()
    assert list(pl) == [song_3, song_2, song_1]
    assert pl.current_song() is song_2
    assert pl.previous_song() is song_3
    assert links_ok(pl)


def test_brief_example():
    pl, song_1, song_2, song_3 = setup()
    pl.next_song()
    pl.remove_song(2)
    assert list(pl) == [song_1, song_3] and pl.current_song() is song_3
    assert pl.total_duration() == 380
    pl.reverse_playlist()
    assert list(pl) == [song_3, song_1] and pl.current_song() is song_3