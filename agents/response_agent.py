def generate_response(risk):
    if risk == "HIGH":
        return "🚨 Deepfake Detected"
    elif risk == "MEDIUM":
        return "⚠️ Suspicious Content"
    else:
        return "✅ Authentic Content"
