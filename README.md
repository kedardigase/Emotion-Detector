# Final project

A Flask and Watson NLP emotion detection application.

## Run locally

```bash
pip install -r requirements.txt
python server.py
```

Open `http://localhost:5000`.

## API

Send a text value to `/emotionDetector`:

```text
/emotionDetector?textToAnalyze=I%20am%20happy
```
