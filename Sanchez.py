#Sanchez, Serene Beatriz C.
#9-Samat

class Playlist:
    def __init__(self, name):
        #these are the parameters of the class
        self.name = name
        self.songs = []

    def add(self, song):
        #this is for adding a new song in the list
        #song is a new parameter and is put inside the parentheses of the append function so it adds it to the list
        self.songs.append(song)

    def getByTitle(self, songTitle):
        #a for loop is used so the code checks the list for a specific element which is a song in this case
        for song in self.songs:
            if song.title.lower() == songTitle.lower():
                return song

    def getAll(self):
        #another for loop is used so the code can check the list and return it
        for song in self.songs:
            print(song)

        #this is used to invalidate the option if there are no elements (or songs) in the list
        if len(self.songs) == 0:
            print("No songs; playlist empty")

    def removeByTitle(self, songTitle):
        #we assign a variable to call the getByTitle function then use that variable to use it in a remove function for the list
        #an else statement is made in case the element (or song) is not in the list
        song_to_remove = self.getByTitle(songTitle)
        if song_to_remove:
            self.songs.remove(song_to_remove)         
            print("Song has been removed.")
            return True
        else:
            print("No songs to remove; song is not present.")
        return False

    def count(self):
        #we use len to count the elements (or songs) in the list
        return len(self.songs)
