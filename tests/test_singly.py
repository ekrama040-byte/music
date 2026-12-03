import pytest
from singly_playlist import Song, SinglyLinkedList

def create_song(song_id, title="Song", duration=180):
    return Song(song_id, title, "Artist", "Album", duration)


def test_initialization():
    playlist = SinglyLinkedList()

    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None
    assert len(playlist) == 0

def test_add_song():
    playlist = SinglyLinkedList()

    song1 = create_song(1, "Song A")
    song2 = create_song(2, "Song B")

    assert playlist.add_song(song1) is True
    assert playlist.add_song(song2) is True

    assert len(playlist) == 2
    assert playlist.head is song1
    assert playlist.tail is song2
    assert song1.next is song2
    assert song2.next is None


def test_duplicate_song():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1, "Song A"))

    with pytest.raises(ValueError):
        playlist.add_song(create_song(1, "Song B"))

    assert len(playlist) == 1


def test_insert_beginning():
    playlist = SinglyLinkedList()

    song1 = create_song(1, "Song A")
    song2 = create_song(2, "Song B")

    playlist.add_song(song1)

    assert playlist.insert_song(0, song2) is True

    assert playlist.head is song2
    assert song2.next is song1
    assert playlist.tail is song1
    assert len(playlist) == 2

def test_insert_middle():
    playlist = SinglyLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song3)

    assert playlist.insert_song(1, song2) is True

    assert [song.song_id for song in playlist] == [1, 2, 3]

def test_insert_end():
    playlist = SinglyLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)

    assert playlist.insert_song(1, song2) is True

    assert playlist.tail is song2
    assert song1.next is song2
    assert song2.next is None


def test_invalid_position():
    playlist = SinglyLinkedList()

    song = create_song(1)

    assert playlist.insert_song(-1, song) is False
    assert playlist.insert_song(1, song) is False

    assert len(playlist) == 0

def test_search_song():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1, "Hello"))
    playlist.add_song(create_song(2, "Perfect"))

    result = playlist.search_song("hello")

    assert len(result) == 1
    assert result[0].song_id == 1

def test_search_missing_song():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1, "Hello"))

    assert playlist.search_song("Unknown") == []

def test_next_song():
    playlist = SinglyLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.add_song(song2)

    assert playlist.current_song() is song1

    assert playlist.next_song() is song2

    assert playlist.next_song() is None


def test_remove_song():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1))
    playlist.add_song(create_song(2))
    playlist.add_song(create_song(3))

    assert playlist.remove_song(2) is True

    assert [song.song_id for song in playlist] == [1, 3]
    assert len(playlist) == 2


# 12. Test removing the head
def test_remove_head():
    playlist = SinglyLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.add_song(song2)

    assert playlist.remove_song(1) is True

    assert playlist.head is song2
    assert len(playlist) == 1


# 13. Test removing the tail
def test_remove_tail():
    playlist = SinglyLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.add_song(song2)

    assert playlist.remove_song(2) is True

    assert playlist.tail is song1
    assert playlist.tail.next is None


# 14. Test removing nonexistent song
def test_remove_missing_song():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1))

    assert playlist.remove_song(99) is False
    assert len(playlist) == 1


# 15. Test reversing playlist
def test_reverse_playlist():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1))
    playlist.add_song(create_song(2))
    playlist.add_song(create_song(3))

    assert playlist.reverse_playlist() is True

    assert [song.song_id for song in playlist] == [3, 2, 1]

    assert playlist.head.song_id == 3
    assert playlist.tail.song_id == 1
    assert playlist.tail.next is None



def test_reverse_empty_playlist():
    playlist = SinglyLinkedList()

    assert playlist.reverse_playlist() is True

    assert playlist.head is None
    assert playlist.tail is None

def test_total_duration():
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1, duration=120))
    playlist.add_song(create_song(2, duration=180))
    playlist.add_song(create_song(3, duration=200))

    assert playlist.total_duration() == 500

def test_current_song():
    playlist = SinglyLinkedList()

    song1 = create_song(1)

    playlist.add_song(song1)

    assert playlist.current_song() is song1

def test_display_playlist(capsys):
    playlist = SinglyLinkedList()

    playlist.add_song(create_song(1, "Hello"))

    playlist.display_playlist()

    captured = capsys.readouterr()

    assert "Hello" in captured.out
    assert "Artist" in captured.out

def test_invalid_duration():

    with pytest.raises(ValueError):
        Song(1, "Song", "Artist", "Album", 0)

    with pytest.raises(ValueError):
        Song(2, "Song", "Artist", "Album", -10)

    with pytest.raises(ValueError):
        Song(3, "Song", "Artist", "Album", True)
