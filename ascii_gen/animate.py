"""bikin vidio di terminal"""

import os
import time
import json
import glob
from typing import List, Optional


class AnimationPlayer:
    """Nampilin animasi ASCII dari file-file frame yang ada."""
    
    def __init__(self, frame_dir: str, fps: int = 12, loop: bool = False):
        """
        Nyiapin player animasi buat dipake.
        
        Args:
            frame_dir: Foldernya yang isi file-file frame .txt
            fps: Berapa frame per detik 
            loop: Mau diulang-ulang apa kagak
        """
        self.frame_dir = frame_dir
        self.fps = fps
        self.loop = loop
        self.frame_delay = 1.0 / fps if fps > 0 else 0.1
        self.frames: List[str] = []
    
    def load_frames(self) -> List[str]:
        """
        Ngambil semua file .txt dari folder frame-nya.
        
        Returns:
            List isi frame-nya dalam bentuk string
        """
        if not os.path.exists(self.frame_dir):
            raise FileNotFoundError(f"Frame directory not found: {self.frame_dir}")
        
        # Get all .txt files, sorted
        pattern = os.path.join(self.frame_dir, "*.txt")
        frame_files = sorted(glob.glob(pattern))
        
        if not frame_files:
            raise ValueError(f"No .txt files found in {self.frame_dir}")
        
        frames = []
        for frame_file in frame_files:
            try:
                with open(frame_file, 'r', encoding='utf-8') as f:
                    frames.append(f.read())
            except Exception as e:
                print(f"Warning: Could not load {frame_file}: {e}")
        
        if not frames:
            raise ValueError("No valid frames loaded")
        
        self.frames = frames
        return frames
    
    def play(self):
        """Jalanin animasinya di terminal cuy."""
        if not self.frames:
            self.load_frames()
        
        try:
            while True:
                for frame in self.frames:
                    # Clear screen (works on most terminals)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print(frame)
                    time.sleep(self.frame_delay)
                
                if not self.loop:
                    break
                    
        except KeyboardInterrupt:
            # Clear on exit
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Animation stopped.")
    
    def export_json(self, output_path: str):
        """
        Simpen frame-frame ke file JSON biar bisa dipake lagi ntar.
        
        Args:
            output_path: Lokasi buat nyimpen file JSON-nya
        """
        if not self.frames:
            self.load_frames()
        
        data = {
            "fps": self.fps,
            "frame_count": len(self.frames),
            "frames": self.frames
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    @staticmethod
    def load_from_json(json_path: str) -> 'AnimationPlayer':
        """
        Ambil animasi dari file JSON yang udah ada.
        
        Args:
            json_path: Lokasi file JSON-nya dimana
        
        Returns:
            Object AnimationPlayer yang siap dipake
        """
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
       
        player = AnimationPlayer(".", fps=data.get("fps", 12), loop=False)
        player.frames = data["frames"]
        return player


def animate(frames_dir: str, fps: int = 12, loop: bool = False):
    """
    Fungsi simple buat jalanin animasi.
    
    Args:
        frames_dir: Folder yang isinya file-file frame
        fps: Kecepatan animasi (frame per detik)
        loop: Mau diulang terus apa nggak
    """
    player = AnimationPlayer(frames_dir, fps, loop)
    player.play()
