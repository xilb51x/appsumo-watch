// Same-origin reads of the dashboard API. Paths are built in urlstate.js.

export class ApiError extends Error {
  constructor(message, status, retryAfterSeconds) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.retryAfterSeconds = retryAfterSeconds == null ? null : retryAfterSeconds;
  }
}

function readErrorMessage(body, status) {
  const message = body && typeof body.error === "string" && body.error.trim() !== ""
    ? body.error.trim().slice(0, 200)
    : "The dashboard could not load data (" + status + ").";
  const retry = body && typeof body.retry_after_seconds === "number" && Number.isFinite(body.retry_after_seconds)
    ? body.retry_after_seconds
    : null;
  return new ApiError(message, status, retry);
}

export async function getJson(path) {
  if (typeof path !== "string" || !path.startsWith("/api/")) {
    throw new Error("Request path is not an API path");
  }
  const response = await fetch(path, { credentials: "same-origin", headers: { Accept: "application/json" } });
  let body = null;
  try {
    body = await response.json();
  } catch {
    body = null;
  }
  if (!response.ok) {
    throw readErrorMessage(body, response.status);
  }
  if (body == null || typeof body !== "object") {
    throw new Error("The dashboard received an unexpected response.");
  }
  return body;
}

export async function postJson(path, payload) {
  if (typeof path !== "string" || !path.startsWith("/api/")) {
    throw new ApiError("Request path is not an API path", 0, null);
  }
  const response = await fetch(path, {
    method: "POST",
    credentials: "same-origin",
    headers: { Accept: "application/json", "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  let body = null;
  try {
    body = await response.json();
  } catch {
    body = null;
  }
  if (!response.ok) {
    throw readErrorMessage(body, response.status);
  }
  if (body == null || typeof body !== "object") {
    throw new ApiError("The dashboard received an unexpected response.", response.status, null);
  }
  return body;
}

let dossierIndexPromise = null;

/** Static list of built dossiers (/dossiers/index.json). A missing or bad file means no dossier links; it never breaks the Detail sheet. */
export function getDossierIndex() {
  if (dossierIndexPromise == null) {
    dossierIndexPromise = fetch("/dossiers/index.json", { credentials: "same-origin", headers: { Accept: "application/json" } })
      .then((r) => (r.ok ? r.json() : null))
      .then((b) => (b && typeof b === "object" && Array.isArray(b.slugs) ? b : null))
      .catch(() => null);
  }
  return dossierIndexPromise;
}
