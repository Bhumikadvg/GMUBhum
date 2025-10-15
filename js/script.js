function check(ans){
  const out = document.getElementById('quiz-result');
  if(!out) return;
  if(ans === '8') {
    out.innerText = "✅ Correct! 2**3 equals 8.";
    out.style.color = "#43f6c9";
  } else {
    out.innerText = "❌ Try again!";
    out.style.color = "#f26a6a";
  }
} 