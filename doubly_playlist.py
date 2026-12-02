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


    def unlink(self): 
        self.prev.next = self.next
        self.next.prev = self.prev
    
    def __len__(self):
        return self.size
    
    def current_song(self):
        return self.current
    
    # def __iter__(self):
    #     current=self.head.next
    #     while current is not self.head:
    #         yield current
    #         current=current.next
    def previous_song(self):
        return self.prev

    def display_playlist(self):
        if self.head is None:
            print("The Playlist is empty")
        else:
            current=self.head
            while(current==true):
                print(f"ID: {song.song_id}, Title: {song.title}, Artist: {song.artist}, Album: {song.album}, Duration: {song.duration} seconds")
            
    def total_duration(self):
        total=0
        for song in self:
            total+=song.duration
        return total

    def search_song(self,title):
        matches=[]
        current=self.head
        while current!=None:
            if  current.title.lower=song.title.lower:
                matches.append(song)
            current=current.next
        return matches
      
    def next_song(self):
        if self.head=None:
            return 
        
        else:
            if self.current.next is None:
                return 
            self.current=self.current.next
        return self.current
            
    def add_song(self,new_song):
        new_song=song(song_id, title, artist, album, duration)
        
        for existing in self:
            if existing.song_id==song_id:
                  raise ValueError("Song ID already exists in the playlist.")

        if self.head is None:
            self.head = new_song
        
        else:
            new_song.prev=self.tail
            self.tail.next=new_song
            self.tail=new_song
        self.size += 1

    def insert_song(self, position,song_id, title, artist, album, duration):
        self.position=position
        if position < 0 or position > self.size:
            return false
       
        for existing in self:
            if existing.song_id==new_song.song_id:
                return (f"the song already exist with the id:{new_song.song_id}")

        if self.head is None:
            self.head = new_song
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.next
            new_song.prev=current
            new_song.next=current.next
            current.next=new_song
            current.next.prev=new_song
        self.size +=1
    
    def remove_song(self, song_id):
        current = self.head
        while current is not None and current.song_id != song_id:
            current =current.next
        if current.prev !=None:
            current.prev = current.next
        else:
            self.head = current.next
        if current.next!=None:
            current.next.prev=current.prev
            
    def reverse_song(self):
        current=self.head
        while current:
            temp=current.prev
            current.prev=current.next
            current.next=temp
            current=current.prev

        

    

