import os

def abrir_bloco_de_notas():
    os.startfile("notepad.exe")  # só Windows
    return "Abrindo o Bloco de Notas."

def abrir_calculadora():
    os.startfile("calc.exe")  # só Windows
    return "Abrindo a Calculadora."

def abrir_spotify():
    os.startfile("spotify.exe")  # só Windows
    return "Abrindo o Spotify."

def abrir_discord():
    os.startfile("discord://")  # só Windows
    return "Abrindo o Discord."

def abrir_steam():
    os.startfile("steam://open/main")
    return "Abrindo a Steam."

def abrir_epic_games():
    os.startfile("com.epicgames.launcher://")
    return "Abrindo a Epic Games."

def abrir_whatsapp():
    os.startfile("whatsapp:")
    return "Abrindo o WhatsApp."

def abrir_netflix():
    os.startfile("netflix:")
    return "Abrindo a Netflix."

def abrir_opera_gx():
    os.startfile("Opera GX.exe")  # só Windows
    return "Abrindo o Opera GX."

def abrir_hydra():
    os.startfile("Hydra://")  # só Windows
    return "Abrindo o Hydra."