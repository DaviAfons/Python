import pygame
import tkinter as tk
from tkinter import filedialog

pygame.init()
window = tk.Tk()
window.title("Player de Música")
def load_music():
         file_path = filedialog.askopenfilename(title="Selecione uma música", filetypes=[("Arquivos de áudio", "*.mp3")])
         pygame.mixer.music.load(file_path)
def play_music():
        pygame.mixer.music.play()
        
load_button = tk.Button(window, text="Carregar", command=load_music)
load_button.pack(side="left")

play_button = tk.Button(window, text="Tocar", command=play_music)
play_button.pack(side="left")

def pause_music():
         if pygame.mixer.music.get_busy():
             pygame.mixer.music.pause()
         else:
             pygame.mixer.music.unpause()

pause_button = tk.Button(window, text="Pausar", command=pause_music)
pause_button.pack(side="left")

def stop_music():
         pygame.mixer.music.stop()

stop_button = tk.Button(window, text="Parar", command=stop_music)
stop_button.pack(side="left")

def repeat_music():
         pygame.mixer.music.set_endevent(pygame.USEREVENT)
         pygame.mixer.music.play()

repeat_button = tk.Button(window, text="Repetir", command=repeat_music)
repeat_button.pack(side="left")

window.mainloop()


     