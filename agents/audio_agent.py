import librosa
import numpy as np

def analyze_audio(audio_path):
    try:
        y, sr = librosa.load(audio_path, sr=None)
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        variance = np.var(mfcc)

        # Convert to anomaly score (not fake score)
        if variance < 40:
            return 60    # possible synthetic
        elif variance < 70:
            return 35    # normal human
        else:
            return 15    # very natural

    except:
        return 0
