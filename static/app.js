let questions = [];
let currentIndex = 0;
let answers = [];
let score = 0;
let streak = 0;
let timeLeft = 15;
let timer = null;
let locked = false;
let totalTimeLeft = 120;
let totalTimer = null;
let quizStartTimestamp = 0;
let submitted = false;
let playerName = "";

const quizContainer = document.getElementById("quiz");
const resultContainer = document.getElementById("result");
const landingPage = document.getElementById("landing-page");
const gamePage = document.getElementById("game-page");
const studentBtn = document.getElementById("student-btn");
const nextBtn = document.getElementById("next-btn");
const startBtn = document.getElementById("start-btn");
const startScreen = document.getElementById("start-screen");
const playerNameInput = document.getElementById("player-name");
const scoreValue = document.getElementById("score-value");
const streakValue = document.getElementById("streak-value");
const timerValue = document.getElementById("timer-value");
const totalTimerValue = document.getElementById("total-timer-value");
const progressBar = document.getElementById("progress-bar");
const progressLabel = document.getElementById("progress-label");

function updateHud() {
  scoreValue.textContent = String(score);
  streakValue.textContent = String(streak);
  timerValue.textContent = String(timeLeft);
  totalTimerValue.textContent = String(totalTimeLeft);
}

function updateProgress() {
  const total = questions.length || 1;
  const done = Math.min(currentIndex + 1, total);
  progressLabel.textContent = `Question ${done} of ${total}`;
  progressBar.style.width = `${(done / total) * 100}%`;
}

function clearTimer() {
  if (timer) {
    window.clearInterval(timer);
    timer = null;
  }
}

function clearTotalTimer() {
  if (totalTimer) {
    window.clearInterval(totalTimer);
    totalTimer = null;
  }
}

function lockOptions() {
  const optionButtons = document.querySelectorAll(".option-btn");
  optionButtons.forEach((btn) => {
    btn.disabled = true;
    btn.classList.add("option-disabled");
  });
}

function startTimer() {
  clearTimer();
  timeLeft = 15;
  updateHud();

  timer = window.setInterval(() => {
    timeLeft -= 1;
    updateHud();
    if (timeLeft <= 0) {
      clearTimer();
      if (!locked) {
        handleAnswer(-1);
      }
    }
  }, 1000);
}

function startTotalTimer() {
  clearTotalTimer();
  totalTimeLeft = 120;
  quizStartTimestamp = Date.now();
  updateHud();

  totalTimer = window.setInterval(() => {
    totalTimeLeft -= 1;
    updateHud();
    if (totalTimeLeft <= 0) {
      clearTotalTimer();
      clearTimer();
      if (!locked) {
        handleAnswer(-1);
      }
      window.setTimeout(() => {
        submitQuiz();
      }, 800);
    }
  }, 1000);
}

function renderQuestion() {
  const q = questions[currentIndex];
  if (!q) {
    return;
  }

  updateProgress();
  nextBtn.disabled = true;
  locked = false;

  const colors = ["option-a", "option-b", "option-c", "option-d"];
  const labels = ["A", "B", "C", "D"];
  const optionsHtml = q.options
    .map(
      (opt, index) => `
      <button class="option-btn ${colors[index]}" data-answer="${index}">
        ${labels[index]}. ${opt}
      </button>
    `
    )
    .join("");

  quizContainer.innerHTML = `
    <article class="question">
      <h2>${q.question}</h2>
      ${optionsHtml}
    </article>
  `;

  document.querySelectorAll(".option-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const value = Number(btn.dataset.answer);
      if (!locked) {
        handleAnswer(value);
      }
    });
  });

  startTimer();
}

function handleAnswer(selectedAnswer) {
  locked = true;
  clearTimer();
  lockOptions();
  nextBtn.disabled = false;

  answers.push({ id: q.id, answer: selectedAnswer });
}

async function submitQuiz() {
  if (submitted) {
    return;
  }
  submitted = true;
  clearTimer();
  clearTotalTimer();

  const response = await fetch("/api/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answers }),
  });
  const data = await response.json();
  const completionSeconds = Math.max(0, Math.floor((Date.now() - quizStartTimestamp) / 1000));

  const boardResponse = await fetch("/api/leaderboard", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      name: playerName,
      score: data.score,
      total: data.total,
      completionSeconds,
    }),
  });
  const boardData = await boardResponse.json();

  const lines = [
    `<h2>Final Score: ${data.score}/${data.total}</h2>`,
    `<p>${data.message}</p><p>Completion time: ${completionSeconds}s</p>`,
    "<hr/>",
  ];

  data.results.forEach((item) => {
    const status = item.correct ? "correct" : "incorrect";
    const marker = item.correct ? "✔" : "✖";
    lines.push(`<p class="${status}"><strong>${marker} ${item.question}</strong><br/>${item.explanation}</p>`);
  });

  resultContainer.innerHTML = lines.join("");
  const leaderboardHtml = [
    '<div class="leaderboard"><h3>Leaderboard (Top 10)</h3><ol>',
    ...boardData.leaderboard.map(
      (entry) => `<li><strong>${entry.name}</strong> - ${entry.score}/${entry.total} in ${entry.completionSeconds}s</li>`
    ),
    "</ol></div>",
  ].join("");
  resultContainer.innerHTML += leaderboardHtml;
  resultContainer.classList.remove("hidden");
  quizContainer.innerHTML = "<h2>Game complete! Check your results below.</h2>";
  nextBtn.disabled = true;
  score = data.score;
  streak = 0;
  updateHud();
}

function handleNext() {
  if (!locked || submitted) {
    return;
  }
  currentIndex += 1;
  if (currentIndex >= questions.length) {
    submitQuiz();
    return;
  }
  renderQuestion();
}

async function loadQuiz() {
  clearTimer();
  clearTotalTimer();
  resultContainer.classList.add("hidden");
  resultContainer.innerHTML = "";

  currentIndex = 0;
  answers = [];
  score = 0;
  streak = 0;
  timeLeft = 15;
  locked = false;
  totalTimeLeft = 120;
  submitted = false;
  updateHud();

  const response = await fetch("/api/questions");
  const data = await response.json();
  questions = data.questions;

  startTotalTimer();
  renderQuestion();
}

function startGame() {
  const value = playerNameInput.value.trim();
  playerName = value || "Player";
  startScreen.classList.add("hidden");
  loadQuiz();
}

function resetToStart() {
  clearTimer();
  clearTotalTimer();
  submitted = false;
  startScreen.classList.remove("hidden");
  resultContainer.classList.add("hidden");
  quizContainer.innerHTML = "<h2>Enter your name above, then start the quiz.</h2>";
  nextBtn.disabled = true;
  startScreen.classList.remove("hidden");
}

function enterStudentMode() {
  landingPage.classList.add("hidden");
  gamePage.classList.remove("hidden");
  resetToStart();
}

nextBtn.addEventListener("click", handleNext);
startBtn.addEventListener("click", startGame);
studentBtn.addEventListener("click", enterStudentMode);
playerNameInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    startGame();
  }
});

enterStudentMode();
landingPage.classList.remove("hidden");
gamePage.classList.add("hidden");
