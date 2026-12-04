class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def __len__(self):
        return self.size

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.song
            current = current.next

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        for song in self:
            print(f"ID: {song.song_id}, Title: {song.title}, Artist: {song.artist}, Album: {song.album}, Duration: {song.duration} seconds")

    def total_duration(self):
        total = 0
        for song in self:
            total += song.duration
        return total

    def search_song(self, title):
        matches = []
        for song in self:
            if song.title.lower() == title.lower():
                matches.append(song)
        return matches

    def next_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        if self.current.next is None:
            print("End of playlist")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        if self.current.prev is None:
            print("Start of playlist")
            return self.current.song
        self.current = self.current.prev
        return self.current.song

    def add_song(self, new_song):
        return self.insert_song(self.size, new_song)

    def insert_song(self, position, new_song):
        if position < 0 or position > self.size:
            return False

        for existing in self:
            if existing.song_id == new_song.song_id:
                raise ValueError(f"the song already exist with the id:{new_song.song_id}")

        new_node = Node(new_song)
        if self.size == 0:
            self.head = self.tail = new_node
        elif position == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        elif position == self.size:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.next
            new_node.prev = current
            new_node.next = current.next
            current.next.prev = new_node
            current.next = new_node

        self.size += 1
        if self.current is None:
            self.current = new_node
        return True

    def remove_song(self, song_id):
        current = self.head
        while current is not None and current.song.song_id != song_id:
            current = current.next
        if current is None:
            return False
        if self.current is current:
            self.current = current.next or current.prev

        if current.prev is not None:
            current.prev.next = current.next
        else:
            self.head = current.next
        if current.next is not None:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
        current.next = current.prev = None
        self.size -= 1
        return True

    def reverse_playlist(self):
        if self.size <= 1:
            return True
        current = self.head
        old_head = self.head
        prev = None
        while current:
            temp = current.prev
            current.prev = current.next
            current.next = temp
            prev = current
            current = current.prev
        self.head = prev
        self.tail = old_head
        return True