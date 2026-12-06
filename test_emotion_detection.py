"""Unit tests for the emotion detection application."""

import unittest
from unittest.mock import patch

from emotion_detection.emotion_detection import (
    emotion_detector,
    emotion_predictor,
)


class MockResponse:
    def __init__(self, status_code, payload):
        self.status_code = status_code
        self._payload = payload

    def json(self):
        return self._payload


class EmotionDetectorTests(unittest.TestCase):
    def mock_emotions(self, mock_post, dominant):
        emotions = {
            "anger": 0.1,
            "disgust": 0.1,
            "fear": 0.1,
            "joy": 0.1,
            "sadness": 0.1,
        }
        emotions[dominant] = 0.9
        mock_post.return_value = MockResponse(
            200,
            {"emotionPredictions": [{"emotion": emotions}]},
        )

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_dominant_emotion(self, mock_post):
        self.mock_emotions(mock_post, "joy")
        result = emotion_detector("I am delighted")
        self.assertEqual(result["dominant_emotion"], "joy")

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_anger(self, mock_post):
        self.mock_emotions(mock_post, "anger")
        result = emotion_detector("I hate this")
        self.assertEqual(result["dominant_emotion"], "anger")
        self.assertEqual(set(result), {
            "anger", "disgust", "fear", "joy", "sadness",
            "dominant_emotion",
        })

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_disgust(self, mock_post):
        self.mock_emotions(mock_post, "disgust")
        result = emotion_detector("This is disgusting")
        self.assertEqual(result["dominant_emotion"], "disgust")

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_fear(self, mock_post):
        self.mock_emotions(mock_post, "fear")
        result = emotion_detector("I am scared")
        self.assertEqual(result["dominant_emotion"], "fear")

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_sadness(self, mock_post):
        self.mock_emotions(mock_post, "sadness")
        result = emotion_detector("I feel sad")
        self.assertEqual(result["dominant_emotion"], "sadness")

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_empty_text_is_invalid(self, mock_post):
        result = emotion_detector("")
        mock_post.assert_not_called()
        self.assertIsNone(result["dominant_emotion"])
        self.assertEqual(
            emotion_predictor(""), "Invalid text! Please try again!"
        )

    @patch("emotion_detection.emotion_detection.requests.post")
    def test_bad_request_is_invalid(self, mock_post):
        mock_post.return_value = MockResponse(400, {})
        self.assertIsNone(emotion_detector("bad")["dominant_emotion"])


if __name__ == "__main__":
    unittest.main()
