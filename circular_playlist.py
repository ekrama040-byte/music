class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = self.tail = self.current = None
        self.size = 0

    def __len__(self):
        return self.size

    def __iter__(self):
        if self.head is None:
            return
        current = self.head
        while True:
            yield current.song
            current = current.next
            if current is self.head:
                break

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        for song in self:
            print(f"id:{song.song_id} title:{song.title} artist:{song.artist} album:{song.album} duration:{song.duration}")

    def total_duration(self):
        return sum(song.duration for song in self)

    def search_song(self, title):
        return [song for song in self if song.title.lower() == title.lower()]

    def next_song(self):
        if self.current is None:
            print("Playlist is empty")
            return None
        self.current = self.current.next
        return self.current.song

    def add_song(self, new_song):
        return self.insert_song(self.size, new_song)

    def insert_song(self, position, new_song):
        if position < 0 or position > self.size:
            return False
        for existing in self:
            if existing.song_id == new_song.song_id:
                raise ValueError("choose different id as id is already exist in the list")

        new_node = Node(new_song)
        if self.head is None:
            new_node.next = new_node
            self.head = self.tail = new_node
        elif position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = self.head
        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.next
            new_node.next = current.next
            current.next = new_node

        self.size += 1
        if self.current is None:
            self.current = new_node
        return True

    def remove_song(self, song_id):
        if self.head is None:
            return False

        prev, current = self.tail, self.head
        while current.song.song_id != song_id:
            prev, current = current, current.next
            if current is self.head:
                return False

        if self.size == 1:
            self.head = self.tail = self.current = None
        else:
            if self.current is current:
                self.current = current.next
            prev.next = current.next
            if current is self.head:
                self.head = current.next
            if current is self.tail:
                self.tail = prev

        current.next = None
        self.size -= 1
        return True

    def reverse_playlist(self):
        if self.size <= 1:
            return True
        prev, current = self.tail, self.head
        for _ in range(self.size):
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        self.head, self.tail = self.tail, self.head
        return True