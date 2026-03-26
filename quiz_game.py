import random


QUESTIONS = [
    {
        "question": "What does CI in CI/CD stand for?",
        "options": ["Continuous Integration", "Continuous Inspection", "Code Isolation", "Container Integration"],
        "answer": 0,
        "explanation": "Continuous Integration means frequently merging and validating code changes.",
    },
    {
        "question": "Which cloud service model provides virtual machines, storage, and networking?",
        "options": ["SaaS", "PaaS", "IaaS", "FaaS"],
        "answer": 2,
        "explanation": "IaaS (Infrastructure as a Service) provides foundational infrastructure resources.",
    },
    {
        "question": "Which tool is commonly used for container orchestration?",
        "options": ["Docker Compose", "Kubernetes", "Ansible", "Terraform"],
        "answer": 1,
        "explanation": "Kubernetes is the standard platform for orchestrating containerized workloads.",
    },
    {
        "question": "What is the main benefit of Infrastructure as Code (IaC)?",
        "options": [
            "Manual server setup",
            "Repeatable and version-controlled infrastructure",
            "No need for cloud accounts",
            "Eliminates monitoring",
        ],
        "answer": 1,
        "explanation": "IaC enables consistent, repeatable environments managed like application code.",
    },
    {
        "question": "Which AWS service is used for object storage?",
        "options": ["EC2", "RDS", "S3", "Lambda"],
        "answer": 2,
        "explanation": "Amazon S3 is AWS's object storage service.",
    },
    {
        "question": "In DevOps, what is a deployment pipeline?",
        "options": [
            "A physical network pipe",
            "A sequence of automated stages from build to release",
            "A database backup strategy",
            "A container image format",
        ],
        "answer": 1,
        "explanation": "Pipelines automate build, test, and deployment steps to deliver software quickly and safely.",
    },
    {
        "question": "Which practice helps catch defects early in the delivery process?",
        "options": ["Late manual testing", "Continuous testing", "Skipping code reviews", "Rare releases"],
        "answer": 1,
        "explanation": "Continuous testing surfaces issues earlier and reduces release risk.",
    },
    {
        "question": "What is one purpose of monitoring in cloud systems?",
        "options": [
            "To reduce all costs to zero",
            "To detect performance issues and incidents",
            "To replace backups",
            "To avoid logging",
        ],
        "answer": 1,
        "explanation": "Monitoring helps track health and performance so teams can respond to issues quickly.",
    },
    {
        "question": "Which Terraform command previews infrastructure changes before applying them?",
        "options": ["terraform init", "terraform apply", "terraform plan", "terraform destroy"],
        "answer": 2,
        "explanation": "`terraform plan` shows what changes Terraform intends to make.",
    },
    {
        "question": "What does blue-green deployment primarily reduce?",
        "options": ["Code quality", "Downtime and deployment risk", "Need for testing", "Cloud usage"],
        "answer": 1,
        "explanation": "Blue-green deployment enables near-zero-downtime cutovers with fast rollback options.",
    },
]


def ask_question(index, question_data):
    print(f"\nQuestion {index}: {question_data['question']}")
    for option_index, option in enumerate(question_data["options"], start=1):
        print(f"  {option_index}. {option}")

    while True:
        user_input = input("Your answer (1-4): ").strip()
        if user_input in {"1", "2", "3", "4"}:
            selected = int(user_input) - 1
            is_correct = selected == question_data["answer"]
            if is_correct:
                print("Correct!")
            else:
                correct_option = question_data["options"][question_data["answer"]]
                print(f"Not quite. Correct answer: {correct_option}")
            print(f"Why: {question_data['explanation']}")
            return is_correct
        print("Please enter a valid choice: 1, 2, 3, or 4.")


def performance_message(score, total):
    percent = (score / total) * 100
    if percent == 100:
        return "Perfect score! You're a Cloud + DevOps champion."
    if percent >= 80:
        return "Great job! Strong cloud and DevOps fundamentals."
    if percent >= 60:
        return "Nice work. Keep practicing CI/CD, IaC, and operations concepts."
    return "Good start. Review key DevOps and cloud basics, then try again."


def play_game():
    print("=" * 58)
    print("      Cloud + DevOps Quiz Game")
    print("=" * 58)
    print("Answer each multiple-choice question by typing 1, 2, 3, or 4.")

    questions = QUESTIONS[:]
    random.shuffle(questions)
    score = 0

    for index, question in enumerate(questions, start=1):
        if ask_question(index, question):
            score += 1

    print("\n" + "-" * 58)
    print(f"Final score: {score}/{len(questions)}")
    print(performance_message(score, len(questions)))
    print("-" * 58)


def main():
    while True:
        play_game()
        replay = input("\nPlay again? (y/n): ").strip().lower()
        if replay not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
