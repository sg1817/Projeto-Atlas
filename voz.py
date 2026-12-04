import speech_recognition as sr
from config import NOME

reconhecedor = sr.Recognizer()
microfone = sr.Microphone()

reconhecedor.pause_threshold = 1.2
reconhecedor.non_speaking_duration = 0.6
reconhecedor.dynamic_energy_threshold = True

def calibrar():
    with microfone as fonte:
        print("Calibrando o ruído do ambiente...")
        reconhecedor.adjust_for_ambient_noise(fonte, duration=2)
        reconhecedor.energy_threshold *= 0.8

def ouvir():
    with microfone as fonte:
        print("Ouvindo...")
        try:
            audio = reconhecedor.listen(fonte, timeout=8, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            return ""   # silêncio: volta pro loop e escuta de novo
    try:
        texto = reconhecedor.recognize_google(audio, language="pt-BR")
        print("Você disse:", texto)
        return texto
    except sr.UnknownValueError:
        print(f"{NOME}: Não consegui entender o áudio.")
    except sr.RequestError:
        print(f"{NOME}: Sem conexão com o serviço de voz.")
    return ""