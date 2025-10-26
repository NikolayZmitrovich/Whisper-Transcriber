import os
import tempfile

import streamlit as st
from faster_whisper import WhisperModel

from config import Config
from utils import seconds_to_hhmmss

config = Config()
model = WhisperModel(
    model_size_or_path=config.model,
    device=config.device,
    compute_type=config.compute_type,
)

if __name__ == '__main__':
    st.set_page_config(page_title="Whisper Transcriber", layout="centered")
    st.title("🎧Транскрибация (Whisper)")

    uploaded = st.file_uploader("Загрузите аудио (.wav/.mp3/.m4a/.flac/.ogg)", type=["wav","mp3","m4a","flac","ogg"])
    run = st.button("Транскрибировать", disabled=uploaded is None)

    if run and uploaded:
        with tempfile.NamedTemporaryFile(delete=False, suffix=f"_{uploaded.name}") as tmp:
            tmp.write(uploaded.read())
            tmp_path = tmp.name

        with st.spinner("Распознаём…"):
            try:
                segments, info = model.transcribe(
                    audio=tmp_path,
                    language=config.language,
                    vad_filter=True,
                    beam_size=5,
                    condition_on_previous_text=False,
                )
            except Exception as e:
                st.error(f"Ошибка распознования:\n{e}")
            finally:
                try: os.unlink(tmp_path) # удаляем временный файл 
                except: pass

        if segments:
            with st.expander("Сегменты c временными метками", expanded=True):
                seg_box = st.container()
                
            with st.expander("Полный текст", expanded=True):
                full_text_ph = st.empty()

            accum = []  # накапливаем куски текста
            for seg in segments:
                start = seconds_to_hhmmss(seg.start)
                end = seconds_to_hhmmss(seg.end)
                seg_box.write(f'[{start} → {end}] {seg.text}')

                accum.append(seg.text.strip())
                full_text_ph.markdown(" ".join(accum))