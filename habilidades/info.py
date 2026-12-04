from datetime import datetime

def dizer_hora():
    agora = datetime.now().strftime("%H:%M")
    return f"Agora são {agora}."

def dizer_data():
    hoje = datetime.now().strftime("%d/%m/%Y")
    return f"Hoje é {hoje}."