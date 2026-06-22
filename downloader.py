import yt_dlp as yd

url = "https://youtube.com/playlist?list=PLAWY92tnjmqka2EscefjaGo1-usvHeLPM&si=OP5m7nLAmTG8R_cP"

dnld_setup = {
    'format':'ba[ext=webm]/ba',
    'extract_audio': True,
    'yes_playlist': True,
    'outtmpl':'%(playlist_index)s - %(title)s.%(ext)s',
    'skip_unavailable_fragments': True,
    'ignoreerrors': True,  # Skip unavailable videos instead of stopping
}

with yd.YoutubeDL(dnld_setup) as ydl:
    ydl.download([url])