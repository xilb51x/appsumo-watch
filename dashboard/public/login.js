// Passcode overlay. Text is assigned with textContent. No HTML is parsed.

export function setGateOpen(gate, open) {
  if (!gate) return;
  gate.hidden = !open;
}

function statusText(body, fallback) {
  if (body && typeof body.error === "string" && body.error.trim() !== "") {
    return body.error.trim().slice(0, 200);
  }
  return fallback;
}

function safeStatus(text, passcode) {
  if (passcode && text.includes(passcode)) {
    return "Sign-in was not accepted.";
  }
  return text;
}

export function bindLogin(form, options) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const input = options.input;
    const message = options.message;
    const passcode = input && typeof input.value === "string" ? input.value : "";
    if (message) message.textContent = "Checking the passcode…";
    let response;
    try {
      response = await fetch("/api/auth", {
        method: "POST",
        credentials: "same-origin",
        headers: { Accept: "application/json", "Content-Type": "application/json" },
        body: JSON.stringify({ passcode }),
      });
    } catch {
      if (message) message.textContent = "The dashboard could not reach sign-in.";
      return;
    }
    let body = null;
    try {
      body = await response.json();
    } catch {
      body = null;
    }
    if (input) input.value = "";
    if (!response.ok) {
      if (message) message.textContent = safeStatus(statusText(body, "Sign-in was not accepted."), passcode);
      return;
    }
    if (message) message.textContent = "";
    if (typeof options.onSuccess === "function") options.onSuccess();
  });
}

export function bindLogout(button, options) {
  button.addEventListener("click", async () => {
    try {
      await fetch("/api/auth", {
        method: "DELETE",
        credentials: "same-origin",
        headers: { Accept: "application/json" },
      });
    } catch {
      // The browser still locks the page locally.
    }
    if (typeof options.onSignedOut === "function") options.onSignedOut();
  });
}
