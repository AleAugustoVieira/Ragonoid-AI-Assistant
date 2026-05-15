from gtts import gTTS
import os

# Função para falar usando a voz do Google
def falar(mensagem):
    if not mensagem or mensagem.strip() == "":
        return
    try:
        # 1. Cria o áudio com a voz do Google (lang='pt-br')
        # tld='com.br' garante o sotaque brasileiro e não de Portugal
        tts = gTTS(text=mensagem, lang='pt', tld='com.br', slow=False)
        
        arquivo = "fala_temp.mp3"
        
        # 2. Salva o arquivo temporário
        tts.save(arquivo)
        
        # 3. Manda o Linux tocar o arquivo usando o mpg123
        # O " > /dev/null 2>&1" serve para esconder textos técnicos do player na tela
        os.system(f"mpg123 {arquivo} > /dev/null 2>&1")
        
        # 4. Apaga o arquivo depois de falar (limpeza)
        os.remove(arquivo)

    except Exception as e:
        print(f"Erro ao usar voz do Google: {e}")