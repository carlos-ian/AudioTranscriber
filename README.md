# 🎙️ YouTube AI Transcriber

Uma aplicação web desenvolvida em Python que permite baixar o áudio de vídeos do YouTube e convertê-los em texto automaticamente utilizando Inteligência Artificial (Faster-Whisper).

## ✨ Funcionalidades

* **Download de Áudio:** Extrai o áudio de qualquer vídeo do YouTube em alta qualidade (.mp3).
* **Transcrição com IA:** Utiliza o modelo `faster-whisper` para uma transcrição rápida e precisa.
* **Interface Web:** Interface amigável e intuitiva construída com Streamlit.
* **Download do Resultado:** Permite baixar a transcrição final em formato `.txt`.
* **Suporte Multi-idioma:** O Whisper detecta automaticamente o idioma falado no vídeo.

## 🚀 Tecnologias Utilizadas

* [Python 3.12](https://www.python.org/)
* [Streamlit](https://streamlit.io/) (Interface Web)
* [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) (Motor de IA)
* [yt-dlp](https://github.com/yt-dlp/yt-dlp) (Download de mídia)
* [FFmpeg](https://ffmpeg.org/) (Processamento de áudio)

## 📦 Como instalar e rodar

### Pré-requisitos

1.  **Python 3.12** instalado.
2.  **FFmpeg** instalado e configurado no seu sistema (PATH).

### Instalação

1.  Clone o repositório:
    ```bash
    git clone [https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git)
    cd NOME_DO_REPOSITORIO
    ```

2.  Crie um ambiente virtual:
    ```bash
    python -m venv venv
    ```

3.  Ative o ambiente virtual:
    * **Windows:** `.\venv\Scripts\activate`
    * **Linux/Mac:** `source venv/bin/activate`

4.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

### Execução

Para iniciar o servidor local, execute:
```bash
streamlit run app.py

Para iniciar o servidor local, execute:
```bash
streamlit run app.py
