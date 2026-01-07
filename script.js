// Dark/light mode toggle
const toggleBtn = document.getElementById('toggleMode');
toggleBtn.addEventListener('click', () => {
  document.body.classList.toggle('dark-mode');
  document.body.classList.toggle('light-mode');
  if (document.body.classList.contains('dark-mode')) {
    toggleBtn.textContent = "Switch to Light Mode";
  } else {
    toggleBtn.textContent = "Switch to Dark Mode";
  }
});

// Send message function
function sendMessage() {
  const input = document.getElementById('userInput').value.trim();
  const lang = document.getElementById('language').value;
  const chatlogs = document.getElementById('chatlogs');

  if (!input) return;

  // User message
  const userMsg = document.createElement('div');
  userMsg.classList.add('message', 'user');
  userMsg.textContent = input;
  chatlogs.appendChild(userMsg);

  // Fetch bot response
  fetch('http://127.0.0.1:5000/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: input, lang: lang })
  })
  .then(res => res.json())
  .then(data => {
    const botMsg = document.createElement('div');
    botMsg.classList.add('message', 'bot');
    botMsg.textContent = data.answer;
    chatlogs.appendChild(botMsg);
    chatlogs.scrollTop = chatlogs.scrollHeight;
  })
  .catch(err => console.error(err));

  document.getElementById('userInput').value = '';
}
