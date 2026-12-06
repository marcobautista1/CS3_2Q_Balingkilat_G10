# BARAYOGA, Kairi Lian Heart L. - 17-Balingkilat

class MusicContain:
    def __init__(self):
        self.contents = []
    
    def addSong(self,song):
        self.contents.append(song)
        
    def getAll(self):
        return self.contents
        for obj in self.contents:
            print(obj)
            
    def getSong(self, song):
        for song in self.contents:
            if song.title == song:
                print(song)
            else:
                print("Song not found.")
                
    def removeSong(self, song):
        for song in self.contents:
            if song.title == song:
                self.contents.remove(song)
            else:
                print("Song not found.")
                
    def countSongs(self):
        if len(self.contents) == 1:
            print("You have 1 song in this playlist.")
        else:
            print(f"You have {len(self.contents)} songs in this playlist.")
      
        
    def __del__(self):
        del self.contents
