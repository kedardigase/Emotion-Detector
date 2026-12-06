"""Flask web server for the emotion detector."""

from flask import Flask, render_template, request

from emotion_detection.emotion_detection import emotion_detector


app = Flask(__name__)
application = app


@app.route("/")
def index():
    """Render the application page."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_analyzer():
    """Analyze text supplied through the query string."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    result = emotion_detector(text_to_analyze)

    dominant = result["dominant_emotion"]
    if dominant is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} "
        f"and 'sadness': {result['sadness']}. "
        f"The dominant emotion is {dominant}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
