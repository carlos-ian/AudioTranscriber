import streamlit as st
import yt_dlp, os
from faster_whisper import WhisperModel

st.set_page_config(page_title="Transcritor de YouTube", page_icon="🎙️")
DOWNLOAD_PATH = "downloads"

if not os.path.exists(DOWNLOAD_PATH):
    os.makedirs(DOWNLOAD_PATH)

def baixar_audio(url):
    output_filename = "audio_temp"
    full_path = os.path.join(DOWNLOAD_PATH, output_filename)
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'ffmpeg_location': r'C:\Users\Ian Carlos\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe', 
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': full_path,
        'quiet': True 
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    
    return f"{full_path}.mp3"

def transcrever_audio(caminho_audio):
    model = WhisperModel("base", device="cpu", compute_type="int8")
    segments, info = model.transcribe(caminho_audio, beam_size=5)
    
    full_text = ""
    for segment in segments:
        full_text += segment.text + " "
    
    return full_text.strip()

st.title("Transcritor Inteligente")
st.markdown("Cole o link do YouTube abaixo para converter o vídeo em texto.")

url_video = st.text_input("URL do Vídeo", placeholder="https://www.youtube.com/watch?v=...")

if st.button("Iniciar Transcrição"):
    if url_video:
        try:
            with st.status("Baixando áudio do YouTube...", expanded=True) as status:
                arquivo_audio = baixar_audio(url_video)
                st.write("Áudio baixado com sucesso!")
                
                st.write("Carregando IA e transcrevendo (isso pode levar minutos)...")
                texto_final = transcrever_audio(arquivo_audio)
                
                status.update(label="✅ Transcrição Concluída!", state="complete", expanded=False)

            st.subheader("Resultado:")
            st.text_area(label="Texto extraído:", value=texto_final, height=300)
            
            st.download_button(
                label="Baixar Transcrição (.txt)",
                data=texto_final,
                file_name="transcricao.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Ocorreu um erro: {e}")
    else:
        st.warning("Por favor, insira uma URL válida.")