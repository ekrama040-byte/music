class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration,int) or  isinstance(duration, bool) or duration <= 0:
            raise ValueError("Duration  must be a postive number")
        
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

    def __len__(self):
        return self.size
    
    def __iter__(self):
        current=self.head
        while current is not None:
            yield current
            current=current.next
    
    def current_song(self):
        return self.current  

    def display_playlist(self):
        if self.head is None:
            return None
        else:
            current=self.head
            while(current):
                print(f"ID: {current.song_id}, Title: {current.title}, Artist: {current.artist}, Album: {current.album}, Duration: {current.duration} seconds")
                current = current.next
            
    def total_duration(self):
        total=0
        for song in self:
            total+=song.duration
        return total

    def search_song(self,title):
        matches=[]
        current=self.head
        while current!=None:
            if  current.title.lower() == title.lower():
                matches.append(current)
            current=current.next
        return matches
      
    def next_song(self):
        if self.head is None or self.current is None:
            return None
        
        else:
            if self.current.next is None:
                return None
            self.current=self.current.next
        return self.current
    
    def previous_song(self):
        if self.head is None or self.current is None:
            return None
        else:
            if self.current.prev is not None:
                self.current = self.current.prev
                return self.current
            return None
            
    def add_song(self,new_song):
        for existing in self:
            if existing.song_id== new_song.song_id:
                  raise ValueError("Song ID already exists in the playlist.")
        new_song.next =None
        new_song.prev=None

        if self.head is None:
            self.head = self.tail = self.current = new_song
        
        else:
            new_song.prev=self.tail
            self.tail.next=new_song
            self.tail=new_song
        self.size += 1
        return True

    def insert_song(self, position,new_song):
        if position < 0 or position > self.size:
            return False
       
        for existing in self:
            if existing.song_id==new_song.song_id:
                raise ValueError (f"the song already exist with the id:{new_song.song_id}")
         
        new_song.next = new_song.prev = None
        if self.size == 0:
            self.head = self.tail =self.current =new_song
        elif position == 0 :
            new_song.next = self.head
            self.head.prev = new_song
            self.head = new_song
        elif position == self.size:
            new_song.prev = self.tail
            self.tail.next = new_song
            self.tail = new_song 

        else:
            current = self.head
            for _ in range(position - 1):
                current = current.next
            new_song.prev=current
            new_song.next=current.next
            current.next.prev=new_song
            current.next=new_song
        self.size +=1
        return True
    
    def remove_song(self, song_id):
        current = self.head
        while current is not None and current.song_id != song_id:
            current =current.next
        if current is None :
            return False
        if self.current is current:
            self.current = current.next or current.prev

        if current.prev !=None:
            current.prev.next = current.next
        else:
            self.head = current.next
        if current.next!=None:
            current.next.prev=current.prev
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
            temp=current.prev
            current.prev=current.next
            current.next=temp
            prev = current
            current=current.prev
        self.head = prev
        self.tail = old_head 
        return True

        

    

