import pandas as pd
import numpy as np
import math
from pathlib import Path

class playlist(): 
    def __init__(self, filepath: Path, name: str, year = None) -> None: 
        if not filepath.is_file():
            raise FileNotFoundError(f"Playlist file not found: {filepath}")
        self.filepath = str(filepath) #cast it to a string we can use later

        self.name = name
        self.df = pd.read_csv(filepath)
        self.numSongs = self.df.shape[0]
        self.timeLength = self.df['Track Duration (ms)'].sum() * 1e-3 #convert ms to s

        if not year == None and isinstance(year, int): 
            self.year = year

    def getNameLengthPair(self) -> list[str | float | str]: 
        minSecTimeLength = f"{math.floor(self.timeLength/60)} min, {self.timeLength%60} sec"
        return [self.name, self.timeLength, minSecTimeLength]
        
    def getNameAvgSongLengthPair(self) -> list[str | float | str]: 
        avgSongLength = self.timeLength / float(self.numSongs)
        minSecAvgSongLength = f"{math.floor(avgSongLength/60)} min, {avgSongLength%60:.1f} sec"
        return [self.name, avgSongLength, minSecAvgSongLength]

    def getNameNumSongPair(self) -> list[str | int]:
        return [self.name, self.numSongs]