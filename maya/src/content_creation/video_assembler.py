from moviepy.editor import VideoFileClip, ColorClip, concatenate_videoclips, CompositeVideoClip, vfx
import os
import numpy as np

def create_sample_clip(filename, duration, color, size=(1280, 720)):
    """Creates a simple, silent 16:9 video clip with a solid color."""
    print(f"Generating sample clip: {filename}...")
    # Use a numpy array for color, which is more robust for moviepy
    color_np = np.array(color) * 255
    clip = ColorClip(size=size, color=color_np, duration=duration)
    clip.fps = 24
    clip.write_videofile(filename, codec='libx264', logger=None) # Quieter output
    clip.close()

def assemble_clips_with_fades(video_paths, output_path, fade_duration=0.5):
    """
    Assembles multiple video clips into a single video file, with
    crossfade transitions between them.

    Args:
        video_paths (list): A list of paths to video files.
        output_path (str): The path where the assembled video will be saved.
        fade_duration (float): The duration of the crossfade in seconds.
    """
    print("\nLoading video clips for assembly...")
    try:
        clips = [VideoFileClip(path) for path in video_paths]
    except Exception as e:
        print(f"Error loading video clips: {e}")
        return

    print("Applying crossfade transitions...")

    # Start with the first clip
    final_clip = clips[0]

    # Iterate through the rest of the clips, adding a fade transition for each
    for i in range(1, len(clips)):
        # The next clip, faded in
        next_clip = clips[i].fx(vfx.fadein, fade_duration)

        # Composite the next clip so it starts `fade_duration` seconds before the previous one ends
        final_clip = CompositeVideoClip([final_clip, next_clip.set_start(final_clip.duration - fade_duration)])

    print(f"Writing final video with transitions to {output_path}...")
    final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac", logger=None)

    print("Closing clips...")
    for clip in clips:
        clip.close()
    final_clip.close()
    print("Video assembly with fades complete.")

if __name__ == '__main__':
    # --- Runnable Example for Level 2 Video Assembly ---
    sample_dir = "maya/data/sample_videos"
    output_dir = "maya/data"
    output_filename = os.path.join(output_dir, "assembled_video_L2_with_fades.mp4")

    # 1. Create the sample videos
    clip1_path = os.path.join(sample_dir, "clip1_red.mp4")
    clip2_path = os.path.join(sample_dir, "clip2_green.mp4")
    clip3_path = os.path.join(sample_dir, "clip3_blue.mp4")

    # Re-generate clips to ensure they are the correct 16:9 size
    create_sample_clip(clip1_path, duration=2, color=(0.8, 0.2, 0.2)) # Muted Red
    create_sample_clip(clip2_path, duration=2, color=(0.2, 0.8, 0.2)) # Muted Green
    create_sample_clip(clip3_path, duration=2, color=(0.2, 0.2, 0.8)) # Muted Blue

    video_files = [clip1_path, clip2_path, clip3_path]

    # 2. Assemble the clips with the new fade functionality
    assemble_clips_with_fades(video_files, output_filename, fade_duration=0.5)

    print(f"\n✅ Example complete. Assembled video with fades saved to {output_filename}")
