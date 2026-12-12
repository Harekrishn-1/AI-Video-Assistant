import os

import yt_dlp
from pydub import AudioSegment

DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_audio(url: str) -> str:
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(DOWNLOAD_DIR, "%(id)s.%(ext)s"),
        "noplaylist": True,
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "wav"}
        ],
        "quiet": True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return os.path.splitext(ydl.prepare_filename(info))[0] + ".wav"


def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to 16 kHz mono WAV."""
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000)
    audio.export(output_path, format="wav")
    return output_path


def chunk_audio(wav_path: str, chunk_minutes: int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000

    chunks = []
    for i, start in enumerate(range(0, len(audio), chunk_ms)):
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        audio[start : start + chunk_ms].export(chunk_path, format="wav")
        chunks.append(chunk_path)
    return chunks


def process_input(source: str) -> list:
    source = source.strip().strip("'\"")  # drag-and-drop paths often have quotes

    if source.startswith(("http://", "https://")):
        print("Detected YouTube URL. Downloading audio...")
        source = download_youtube_audio(source)
    elif not os.path.isfile(source):
        raise FileNotFoundError(f"File not found: {source}")

    print("Converting and chunking audio...")
    chunks = chunk_audio(convert_to_wav(source))
    print(f"Audio ready: {len(chunks)} chunk(s) created.")
    return chunks
