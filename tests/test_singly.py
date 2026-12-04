import pytest 
from model import Song
from singly_playlist import SinglyLinkedList

def setup():
    song_1= Song(1, "A" , "Artist" , "Album" , 180)
    song_2= Song(2, "B" , "Artist" , "Album" , 180)
    song_3= Song(3, "C" , "Artist" , "Album" , 180)
    pl = SonglyLinkedList()
    for song in (song_1 , song_2, song_3):
        pl.add_song(song)
    return pl,song_1,song_2,song_3

def test_empty():
    pl =SinglyLinkedList()
    assert pl.head is None and pl.tail is None and pl.current is None
    assert pl.current_song() is None
    assert pl.next_song() is None
    assert pl.remove_song(1) is False
    assert pl.total_duration() == 0

def test_add():
    pl,song_1,song_2,song_3 =setup()
    assert list(pl) == [song_1,song_2,song_3]
    assert pl.current_song() is song_1
    asser pl.tail.next is None

def test_add_rejects_bad_input():
    pl,song_1,song_2,song_3 =setup()
    with pytest.raises(ValueError):
        pl.add_song(Song(1,"Copy","X","Y",100))
    with pytest.raises(ValueError):
        Song(9,"Bad","X","Y",0)
    asert len(pl) == 3

