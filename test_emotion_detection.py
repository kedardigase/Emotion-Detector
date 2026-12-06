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
    @patch("emotion_detection.emotion_detection.requests.post")
    def test_dominant_emotion(self, mock_post):
        mock_post.return_value = MockResponse(
            200,
            {
                "emotionPredictions": [
                    {
                        "emotion": {
                            "anger": 0.1,
                            "disgust": 0.2,
                            "fear": 0.3,
                            "joy": 0.8,
                            "sadness": 0.4,
                        }
                    }
                ]
            },
        )
        result = emotion_detector("I am delighted")
        self.assertEqual(result["dominant_emotion"], "joy")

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
