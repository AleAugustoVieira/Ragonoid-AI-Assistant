import speech_recognition as sr

def ouvir_microfone():
    "Ativa o microfone, escuta o usuário e retorna o texto (str)"
    # Cria o reconhecedor
    reconhecedor = sr.Recognizer()
    
    try:
        # Abre o microfone padrão do sistema
        with sr.Microphone() as fonte:
            print("Ajustando ruído ambiente... aguarde...")
            # Escuta por 1 segundo para calibrar o silêncio do quarto
            reconhecedor.adjust_for_ambient_noise(fonte, duration=0.5)
            
            print("Pode falar agora!")
            # Ouve até você parar de falar
            audio = reconhecedor.listen(fonte, timeout=5, phrase_time_limit=15)
            
            print("Processando áudio...")
            
            # Manda para o Google transformar em texto (Gratuito e preciso)
            texto = reconhecedor.recognize_google(audio, language='pt-BR')
            
            return texto

    except sr.WaitTimeoutError:
        return None # Ninguém falou nada
    except sr.UnknownValueError:
        return None # Falou mas não deu pra entender
    except Exception as e:
        print(f"Erro no microfone: {e}")
        return None