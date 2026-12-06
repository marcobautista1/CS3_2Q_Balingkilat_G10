class MusicContain:
    def __init__(self):
        self.contents = []
    
    def addPlaylist(self, playlist):
        self.contents.append(playlist)
        
    def getAll(self):
        for item in self.contents:
            print(item)
            
    def getPlaylist(self, playlist):
        for item in self.contents:
            if item == playlist:
                print(item)
                
    def removePlaylist(self, playlist):
        for item in self.contents:
            if item == playlist:
                self.contents.remove(playlist)
                
    def countPlaylist(self):
        print(len(self.contents))
        
    def __del__(self):
        del self.contents
        
     
