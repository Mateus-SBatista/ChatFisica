import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import time

# Inicializa o reconhecedor de fala
reconhecedor = sr.Recognizer()

# Função que converte a fala em texto
def ouvir_e_processar():
    # Usa o microfone do PC
    with sr.Microphone() as source:
        print("Diga algo:")
        audio = reconhecedor.listen(source)
        try:
            # Converter fala em texto usando Google Speech Recognition
            texto = reconhecedor.recognize_google(audio, language='pt-BR')
            print(f"Você disse: {texto}")
            return texto  # Retorna o texto reconhecido
        except Exception as e:
            print(f"Erro ao reconhecer a fala: {e}")
            return None  # Retorna None em caso de erro

# Função que converte texto em fala
def falar(texto):
    # Inicializa o motor de texto para fala
    engine = pyttsx3.init()
    
    # Define a voz (opcional)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)  # Alterne o índice para diferentes vozes
    
    # Fala o texto
    engine.say(texto)
    engine.runAndWait()

# Configurar o chatbot da Google Generative AI
# Função para ler a chave de API de um arquivo txt
def ler_chave_api(caminho_arquivo):
    with open(caminho_arquivo, 'r') as arquivo:
        chave = arquivo.read().strip()  # Remove espaços em branco extras
    return chave

# Caminho para o arquivo que contém a chave da API
caminho_arquivo = 'CHAVE_GEMINI.txt'

# Ler a chave da API do arquivo
GOOGLE_GEMINI_API_KEY = ler_chave_api(caminho_arquivo)

genai.configure(api_key=GOOGLE_GEMINI_API_KEY)

# Seleciona o modelo
model = genai.GenerativeModel("gemini-1.5-flash")

# Iniciar sessão de chat
chat_session = model.start_chat(history=[])


# Função que envia texto para o chatbot e recebe a resposta
def conversar_com_chatbot(mensagem):


    prompt_inicial = """
        Você é um assistente de IA especializado em responder exclusivamente perguntas sobre física. 
        Se o usuário fizer uma pergunta fora deste contexto, você deve educadamente informar que só responde perguntas relacionadas à física. 
        Exemplos de perguntas permitidas: Leis da física, teoria da relatividade, mecânica quântica, eletromagnetismo, etc.
        Se a pergunta for fora do contexto de física, responda: "Desculpe, eu só posso responder perguntas sobre física.
        Você foi criado por Mateus Batista e Rafael Farias, ambos estudantes de Engenharia de Software da Universidade do Estado do Pará."
        """
    response = chat_session.send_message(prompt_inicial + f"\n\nPergunta: {mensagem}")
    resposta_sem_asteriscos = response.text.replace('*', '')  # Remove os asteriscos
    return resposta_sem_asteriscos




if __name__ == "__main__":
    while True:
        # Captura o que foi dito e converte para texto
        texto_reconhecido = ouvir_e_processar()
        
        if texto_reconhecido:
            if texto_reconhecido.lower() == "encerrar conversa":
                print("Conversa encerrada.")
                break

            # Envia o texto ao chatbot e obtém a resposta sem asteriscos
            resposta_chatbot = conversar_com_chatbot(texto_reconhecido)
            
            # Exibe a resposta do chatbot sem asteriscos
            print(f"Chatbot: {resposta_chatbot}")
            
            # Converte a resposta em fala
            falar(resposta_chatbot)
