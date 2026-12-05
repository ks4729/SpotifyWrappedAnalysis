from pathlib import Path
import math
from playlistFile import playlist




class wrappedPlaylist(playlist):
    def __init__(self, filepath: Path, year: str) -> None:
        super().__init__(filepath)
        if not self.verifyIsAWrappedPlaylist():
            raise TypeError(f"{filepath} is not a wrapped playlist")
        self.year = int(year)

    def verifyIsAWrappedPlaylist(self) -> bool:
        self.IsAWrappedPlaylist = False
        if "your_top_songs_" in self.filepath.lower(): 
            if self.numSongs > 100: 
                print(f"{self.filepath} has the right filename to be a Wrapped Playlist but has too many songs")
            else:
                self.IsAWrappedPlaylist = True
        else: 
            print(f"{self.filepath} doesn't follow the naming convention of Wrapped Playlist")
        return self.IsAWrappedPlaylist

    def getYearLengthPair(self) -> list[int | float | str]: 
        minSecTimeLength = f"{math.floor(self.timeLength/60)} min, {self.timeLength%60} sec"
        return [self.year, self.timeLength, minSecTimeLength]

    def getYearNumSongPair(self) -> list[int]:
        return [self.year, self.numSongs]
        
    def getYearAvgSongLengthPair(self) -> list[int | float | str]: 
        avgSongLength = self.timeLength / float(self.numSongs)
        minSecAvgSongLength = f"{math.floor(avgSongLength/60)} min, {avgSongLength%60} sec"
        return [self.year, avgSongLength, minSecAvgSongLength]