#Nicolas, Lyndon John F.
#9-Samat

class Song:
    def __init__(self, title, artist, album, duration, languages):
        #establishes attributes for the class Song
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.languages = languages

    def __str__(self):
        #returns certain pieces of information as a string
        return f"{self.title} - {self.artist}"
