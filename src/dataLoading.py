import pandas as pd

class playlist(): 
    def __init__(self, filepath: str) -> None:
        self.filepath = filepath
        self.df = pd.read_csv(filepath)
        self.numSongs = self.df.shape[0]
        self.timeLength = self.df['Track Duration (ms)'].sum() * 1e-3

    def determineIfIsAWrappedPlaylist(self) -> None:
        self.IsAWrappedPlaylist = False
        if "your_top_songs_" in self.filepath.lower(): 
            print(f"{self.filepath} seems to be a Wrapped Playlist")
            if self.numSongs > 100: 
                print(f"{self.filepath} has the right filename to be a Wrapped Playlist but has too many songs")
            else:
                print(f"{self.filepath} seems to be a Wrapped Playlist and has {self.numSongs} many songs on it") 
                self.IsAWrappedPlaylist = True

        