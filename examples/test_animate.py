"""Test animasi simple"""
from ascii_gen.animate import AnimationPlayer

# Jalanin animasi dari folder example_frames
player = AnimationPlayer("assets/example_frames", fps=2, loop=True)
player.play()