#Carrillo, Keon P.
#9-Samat

#imports the files Sanchez.py and Nicolas.py to retrieve code for Playlist and Song respectively
from Sanchez import Playlist
from Nicolas import Song

#creates an instance of the Playlist class
MyPlaylist = Playlist('My Playlist')

#this for loop ensures that the user can always return back to the main menu of the program
while True:
    print("\n----------MUSIC PLAYLIST MANAGEMENT SYSTEM----------")
    print(MyPlaylist.name, "| Total Songs: ", MyPlaylist.count())
    print("[0] Exit console \n[1] Add song \n[2] Find song \n[3] Find all songs \n[4] Remove a song")

    #option lets the user decide what they want to do with the music playlist
    option = input("\nSelect an option: ")

    if option == "1":
        #the user adds a new song by first inputting the necessary information so that an instance of the Song class can be made
        input_title = input("\nEnter song title: ")
        input_artist = input("Enter song artist: ")
        input_album = input("Enter song album: ")
        input_duration = input("Enter song duration (ex. 2:30): ")
        input_languages = input("Enter song languages: ")

        #instance of a song that gets created so it can be added to the playlist
        new_song = Song(input_title, input_artist, input_album, input_duration, input_languages)
        MyPlaylist.add(new_song)
        print("Song has been added.")

    elif option == "2":
        #the user searches for a song's information by first entering its title. The program use the getByTitle function to find a match
        get_song = input("\nEnter song title: ")

        #song variable is made to store the instance of the Song class we are looking for
        song = MyPlaylist.getByTitle(get_song)

        #if the song is found, its stored information is displayed to the user
        if song:
            print("Title:", song.title)
            print("Artist:", song.artist)
            print("Album:", song.album)
            print("Duration:", song.duration)
            print("Languages:", song.languages)

        #input validation incase the user searches a song that does not exist
        else:
            print("Song is not present.")

    elif option == "3":
        #the user asks the program to show a list of all the songs stored in the playlist along with their respective artists
        print("\nDisplaying song list:")
        MyPlaylist.getAll()

    elif option == "4":
        #The user chooses a song they want to remove by searching its title. The program also uses the getByTitle function to search for it
        remove_song = input("\nEnter song title: ")
        MyPlaylist.removeByTitle(remove_song)

    elif option == "0":
        #the user chooses to exit the main menu; the break statement stops the loop so that the program can exit
        print("\nExiting console...")
        break

    else:
        #input validation incase the user inputs a choice that does not exist
        print("\nInvalid option. Please select between 1-4 only.")