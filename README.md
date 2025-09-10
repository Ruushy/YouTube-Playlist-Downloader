# YouTube Playlist Downloader

This is a simple Python script that allows you to download all the videos from a YouTube playlist.

## Features

- Download all videos from a YouTube playlist.
- Saves videos in the best available MP4 format.
- Asks for the playlist link and the download folder.
- Creates the download folder if it doesn't exist.

## Requirements

- Python 3
- `yt-dlp` library

## Usage

1.  Make sure you have Python installed on your computer.
2.  Install the `yt-dlp` library using the following command:
    ```
    pip install yt-dlp
    ```
3.  Download the `youtube_downloader_v2.py` script.
4.  Open a terminal or command prompt and navigate to the directory where you saved the script.
5.  Run the script using the following command:
    ```
    python youtube_downloader_v2.py
    ```
6.  The script will prompt you to enter the YouTube playlist link.
7.  Then, it will ask you to enter the folder where you want to save the videos.

The script will then start downloading all the videos from the playlist and save them in the specified folder.

## Disclaimer

Please be aware that some videos may require you to be signed in to download them, especially age-restricted or private videos. If you encounter any download issues, you may need to use the `--cookies` option with `yt-dlp` to provide your YouTube cookies. For more information, please refer to the `yt-dlp` documentation on [how to pass cookies](https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-to-yt-dlp) and [exporting YouTube cookies](https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies).


