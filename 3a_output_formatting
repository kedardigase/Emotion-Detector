"""Emotion detection integration and output formatting."""

import json

import requests


EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
EMOTION_HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def blank_result():
    """Return the expected error response shape."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion for text."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return blank_result()

    payload = {"raw_document": {"text": text_to_analyze}}

    try:
        response = requests.post(
            EMOTION_URL,
            headers=EMOTION_HEADERS,
            json=payload,
            timeout=30,
        )
    except requests.RequestException:
        return blank_result()

    if response.status_code == 400:
        return blank_result()
    if response.status_code != 200:
        return blank_result()

    try:
        response_text = getattr(response, "text", None)
        if isinstance(response_text, str) and response_text:
            payload = json.loads(response.text)
        elif hasattr(response, "json"):
            payload = response.json()
        else:
            payload = json.loads(response.text)
        predictions = payload["emotionPredictions"][0]["emotion"]
    except (KeyError, IndexError, TypeError, ValueError):
        return blank_result()

    result = {emotion: predictions.get(emotion) for emotion in EMOTIONS}
    available_scores = {
        emotion: score
        for emotion, score in result.items()
        if isinstance(score, (int, float))
    }
    result["dominant_emotion"] = (
        max(available_scores, key=available_scores.get)
        if available_scores
        else None
    )
    return result


def emotion_predictor(text_to_analyze):
    """Format emotion detection results for display."""
    response = emotion_detector(text_to_analyze)
    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} "
        f"and 'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )
