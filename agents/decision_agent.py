def make_decision(video_score, audio_score):
    if video_score > 70 and audio_score > 60:
        return "HIGH"
    elif video_score > 40 or audio_score > 40:
        return "MEDIUM"
    else:
        return "LOW"
