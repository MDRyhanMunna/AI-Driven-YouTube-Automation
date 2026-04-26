from script_generator import generate_script
from voice_generator import text_to_speech
from video_generator import create_video
from subtitle_generator import generate_srt
from scene_splitter import split_into_scenes
from trend_finder import get_trending_topic
from ai_image_generator import generate_images

def main():
    topic = get_trending_topic()
    print(f"🔥 Topic: {topic}")

    # Generate script
    script = generate_script(topic)

    with open("script.txt", "w", encoding="utf-8") as f:
        f.write(script)

    print("✅ Script created")

    # Voice
    text_to_speech(script)
    print("✅ Voice created")

    # Scenes
    scenes = split_into_scenes(script)
    print(f"✅ {len(scenes)} scenes created")

    # 🎨 AI Images (with fallback)
    try:
        generate_images(scenes)

        # Check if at least one image exists
        import os
        if not os.path.exists("assets/img0.jpg"):
            raise Exception("No images generated")

    except:
        print("⚠️ AI images failed, using fallback images")

        from image_fetcher import download_images
        download_images(scenes)

    print("✅ Images ready")

    # Subtitles
    generate_srt(scenes)
    print("✅ Subtitles created")

    # Video
    create_video(len(scenes))
    print("✅ Video created: output.mp4")

    input("Press Enter to exit...")

if __name__ == "__main__":
    main()