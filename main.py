from Bautista import Song
from Barayoga import MusicContain

music = MusicContaion()

while True:
    print("--- MUSIC PLAYLIST MENU ---")
    print("1 - Add")
    print("2 - Find Song")
    print("3 - Get All")
    print("4 - Remove")
    print("5 - Count")
    print("6 - Exit")

    choice = input("What do you want to do?")

    if choice == "1":
        title = input("Enter title: ")
        artist = input("Enter artist: ")
        album = input("Enter album: ")
        duration = input("Enter duration: ")
        language = input("Enter language: ")

        new_song = Song(title, artist, album, duration, language)
        music.addPlaylist(new_song)
        print("Song added!")

    elif choice == "2":
        search_title = input("Enter song title: ")
        found_song = music.getPlaylist(search_title)

        if found_song:
            print(f"Song details: {found_song.title} - {found_song.artist} - {found_song.album} - {found_song.duration} - {found_song.language}")
        else:
            print("Song not found. Be sure to recheck your capitalization!")
    
    elif choice == "3":
        songs = music.getAll()
        if len(songs) == 0:
            print("Your playlist is empty.")
        else:
            for song in songs:
                print(song)

    elif choice == "4":
        remove_title = input("Enter song title to remove: ")
        removed = my_music.removePlaylist(remove_title)

        if removed:
            print(f"{remove_title} has been removed.")
        else:
            print("Sonng not found.")

    elif choice == "5":
        print("Total songs: ", music.countPLaylist())

    elif choice == "6":
        print("Programa closed.")
        break

    else:
        print("Invalid option. Try again.")




            
