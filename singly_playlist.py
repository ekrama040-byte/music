class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration,int) or  isinstance(duration, bool) or duration <= 0:
            raise ValueError("Duration  must be a positive number")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.next = None
       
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

    def current_song(self):
        return self.current

    def display_playlist(self):
        if self.head is None:
            return None
        else:
            for song in self:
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
            if  current.title.lower()==title.lower():
                matches.append(current)
            current=current.next
        return matches
        

    def next_song(self):
        if self.head is None:
            return None
        elif self.current is None:
            self.current=self.head
            return self.current 
        elif self.current.next is not None:
                self.current =self.current.next
                return self.current
        else:
            return None

    def add_song(self,new_song):
        
        for existing in self:
            if existing.song_id==new_song.song_id:
                  raise ValueError("Song ID already exists in the playlist.")
        new_song.next=None
        if self.head is None:
            self.head = new_song
            self.tail=new_song
            self.current=new_song
    
        else:
            self.tail.next=new_song
            self.tail=new_song
           
        self.size += 1
        return True

    def insert_song(self, position,new_song):
        if position < 0 or position > self.size:
            return False
    
        for existing in self:
            if existing.song_id==new_song.song_id:
                raise ValueError(f"the song already exist with the ID:{new_song.song_id}")
        new_song.next=None
        if position == 0:
            new_song.next=self.head
            self.head=new_song
            if self.tail is None:
                self.tail = new_song
                self.current=new_song
        elif position == self.size:
            self.tail.next=new_song
            self.tail=new_song
     
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.next
            new_song.next = current.next
            current.next = new_song

        self.size +=1
        return True
    
    def remove_song(self, song_id):
        prev, current = None, self.head
        while current is not None and current.song_id != song_id:
            prev, current = current, current.next
            
        if current is None:
            return False 
        if self.current is current:
            if current.next is not None:
                self.current=current.next
            elif prev is not None:
                self.current=prev
            else:
                self.current = None

        if prev is None:
            self.head = current.next 
        else:
            prev.next = current.next 
        
        if current is self.tail:
            self.tail = prev 
        
        current.next=None
        self.size -= 1
        return True


    def reverse_playlist(self):
        if self.size<= 1:
            return True
        prev,current,old_head=None,self.head,self.head

        while current:
            temp=current.next
            current.next=prev
            prev=current
            current=temp
        self.head=prev
        self.tail=old_head
        return True 
            
      
        
    

                

                


