class MusicContain:
    def __init__(self):
        self.contents = []
    
    def addSong(self, song):
        self.contents.append(song)
        
    def getAll(self):
        for item in self.contents:
            print(item)
            
    def getSong(self, song):
        for item in self.contents:
            if item == song:
                print(item)
                
    def removeSong(self, song):
        for item in self.contents:
            if item == song:
                self.contents.remove(song)
                
    def countSongs(self):
        if len(self.contents) == 1:
            print("You have 1 song in this playlist.")
        else:
            print(f"You have {len(self.contents)} songs in this playlist.")
      
        
    def __del__(self):
        del self.contents
     
