// Investigate button state. The drill-down posts one slug, then polls the deal
// until last_fetched_at changes or five minutes pass.

export const INVESTIGATE_TIMEOUT_MS = 5 * 60 * 1000;
export const INVESTIGATE_POLL_MS = 15000;

const PHASES = ["idle", "pending", "success", "cooldown", "error", "timeout"];

export function retryLabel(seconds) {
  const n = Math.max(1, Math.ceil(Number(seconds) || 1));
  if (n < 60) {
    return "Try again in " + n + " seconds.";
  }
  const minutes = Math.ceil(n / 60);
  return "Try again in " + minutes + " minutes.";
}

export function investigateView(raw) {
  const phase = raw && PHASES.includes(raw.phase) ? raw.phase : "idle";
  const custom = raw && typeof raw.message === "string" ? raw.message : "";
  const message = custom || (phase === "idle" ? "Re-fetch this deal from its public AppSumo page." : "");
  return {
    phase,
    message,
    label: phase === "pending" ? "Investigating\u2026" : "Investigate",
    disabled: phase === "pending" || phase === "cooldown",
  };
}

function fetchedAt(body) {
  const deal = body && body.deal;
  return deal && typeof deal.last_fetched_at === "string" ? deal.last_fetched_at : "";
}

function messageOf(err) {
  const text = err instanceof Error ? err.message : "Investigate failed";
  return text.trim().slice(0, 200) || "Investigate failed";
}

export async function runInvestigate(opts) {
  const slug = opts.slug;
  const baseline = typeof opts.baseline === "string" ? opts.baseline : "";
  const timeoutMs = opts.timeoutMs == null ? INVESTIGATE_TIMEOUT_MS : opts.timeoutMs;
  const pollMs = opts.pollMs == null ? INVESTIGATE_POLL_MS : opts.pollMs;
  const now = opts.now || (() => Date.now());
  const wait = opts.wait || ((ms) => new Promise((resolve) => setTimeout(resolve, ms)));
  const onUpdate = opts.onUpdate || (() => {});
  onUpdate({ phase: "pending", message: "Investigate requested. Waiting for a fresh fetch." });
  try {
    await opts.post(slug);
  } catch (err) {
    const status = err && typeof err.status === "number" ? err.status : 0;
    if (status === 429) {
      const retry = retryLabel(err.retryAfterSeconds);
      onUpdate({ phase: "cooldown", message: messageOf(err) + " " + retry });
      return "cooldown";
    }
    onUpdate({ phase: "error", message: messageOf(err) });
    return "error";
  }
  const started = now();
  while (now() - started < timeoutMs) {
    await wait(pollMs);
    if (now() - started >= timeoutMs) {
      break;
    }
    try {
      const body = await opts.loadDeal(slug);
      if (fetchedAt(body) !== baseline) {
        onUpdate({ phase: "success", message: "Investigate finished. This deal was refreshed." });
        return "success";
      }
    } catch {
      // A single poll failure keeps waiting until the timeout.
    }
  }
  onUpdate({ phase: "timeout", message: "Investigate timed out after 5 minutes." });
  return "timeout";
}
