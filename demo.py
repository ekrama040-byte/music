from model import Song
from singly_playlist import SinglyLinkedList
from doubly_playlist import DoublyLinkedList
from circular_playlist import CircularLinkedList


def build(playlist_class):
    pl = playlist_class()
    pl.add_song(Song(1, "A", "Artist One", "First Album", 180))
    pl.add_song(Song(2, "B", "Artist Two", "Second Album", 240))
    pl.add_song(Song(3, "C", "Artist Three", "Third Album", 200))
    return pl


def show(pl):
    order = " -> ".join(song.title for song in pl)
    print(f"  {order} | current: {pl.current_song().title} | total: {pl.total_duration()}s")


def delete_b_and_reverse(pl):
    while pl.current_song().title != "B":
        pl.next_song()
    pl.remove_song(2)
    print("  after deleting B:")
    show(pl)
    pl.reverse_playlist()
    print("  after reverse:")
    show(pl)


print("=== Singly ===")
pl = build(SinglyLinkedList)
pl.display_playlist()
show(pl)
pl.next_song()
pl.next_song()
print("  on C, next_song():", end=" ")
pl.next_song()
print("  still on:", pl.current_song().title)
delete_b_and_reverse(build(SinglyLinkedList))

print("\n=== Doubly ===")
pl = build(DoublyLinkedList)
show(pl)
pl.next_song()
print("  from B, next ->", pl.next_song().title)
print("  previous ->", pl.previous_song().title)
delete_b_and_reverse(pl)

print("\n=== Circular ===")
pl = build(CircularLinkedList)
show(pl)
pl.next_song()
pl.next_song()
print("  from C, next ->", pl.next_song().title)
delete_b_and_reverse(build(CircularLinkedList))

print("\n=== Rejected operations ===")
pl = build(DoublyLinkedList)
try:
    pl.add_song(Song(1, "Copy", "X", "Y", 100))
except ValueError as e:
    print("  duplicate id:", e)
try:
    Song(9, "Bad", "X", "Y", 0)
except ValueError as e:
    print("  bad duration:", e)
print("  insert at position 10:", pl.insert_song(10, Song(10, "Far", "X", "Y", 100)))
print("  remove missing id 99:", pl.remove_song(99))
print("  search 'b':", [song.title for song in pl.search_song("b")])