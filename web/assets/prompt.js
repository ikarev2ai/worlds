(() => {
  "use strict";

  const button = document.getElementById("copy-prompt");
  const prompt = document.getElementById("agent-prompt-text");
  const status = document.getElementById("copy-status");
  const messagesElement = document.getElementById("prompt-i18n");
  if (!button || !prompt || !status || !messagesElement) return;
  const messages = JSON.parse(messagesElement.textContent);

  function fallbackCopy(text) {
    const field = document.createElement("textarea");
    field.value = text;
    field.setAttribute("readonly", "");
    field.className = "clipboard-field";
    document.body.append(field);
    field.select();
    const copied = document.execCommand("copy");
    field.remove();
    if (!copied) throw new Error("Copy command was rejected");
  }

  async function copyPrompt() {
    try {
      const text = prompt.textContent;
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
      } else {
        fallbackCopy(text);
      }
      status.textContent = messages.copied;
    } catch (error) {
      status.textContent = messages.error;
    }
  }

  button.hidden = false;
  button.addEventListener("click", copyPrompt);
})();
