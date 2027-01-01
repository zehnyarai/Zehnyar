(() => {
  // Keep the packaged Android build self-contained: source names remain visible
  // as bibliographic citations, while external anchors cannot navigate away.
  // The browser-based PWA retains its actionable reference links.
  if (location.hostname !== "appassets.androidplatform.net") return;

  const message = "پیوند وب بیرونی در نسخهٔ نصب‌شده باز نمی‌شود";

  function disableExternalAnchors(root = document) {
    const anchors = [];
    if (root instanceof HTMLAnchorElement) anchors.push(root);
    if (root.querySelectorAll) anchors.push(...root.querySelectorAll("a[href]"));

    for (const anchor of anchors) {
      if (anchor.dataset.mobileExternalFiltered === "true") continue;
      let target;
      try {
        target = new URL(anchor.getAttribute("href"), location.href);
      } catch {
        continue;
      }
      if (!["http:", "https:"].includes(target.protocol) || target.origin === location.origin) continue;

      const label = anchor.textContent.trim().replace(/\s*↗\s*$/, "");
      const citation = document.createElement("span");
      citation.className = "citation-only-link";
      citation.setAttribute("role", "note");
      citation.setAttribute("aria-label", `${label || "ارجاع منبع"}؛ ${message}`);
      citation.textContent = label ? `${label} · ${message}` : message;
      anchor.replaceWith(citation);
    }
  }

  disableExternalAnchors();
  const observer = new MutationObserver((records) => {
    for (const record of records) {
      for (const node of record.addedNodes) {
        if (node.nodeType === Node.ELEMENT_NODE) disableExternalAnchors(node);
      }
    }
  });
  observer.observe(document.documentElement, { childList: true, subtree: true });
})();
