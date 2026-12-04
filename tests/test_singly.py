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