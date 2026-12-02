const questionBox = document.getElementById("question");
const languageBox = document.getElementById("language");
const answerBox = document.getElementById("answer");
const statusBox = document.getElementById("status");
const askBtn = document.getElementById("askBtn");
const micBtn = document.getElementById("micBtn");
const speakBtn = document.getElementById("speakBtn");

let latestAnswer = "";

askBtn.addEventListener("click", askQuestion);

async function askQuestion() {
  const question = questionBox.value.trim();
  if (!question) {
    statusBox.textContent = "Please type a question or use the Speak button.";
    return;
  }
  askBtn.disabled = true;
  speakBtn.disabled = true;
  statusBox.textContent = "AGRI VOICE is preparing your answer...";
  answerBox.textContent = "";

  try {
    const response = await fetch("/ask", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({question, language: languageBox.value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Something went wrong.");
    latestAnswer = data.answer;
    answerBox.textContent = latestAnswer;
    speakBtn.disabled = false;
    statusBox.textContent = "Answer ready!";
  } catch (error) {
    answerBox.textContent = "Sorry, I could not get an answer.";
    statusBox.textContent = error.message;
  } finally {
    askBtn.disabled = false;
  }
}

document.querySelectorAll(".example").forEach(button => {
  button.addEventListener("click", () => {
    questionBox.value = button.textContent;
    questionBox.focus();
  });
});

micBtn.addEventListener("click", () => {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    statusBox.textContent = "Voice input is not supported in this browser. Please type your question.";
    return;
  }
  const recognition = new SpeechRecognition();
  const locale = {English: "en-IN", Tamil: "ta-IN", Hindi: "hi-IN"};
  recognition.lang = locale[languageBox.value];
  recognition.interimResults = false;
  recognition.onstart = () => statusBox.textContent = "Listening...";
  recognition.onresult = event => {
    questionBox.value = event.results[0][0].transcript;
    statusBox.textContent = "Voice captured. Press Ask AGRI VOICE.";
  };
  recognition.onerror = () => statusBox.textContent = "Could not recognize speech. Try again or type your question.";
  recognition.start();
});

speakBtn.addEventListener("click", () => {
  if (!latestAnswer || !("speechSynthesis" in window)) return;
  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(latestAnswer);
  utterance.lang = {English: "en-IN", Tamil: "ta-IN", Hindi: "hi-IN"}[languageBox.value];
  window.speechSynthesis.speak(utterance);
});
