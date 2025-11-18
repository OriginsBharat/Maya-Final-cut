from moviepy.editor import VideoFileClip, ColorClip, concatenate_videoclips
import os
import numpy as np

def create_sample_clip(filename, duration, color, size=(640, 480)):
    """Creates a simple, silent video clip with a solid color."""
    print(f"Generating sample clip: {filename}...")
    clip = ColorClip(size=size, color=np.array(color) * 255, duration=duration)
    clip.fps = 24
    clip.write_videofile(filename, codec='libx264')
    clip.close()

def assemble_clips(video_paths, output_path):
    """
    Assembles multiple video clips into a single video file.

    Args:
        video_paths (list): A list of paths to video files.
        output_path (str): The path where the assembled video will be saved.
    """
    print("\nLoading video clips...")
    try:
        clips = [VideoFileClip(path) for path in video_paths]
    except Exception as e:
        print(f"Error loading video clips: {e}")
        return

    print("Concatenating clips...")
    final_clip = concatenate_videoclips(clips, method="compose")

    print(f"Writing final video to {output_path}...")
    final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

    print("Closing clips...")
    for clip in clips:
        clip.close()
    final_clip.close()
    print("Video assembly complete.")

if __name__ == '__main__':
    # --- Runnable Example ---
    # This script will now generate its own sample video clips,
    # assemble them, and save the output.

    sample_dir = "maya/data/sample_videos"
    output_dir = "maya/data"
    output_filename = os.path.join(output_dir, "assembled_video.mp4")

    # 1. Create the sample videos
    clip1_path = os.path.join(sample_dir, "clip1_red.mp4")
    clip2_path = os.path.join(sample_dir, "clip2_green.mp4")
    clip3_path = os.path.join(sample_dir, "clip3_blue.mp4")

    create_sample_clip(clip1_path, duration=2, color=(1, 0, 0)) # Red
    create_sample_clip(clip2_path, duration=2, color=(0, 1, 0)) # Green
    create_sample_clip(clip3_path, duration=2, color=(0, 0, 1)) # Blue

    video_files = [clip1_path, clip2_path, clip3_path]

    # 2. Assemble the clips
    assemble_clips(video_files, output_filename)

    print(f"\n✅ Example complete. Assembled video saved to {output_filename}")
    print("You can now view this file to verify the result.")
