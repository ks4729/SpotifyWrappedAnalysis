import pandas as pd
import numpy as np
from pathlib import Path

class playlist(): 
    def __init__(self, filepath: Path) -> None: 
        if not filepath.is_file():
            raise FileNotFoundError(f"Playlist file not found: {filepath}")
        self.filepath = str(filepath) #cast it to a string we can use later

        self.df = pd.read_csv(filepath)
        self.numSongs = self.df.shape[0]
        self.timeLength = self.df['Track Duration (ms)'].sum() * 1e-3 #convert ms to s
