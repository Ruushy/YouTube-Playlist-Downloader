
import yt_dlp
import os

def download_youtube_playlist(playlist_url, download_path):
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': os.path.join(download_path, '%(playlist_index)s - %(title)s.%(ext)s'),
        'ignoreerrors': True,
        'yes_playlist': True,
        'progress_hooks': [lambda d: print(d['status']) if d['status'] == 'finished' else None],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([playlist_url])
            print(f"\nPlaylist-ka si guul leh ayaa loo soo dejiyay: {playlist_url}")
        except Exception as e:
            print(f"\nKhalad ayaa dhacay intii lagu jiray soo dejinta: {e}")

if __name__ == "__main__":
    playlist_link = input("Fadlan geli link-ga YouTube playlist-ka: ")
    download_folder = input("Fadlan geli folder-ka aad rabto inaad ku shubto videos-ka (tusaale: /home/ubuntu/downloads): ")

    if not os.path.exists(download_folder):
        os.makedirs(download_folder)
        print(f"Folder-ka '{download_folder}' waa la sameeyay.")

    download_youtube_playlist(playlist_link, download_folder)


