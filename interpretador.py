from habilidades.web import (
    abrir_youtube,
    abrir_google,
    abrir_gmail,
    abrir_github,
    abrir_x,
    abrir_facebook,
    abrir_claude,
    abrir_chatgpt,
    abrir_google_gemini,
    abrir_mercado_livre,
    abrir_amazon,
    abrir_twitch
)
from habilidades.sistema import (
    abrir_bloco_de_notas,
    abrir_calculadora,
    abrir_spotify,
    abrir_discord,
    abrir_steam,
    abrir_epic_games,
    abrir_whatsapp,
    abrir_netflix,
    abrir_opera_gx,
    abrir_hydra,
)
from habilidades.info import (
    dizer_hora,
    dizer_data,
)

COMANDOS = {
    ("youtube",): abrir_youtube,
    ("google",): abrir_google,
    ("hora",): dizer_hora,
    ("data",): dizer_data,
    ("notas",): abrir_bloco_de_notas,
    ("calculadora",): abrir_calculadora,
    ("spotify",): abrir_spotify,
    ("discord",): abrir_discord,
    ("steam",): abrir_steam,
    ("epic games", "epic", "epic games launcher", "epic game"): abrir_epic_games,
    ("whatsapp", "zap"): abrir_whatsapp,
    ("netflix",): abrir_netflix,
    ("opera gx", "opera", "gx"): abrir_opera_gx,
    ("hydra",): abrir_hydra,
    ("gmail",): abrir_gmail,
    ("github",): abrir_github,
    ("x", "twitter"): abrir_x,
    ("facebook",): abrir_facebook,
    ("claude", "cloud", "clod"): abrir_claude,
    ("chatgpt", "chat gpt", "chat gp", "chat gvt", "chat"): abrir_chatgpt,
    ("google gemini",): abrir_google_gemini,
    ("mercado livre", "mercadolivre", "mercadoLivre", "Mercadolivre"): abrir_mercado_livre,
    ("amazon",): abrir_amazon,
    ("twitch",): abrir_twitch,
}

def interpretar(texto):
    texto = texto.lower()
    melhor_funcao = None
    melhor_tamanho = 0
    for palavras, funcao in COMANDOS.items():
        for p in palavras:
            if p in texto and len(p) > melhor_tamanho:
                melhor_funcao = funcao
                melhor_tamanho = len(p)
    if melhor_funcao is None:
        return "Não entendi esse comando."
    try:
        return melhor_funcao()
    except Exception as erro:
        print("Erro técnico:", erro)
        return "Não consegui executar esse comando."