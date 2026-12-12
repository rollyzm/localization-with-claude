// Heuristic sweep for English left on a rendered page. Paste into the page's
// JS context (DevTools console, or any automation's evaluate()) on each route,
// once per role. Returns candidates only: brand names, protocol terms and user
// data will also match and must be classified by a human, never auto-fixed.
// Read-only: it changes nothing on the page and sends nothing anywhere.
(() => {
  const EN = /\b(the|and|your|with|you|for|is|are|yet|add|create|edit|delete|save|cancel|search|active|inactive|pending|completed|failed|status|name|new|loading|select|none|not found|enable|disable|connect|connected|view|details|settings|upload|download|copy|close|back|next|previous|showing|results|items|empty|error|success|untitled|unknown|deleted|default|draft|running|paused|scheduled|canceled|cancelled|trialing|true|false|null|undefined|minutes|seconds|today|yesterday)\b/i;
  const SNAKE = /^[a-z]+(_[a-z]+)+$/; // enum or identifier printed as text
  const hit = (s) => EN.test(s) || SNAKE.test(s);
  const out = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    const el = n.parentElement;
    if (!el || ["SCRIPT", "STYLE", "NOSCRIPT"].includes(el.tagName)) continue;
    const r = el.getBoundingClientRect();
    if (!r.width && !r.height) continue; // not rendered
    const t = n.textContent.trim();
    if (t.length > 1 && hit(t)) out.add("text: " + t.slice(0, 120));
  }
  for (const el of document.querySelectorAll("[placeholder],[aria-label],[title],img[alt]")) {
    for (const a of ["placeholder", "aria-label", "title", "alt"]) {
      const v = el.getAttribute(a);
      if (v && hit(v)) out.add(a + ": " + v.slice(0, 120));
    }
  }
  return [...out];
})();
