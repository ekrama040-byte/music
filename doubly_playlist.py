class song:
def __init__(self, song_id, title, artist, album, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current=None
        self.size=0


    def unlink(node): 
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def __len__(self):
        return self.size
    
    # def __iter__(self):
    #     current=self.head.next
    #     while current is not self.head:
    #         yield current
    #         current=current.next

    def display_playlist(self):
        if self.head is None:
            print("The Playlist is empty")
        else:
            current=self.head
            while(current==true):
                print(f"ID: {song.song_id}, Title: {song.title}, Artist: {song.artist}, Album: {song.album}, Duration: {song.duration} seconds")
            
      