import keyboard
import os
import time

def abrir_brave():
    caminho = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    os.startfile(caminho)

keyboard.add_hotkey('ctrl+alt+v', abrir_brave)

print("Pressione Ctrl + Alt + V para abrir o Brave.")
keyboard.wait('esc')  # Pressione Esc para sair do programa
