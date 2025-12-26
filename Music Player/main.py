# # Suppress specific warnings
# import warnings
# warnings.filterwarnings("ignore", category=UserWarning)


import os
os.environ['PYYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

import pygame

def main():
    
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("Audio initialization failed!", e)
        return
    
    folder = "Music Player/Music"
    
    if not os.path.exists(folder):
        print(f"The folder '{folder}' does not exist.")
        return
    
    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]
    
    if not mp3_files:
        print("No .mp3 files found!")
        
    while True:
        print("***** MP3 PLAYER *****")
        print("My song list:")
        
        for index, song in enumerate(mp3_files, start=1):
            print(f"{index}. {song}")
        
        choice_input = input("\nEnter the song # to play (or 'Q' to quit): ")
        
        if choice_input.upper() == "Q":
            print("Good Bye !!!")
            break
    
    
    
if __name__ == "__main__":
    main()
