import pandas as pd
from pathlib import Path

class playlist(): 
    def __init__(self, filepath: Path) -> None: 
        if not filepath.is_file():
            raise FileNotFoundError(f"Playlist file not found: {filepath}")
        self.filepath = str(filepath) #cast it to a string we can use later

        self.df = pd.read_csv(filepath)
        self.numSongs = self.df.shape[0]
        self.timeLength = self.df['Track Duration (ms)'].sum() * 1e-3 #convert ms to s

    def determineIfIsAWrappedPlaylist(self) -> bool:
        self.IsAWrappedPlaylist = False
        if "your_top_songs_" in self.filepath.lower(): 
            if self.numSongs > 100: 
                print(f"{self.filepath} has the right filename to be a Wrapped Playlist but has too many songs")
            else:
                self.IsAWrappedPlaylist = True
        else: 
            print(f"{self.filepath} doesn't follow the naming convention of Wrapped Playlist")
        return self.IsAWrappedPlaylist