def generate_srt(scenes):
    with open("subtitles.srt", "w", encoding="utf-8") as f:
        for i, scene in enumerate(scenes):
            start = i * 2
            end = start + 2

            f.write(f"{i+1}\n")
            f.write(f"00:00:{start:02d},000 --> 00:00:{end:02d},000\n")
            f.write(scene.upper() + "\n\n")

    return "subtitles.srt"