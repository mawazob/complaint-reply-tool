const button = document.getElementById("generate-btn");
const complaintBox = document.getElementById("complaint");
const replyBox = document.getElementById("reply");
const copyButton = document.getElementById("copy-btn");
const toneSelect = document.getElementById("tone");

button.addEventListener("click", async function () {
  button.disabled = true;
  button.textContent = "Generating...";
  replyBox.textContent = "";
  copyButton.style.display = "none";

  try {
    const response = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ complaint: complaintBox.value, tone: toneSelect.value })
    });

    const data = await response.json();

    if (response.ok) {
      replyBox.textContent = data.reply;
      copyButton.style.display = "inline-block";
    } else {
      replyBox.textContent = data.error;
    }
  } catch (error) {
    replyBox.textContent = "Something went wrong. Please try again.";
  }

  button.disabled = false;
  button.textContent = "Generate Reply";
});

copyButton.addEventListener("click", async function () {
  try {
    await navigator.clipboard.writeText(replyBox.textContent);
    copyButton.textContent = "Copied!";
  } catch (error) {
    copyButton.textContent = "Copy failed";
  }

  setTimeout(function () {
    copyButton.textContent = "Copy reply";
  }, 2000);
});