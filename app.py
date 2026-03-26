import os
import random

from flask import Flask, jsonify, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)
LEADERBOARD = []

QUESTIONS = [
    {
        "id": 1,
        "question": "What does CI in CI/CD stand for?",
        "options": ["Continuous Integration", "Continuous Inspection", "Code Isolation", "Container Integration"],
        "answer": 0,
        "explanation": "Continuous Integration means frequently merging and validating code changes.",
    },
    {
        "id": 2,
        "question": "Which cloud service model provides virtual machines, storage, and networking?",
        "options": ["SaaS", "PaaS", "IaaS", "FaaS"],
        "answer": 2,
        "explanation": "IaaS provides foundational infrastructure resources.",
    },
    {
        "id": 3,
        "question": "Which tool is commonly used for container orchestration?",
        "options": ["Docker Compose", "Kubernetes", "Ansible", "Terraform"],
        "answer": 1,
        "explanation": "Kubernetes is a standard platform for container orchestration.",
    },
    {
        "id": 4,
        "question": "What is the main benefit of Infrastructure as Code (IaC)?",
        "options": [
            "Manual server setup",
            "Repeatable and version-controlled infrastructure",
            "No need for cloud accounts",
            "Eliminates monitoring",
        ],
        "answer": 1,
        "explanation": "IaC enables consistent and repeatable environments.",
    },
    {
        "id": 5,
        "question": "Which AWS service is used for object storage?",
        "options": ["EC2", "RDS", "S3", "Lambda"],
        "answer": 2,
        "explanation": "Amazon S3 is AWS object storage.",
    },
    {
        "id": 6,
        "question": "In DevOps, what is a deployment pipeline?",
        "options": [
            "A physical network pipe",
            "A sequence of automated stages from build to release",
            "A database backup strategy",
            "A container image format",
        ],
        "answer": 1,
        "explanation": "Pipelines automate build, test, and deployment steps.",
    },
    {
        "id": 7,
        "question": "Which practice helps catch defects early in the delivery process?",
        "options": ["Late manual testing", "Continuous testing", "Skipping code reviews", "Rare releases"],
        "answer": 1,
        "explanation": "Continuous testing helps detect issues early.",
    },
    {
        "id": 8,
        "question": "What is one purpose of monitoring in cloud systems?",
        "options": [
            "To reduce all costs to zero",
            "To detect performance issues and incidents",
            "To replace backups",
            "To avoid logging",
        ],
        "answer": 1,
        "explanation": "Monitoring helps teams detect and respond to incidents quickly.",
    },
    {
        "id": 9,
        "question": "Which Terraform command previews infrastructure changes before applying them?",
        "options": ["terraform init", "terraform apply", "terraform plan", "terraform destroy"],
        "answer": 2,
        "explanation": "`terraform plan` shows intended infrastructure changes.",
    },
    {
        "id": 10,
        "question": "What does blue-green deployment primarily reduce?",
        "options": ["Code quality", "Downtime and deployment risk", "Need for testing", "Cloud usage"],
        "answer": 1,
        "explanation": "Blue-green deployment enables safer rollouts with fast rollback.",
    },
]


def performance_message(score, total):
    percent = (score / total) * 100
    if percent == 100:
        return "Perfect score! You are a Cloud + DevOps champion."
    if percent >= 80:
        return "Great job! Strong cloud and DevOps fundamentals."
    if percent >= 60:
        return "Nice work. Keep practicing CI/CD, IaC, and operations concepts."
    return "Good start. Review key DevOps and cloud basics, then try again."


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/questions")
def get_questions():
    questions = [
        {
            "id": q["id"],
            "question": q["question"],
            "options": q["options"],
            "correctAnswer": q["answer"],
            "explanation": q["explanation"],
        }
        for q in QUESTIONS
    ]
    random.shuffle(questions)
    return jsonify({"questions": questions})


@app.post("/api/submit")
def submit_answers():
    payload = request.get_json(silent=True) or {}
    answers = payload.get("answers", [])

    answer_map = {item["id"]: item["answer"] for item in answers if "id" in item and "answer" in item}
    score = 0
    results = []

    for q in QUESTIONS:
        selected = answer_map.get(q["id"], -1)
        correct = selected == q["answer"]
        if correct:
            score += 1
        results.append(
            {
                "id": q["id"],
                "question": q["question"],
                "selected": selected,
                "correctAnswer": q["answer"],
                "correct": correct,
                "explanation": q["explanation"],
            }
        )

    return jsonify(
        {
            "score": score,
            "total": len(QUESTIONS),
            "message": performance_message(score, len(QUESTIONS)),
            "results": results,
        }
    )


@app.post("/api/leaderboard")
def update_leaderboard():
    payload = request.get_json(silent=True) or {}
    name = str(payload.get("name", "Player")).strip() or "Player"
    score = int(payload.get("score", 0))
    total = int(payload.get("total", len(QUESTIONS)))
    completion_seconds = int(payload.get("completionSeconds", 0))

    entry = {
        "name": name[:20],
        "score": max(0, score),
        "total": max(1, total),
        "completionSeconds": max(0, completion_seconds),
    }
    LEADERBOARD.append(entry)

    # Higher score is better; tie-breaker is faster completion time.
    LEADERBOARD.sort(key=lambda item: (-item["score"], item["completionSeconds"]))
    top_entries = LEADERBOARD[:10]

    return jsonify({"leaderboard": top_entries})


@app.get("/api/leaderboard")
def get_leaderboard():
    top_entries = sorted(LEADERBOARD, key=lambda item: (-item["score"], item["completionSeconds"]))[:10]
    return jsonify({"leaderboard": top_entries})


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
