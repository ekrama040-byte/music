class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration , int) or isinstance(duration ,bool ) or duration <=0:
            raise ValueError ("Duration must be integer and positive")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.next = None
        
class CircularLinkedList:
    def __init__ (self):
        self.head=self.tail=self.current=None
        self.size=0
    def __len__(self):
        return self.size

    def __iter__(self):
        if self.head is None:
            return 

        current=self.head
        while True:
            yield current
            current = current.next
            if current is self.head:
                break

    def current_song(self):
        return self.current
    
    def display_playlist(self):
        if self.head is None:
            return None
        for song in self:
            print(f"id:{song.song_id} title:{song.title} artist:{song.artist} duration:{song.duration}")

    def total_duration(self):
        return sum(song.duration for song in self)

    def search_song(self,title):
        return [song for song in self if song.title.lower()== title.lower()]
    def next_song(self):
        if self.head is None:
            return None
        if self.current is None:
            self.current = self.head

        else:
            self.current = self.current.next
        return self.current

    def add_song(self,new_song):
        for existing in self:
            if existing.song_id == new_song.song_id:
                raise ValueError ("Song ID already exist in the playlist. ")
        new_song.next = None
        if self.head is None:
            self.head=self.tail=self.current=new_song
            new_song.next=self.head
        else:
            new_song.next=self.head
            self.tail.next=new_song
            self.tail=new_song

        self.size+=1
        return True
    
    def insert_song(self,position,new_song):
        if position < 0 or position > self.size:
            raise ValueError("position must be between o and size of the linked list")
        for existing in self:
            if existing.song_id==new_song.song_id:
                raise ValueError ("choose different id as id is already exist in the list")
               
        if self.head is None or position == self.size:
            return self.add_song(new_song)

        if position == 0:
            new_song.next=self.head
            self.head=new_song 
            self.tail.next=self.head
        else:
            current=self.head
            for _ in range (position -1):
                current = current.next
            new_song.next=current.next
            current.next=new_song
        self.size +=1
        return True
    
    def remove_song(self,song_id):
        if self.head is None:
            return False
        
        prev,current=self.tail,self.head
        while current.song_id != song_id:
            prev,current =current,current.next
            if current == self.head:
                return False
            
        if self.size==1:
            self.head=self.tail=self.current=None

        else:
            if self.current is current:
                self.current = current.next
            prev.next=current.next
            if current is self.head:
                self.head=current.next
            if current is self.tail:
                self.tail=prev
                
        current.next=None    
        self.size -=1
        return True
    
    def reverse_playlist(self):
        if self.size<=1:
            return True
        prev,current=self.tail,self.head
        for _ in range(self.size):
            temp=current.next
            current.next=prev
            prev = current
            current=temp
        self.head,self.tail=self.tail,self.head
        return True
            



        
        

    
