class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration , int) or isinstance(duration ,bool ) or duration <=0:
            raise ValueError ("Duration must be integer and positive")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
       