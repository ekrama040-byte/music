import pytest 

from circular_playlist import Song, CircularLinkedList


def create_song(song_id, title="Song", duration=180):
    return Song(song_id, title, "Artist", "Album", duration)


def test_empty_playlist():
    playlist = CircularLinkedList()

    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current_song() is None
    assert len(playlist) == 0


def test_add_song():
    playlist = CircularLinkedList()
    song = create_song(1)

    assert playlist.add_song(song) is True
    assert playlist.head is song
    assert playlist.tail is song
    assert playlist.current is song
    assert song.next is song
    assert len(playlist) == 1


def test_add_multiple_songs():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.head is song1
    assert playlist.tail is song3
    assert song1.next is song2
    assert song2.next is song3
    assert song3.next is song1


def test_add_duplicate_song():
    playlist = CircularLinkedList()
    playlist.add_song(create_song(1))

    with pytest.raises(ValueError):
        playlist.add_song(create_song(1))


def test_insert_at_beginning():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.insert_song(0, song2)

    assert playlist.head is song2
    assert song2.next is song1
    assert playlist.tail.next is playlist.head


def test_insert_in_middle():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song3)
    playlist.insert_song(1, song2)

    assert song1.next is song2
    assert song2.next is song3
    assert song3.next is song1


def test_insert_at_end():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.insert_song(1, song2)

    assert playlist.tail is song2
    assert song1.next is song2
    assert song2.next is song1


def test_insert_invalid_position():
    playlist = CircularLinkedList()

    with pytest.raises(ValueError):
        playlist.insert_song(-1, create_song(1))

    with pytest.raises(ValueError):
        playlist.insert_song(1, create_song(2))

    assert len(playlist) == 0


def test_insert_duplicate_song():
    playlist = CircularLinkedList()
    playlist.add_song(create_song(1))

    with pytest.raises(ValueError):
        playlist.insert_song(1, create_song(1))


def test_search_song():
    playlist = CircularLinkedList()
    song = create_song(1, "Imagine")
    playlist.add_song(song)

    assert playlist.search_song("imagine") == [song]


def test_search_missing_song():
    playlist = CircularLinkedList()

    assert playlist.search_song("Unknown") == []


def test_next_song():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.add_song(song2)

    assert playlist.next_song() is song2


def test_circular_navigation():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.next_song() is song2
    assert playlist.next_song() is song3
    assert playlist.next_song() is song1


def test_circular_traversal_terminates():
    playlist = CircularLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    songs = list(playlist)

    assert len(songs) == 3
    assert songs == [song1, song2, song3]


def test_remove_first_song():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.remove_song(1)

    assert playlist.head is song2
    assert playlist.tail.next is playlist.head
    assert len(playlist) == 1


def test_remove_middle_song():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    assert playlist.remove_song(2) is True
    assert song1.next is song3
    assert song3.next is song1
    assert len(playlist) == 2


def test_remove_last_song():
    playlist = CircularLinkedList()
    song1 = create_song(1)
    song2 = create_song(2)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.remove_song(2)

    assert playlist.tail is song1
    assert playlist.tail.next is playlist.head


def test_remove_missing_song():
    playlist = CircularLinkedList()
    playlist.add_song(create_song(1))

    assert playlist.remove_song(99) is False
    assert len(playlist) == 1


def test_remove_only_song():
    playlist = CircularLinkedList()
    playlist.add_song(create_song(1))

    assert playlist.remove_song(1) is True
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None
    assert len(playlist) == 0


def test_reverse_playlist():
    playlist = CircularLinkedList()

    song1 = create_song(1)
    song2 = create_song(2)
    song3 = create_song(3)

    playlist.add_song(song1)
    playlist.add_song(song2)
    playlist.add_song(song3)

    playlist.reverse_playlist()

    assert playlist.head is song3
    assert playlist.tail is song1
    assert song3.next is song2
    assert song2.next is song1
    assert song1.next is song3


def test_reverse_empty_playlist():
    playlist = CircularLinkedList()

    assert playlist.reverse_playlist() is True
    assert playlist.head is None
    assert playlist.tail is None


def test_total_duration():
    playlist = CircularLinkedList()

    playlist.add_song(create_song(1, duration=100))
    playlist.add_song(create_song(2, duration=200))

    assert playlist.total_duration() == 300


def test_display_playlist(capsys):
    playlist = CircularLinkedList()
    playlist.add_song(create_song(1, "Imagine"))

    playlist.display_playlist()

    output = capsys.readouterr()
    assert "Imagine" in output.out


def test_invalid_duration():
    with pytest.raises(ValueError):
        create_song(1, duration=0)

    with pytest.raises(ValueError):
        create_song(2, duration=-10)

    with pytest.raises(ValueError):
        create_song(3, duration=2.5)

    with pytest.raises(ValueError):
        create_song(4, duration=True)