from model import Song
from singly_playlist import SinglyLinkedList
from doubly_playlist import DoublyLinkedList
from circular_playlist import CircularLinkedList


def new_playlist(kind):
    pl = kind()
    pl.add_song(Song(1, "A", "Artist One", "Album One", 180))
    pl.add_song(Song(2, "B", "Artist Two", "Album Two", 240))
    pl.add_song(Song(3, "C", "Artist Three", "Album Three", 200))
    return pl

def show(pl):
    titles="->".join(song.title for song in pl)
    print (f"{titles} (current : {pl.current_song().title}, total: {pl.total_duration()}s)")

def delete_b_then_reverse(pl):
    pl.next_song()            # A -> B, so B is selected
    pl.remove_song(2)         # delete B  <- check this line
    show(pl)
    pl.reverse_playlist()
    show(pl)
    
print("Singly")
pl = new_playlist(SinglyLinkedList)
show(pl)
pl.next_song()
pl.next_song()                          # now on C
pl.next_song()                          # prints "End of playlist"
print("  still on", pl.current_song().title)
delete_b_then_reverse(new_playlist(SinglyLinkedList))

print("\nDoubly")
pl = new_playlist(DoublyLinkedList)
show(pl)
pl.next_song()                       
print("  next ->", pl.next_song().title)
print("  previous ->", pl.previous_song().title)
delete_b_then_reverse(new_playlist(DoublyLinkedList))

print("\nCircular")
pl = new_playlist(CircularLinkedList)
show(pl)
pl.next_song()
pl.next_song()                         
print("  next ->", pl.next_song().title)
delete_b_then_reverse(new_playlist(CircularLinkedList))



