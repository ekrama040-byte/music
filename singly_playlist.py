class song:
    def __init__(self, song_id, title, artist, album, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.next = None
       
        if isinstance(duration,int)and duration > 0:
            self.duration = duration
        else:
            raise ValueError("Duration must be a positive integer.")

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current=None
        self.size=0

    def __len__(self):
        return self.size
    
    def __iter__(self):
        current=self.head
        while current is not None:
            yield current
            current=current.next

    def display_playlist(self):
        if self.head is None:
            print("The Playlist is empty")
        else:
            print("Playlist:")
            for song in self:
                print(f"ID: {song.song_id}, Title: {song.title}, Artist: {song.artist}, Album: {song.album}, Duration: {song.duration} seconds")
            
    
    def total_duration(self):
        total=0
        for song in self:
            total+=song.duration
        return total
    
    def search_song(self, title):
        matches=[]
        for song in self:
            if song.title.lower()==title.lower():
                matches.append(song)
        if matches:
            return matches
        print("Song not found in the playlist.")
        return None

    def current_song(self):
        return self.current

    def next_song(self):
        if self.current is None:
            print("The Playlist is empty.")
        elif self.current.next is None:
            print("you have reached the end of the playlist.")
        else:
            self.current=self.current.next
        return self.current

    def add_song(self,new_song):
        new_song=song(song_id, title, artist, album, duration)
        
        for existing in self:
            if existing.song_id==song_id:
                  raise ValueError("Song ID already exists in the playlist.")

        if self.head is None:
            self.head = new_song
            self.tail = new_song
            self.current = new_song
        else:
            self.tail.next=new_song
            self.tail=new_song
           
        self.size += 1

    def insert_song(self, position,new_song):
        self.position=position
        if position < 0 or position > self.size:
            raise ValueError("position must be between 0 and the size of the playlist.")
        new_song=song(song_id, title, artist, album, duration) 
        for existing in self:
            if existing.song_id==new_song.song_id:
                return (f"the song already exist with the id:{new_song.song_id}")

        if self.head is None:
                self.head = new_song
                self.tail = new_song
                self.current = new_song
            
        elif position == 0:
            new_song.next = self.head
            self.head = new_song
        elif position == self.size:
            self.tail.next = new_song
            self.tail = new_song
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.next
            new_song.next = current.next
            current.next = new_song
        self.size +=1
    def remove_song(self,song_id):
        
        for existing in self:
            if (existing.song_id!=song_id):
                return "the id that you're looking to remove isn't exist"
            else:
                current = self.head
                while current is not
                    current = current.next
                    if(existing.song_id==song_id):
                        return current
                        
                current.next=current.next.next
    # def remove_song(self, song_id):
    #     if self.head is None:
    #         return "the playlist is empty"

    #     if self.head.song_id == song_id:
    #         if self.current == self.head:
    #             self.current = self.head.next
    #         self.head = self.head.next
    #         self.size -= 1
    #         return
        
    #     current=self.head
    #     while current.next is not None:
    #         if current.next.song_id == song_id:
    #             if self.current == current.next:
    #                 self.current = current.next.next if current.next.next is not None else current
    #             if current.next == self.tail:
    #                 self.tail = current
    #             self.size -=1
    #             current.next=current.next.next
    #             return 
    #         current=current.next
    #     return "the id that you're looking to remove isn't exist"
    
    def remove_song(self, song_id):
        prev, current = None, self.head
        while current is not None and current.song_id != song_id:
            prev, cur = cur, cur.next
            if cur is None:
                return False 
            if prev is None:
                self.head = cur.next 
            else:
                prev.next = cur.next 
            self.size -= 1
            return True
                

                


