document.addEventListener("DOMContentLoaded", () => {
  const input = document.getElementById("textToAnalyze");
  const button = document.getElementById("analyzeButton");
  const response = document.getElementById("system_response");

  button.addEventListener("click", async () => {
    const params = new URLSearchParams({ textToAnalyze: input.value });
    const result = await fetch(`/emotionDetector?${params}`);
    response.textContent = await result.text();
  });
});
