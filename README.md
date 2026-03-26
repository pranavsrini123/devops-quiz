# Cloud + DevOps Quiz Application

A deployable web quiz app focused on cloud computing and DevOps concepts.

## Local run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the app:

```bash
python app.py
```

3. Open:

[http://localhost:8000](http://localhost:8000)

## Deploy with Docker

1. Build image:

```bash
docker build -t cloud-devops-quiz .
```

2. Run container:

```bash
docker run -p 8000:8000 cloud-devops-quiz
```

3. Open:

[http://localhost:8000](http://localhost:8000)

## App features

- 10 Cloud + DevOps multiple-choice questions
- Randomized question order
- Score calculation via backend API
- Explanation feedback for each question
- Production-ready container startup with `gunicorn`

## Notes

- Original terminal version is still available in `quiz_game.py`.
