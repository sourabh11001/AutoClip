import numpy as np
import librosa
from moviepy.editor import VideoFileClip, vfx
import os

# --- CONFIGURATION ---
VIDEO_PATH = "input_video.mp4"
OUTPUT_FOLDER = "output_clips"
LAUGH_THRESHOLD_RATIO = 0.6  # Sensitivity (0.0 to 1.0). Higher = only loudest laughs.
JOKE_WINDOW_SECONDS = 20     # How many seconds before the laugh to capture
MIN_CLIP_DISTANCE = 30       # Minimum seconds between clips (to avoid duplicates)

def detect_laughter_timestamps(audio_path):
    """
    Analyzes audio energy to find 'loud' sections (laugh tracks).
    Returns a list of timestamps (seconds) where laughs occur.
    """
    print("Analyzing audio waveform...")
    # Load audio (y = time series, sr = sample rate)
    y, sr = librosa.load(audio_path, sr=None)

    # Calculate RMS (Root Mean Square) energy for each frame
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    
    # Create time axis
    times = librosa.times_like(rms, sr=sr, hop_length=512)

    # Normalize RMS to 0-1 range
    rms_norm = (rms - np.min(rms)) / (np.max(rms) - np.min(rms))
    
    # Find peaks where energy > threshold
    peaks = np.where(rms_norm > LAUGH_THRESHOLD_RATIO)[0]
    peak_times = times[peaks]

    # Filter peaks: Only keep the loudest moment every X seconds
    filtered_times = []
    if len(peak_times) > 0:
        last_time = -MIN_CLIP_DISTANCE
        for t in peak_times:
            if t - last_time > MIN_CLIP_DISTANCE:
                filtered_times.append(t)
                last_time = t
                
    return filtered_times

def create_vertical_clip(clip, output_filename):
    """
    Crops a horizontal clip to 9:16 vertical for Shorts/Reels
    """
    w, h = clip.size
    target_ratio = 9/16
    new_w = h * target_ratio
    
    # Center crop
    x1 = (w / 2) - (new_w / 2)
    x2 = (w / 2) + (new_w / 2)
    
    cropped_clip = clip.crop(x1=x1, y1=0, x2=x2, y2=h)
    cropped_clip.write_videofile(output_filename, codec='libx264', audio_codec='aac')

def main():
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    # 1. Load Video
    print(f"Loading video: {VIDEO_PATH}")
    video = VideoFileClip(VIDEO_PATH)
    
    # 2. Extract Audio temporarily
    temp_audio = "temp_audio.wav"
    video.audio.write_audiofile(temp_audio, logger=None)

    # 3. Analyze Audio
    laugh_timestamps = detect_laughter_timestamps(temp_audio)
    print(f"Found {len(laugh_timestamps)} potential funny moments.")

    # 4. Extract Clips
    for i, t_end in enumerate(laugh_timestamps):
        t_start = max(0, t_end - JOKE_WINDOW_SECONDS)
        
        print(f"Processing Clip {i+1}: {t_start:.2f}s to {t_end:.2f}s")
        
        # Cut the clip
        subclip = video.subclip(t_start, t_end)
        
        # Save as Vertical
        output_filename = f"{OUTPUT_FOLDER}/funny_clip_{i+1}.mp4"
        create_vertical_clip(subclip, output_filename)

    # Cleanup
    os.remove(temp_audio)
    print("Done! Check the 'output_clips' folder.")

if __name__ == "__main__":
    main()
