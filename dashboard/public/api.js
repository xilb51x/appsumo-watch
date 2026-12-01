// Same-origin reads of the dashboard API. Paths are built in urlstate.js.

export async function getJson(path) {
  if (typeof path !== "string" || !path.startsWith("/api/")) {
    throw new Error("Request path is not an API path");
  }
  const response = await fetch(path, { headers: { Accept: "application/json" } });
  let body = null;
  try {
    body = await response.json();
  } catch {
    body = null;
  }
  if (!response.ok) {
    const message = body && typeof body.error === "string" && body.error.trim() !== ""
      ? body.error.trim().slice(0, 200)
      : "The dashboard could not load data (" + response.status + ").";
    throw new Error(message);
  }
  if (body == null || typeof body !== "object") {
    throw new Error("The dashboard received an unexpected response.");
  }
  return body;
}
