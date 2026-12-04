from config import NOME
from voz import calibrar, ouvir
from interpretador import interpretar

calibrar()
print(f"{NOME} online. Diga 'sair' para encerrar.")

while True:
    fala = ouvir()
    if not fala:
        continue
    if any(p in fala.lower() for p in ("sair", "tchau")):
        print(f"{NOME}: Até mais!")
        break
    print(f"{NOME}:", interpretar(fala))