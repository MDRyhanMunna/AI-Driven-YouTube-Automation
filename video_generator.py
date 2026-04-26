import os

def create_video(num_images):
    command = (
        'ffmpeg -y '
        '-framerate 1/3 -i assets/img%d.jpg '
        '-i voice.mp3 '
        '-i assets/music/bg.mp3 '
        '-filter_complex "[0:v]zoompan=z=\'min(zoom+0.0015,1.5)\':d=125,'
        'scale=720:1280,'
        'subtitles=subtitles.srt:force_style=\'Fontsize=20,Alignment=10,MarginV=100,Outline=3\'[v];'
        '[1:a]volume=1[a1];'
        '[2:a]volume=0.15[a2];'
        '[a1][a2]amix=inputs=2:duration=shortest[a]" '
        '-map "[v]" -map "[a]" '
        '-c:v libx264 -c:a aac -shortest output.mp4'
    )

    print("Running FFmpeg...")
    os.system(command)

    return "output.mp4"