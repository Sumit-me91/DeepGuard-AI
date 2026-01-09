from fastapi import FastAPI, UploadFile, File
from agents.input_agent import save_file
from agents.video_agent import analyze_video
from agents.audio_agent import analyze_audio
from agents.decision_agent import make_decision
from agents.response_agent import generate_response

app = FastAPI()

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    path = save_file(file)
    video_score = analyze_video(path)
    audio_score = analyze_audio(path)
    risk = make_decision(video_score, audio_score)
    response = generate_response(risk)

    return {
        "video_score": video_score,
        "audio_score": audio_score,
        "risk_level": risk,
        "result": response
    }
