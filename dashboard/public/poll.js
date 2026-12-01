// 60-second refresh. A hidden tab or an explicit pause clears the timer.

export const POLL_MS = 60000;

export function nextPoll(flags) {
  if (!flags || flags.paused || flags.hidden) return null;
  return POLL_MS;
}
