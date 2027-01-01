(() => {
  // In the Android package, keep the curated Sources directory's link-pill
  // appearance while preserving its citation-only, offline navigation policy.
  // Other external anchors remain plain citations so the app stays self-contained.
  if (location.hostname !== "appassets.androidplatform.net") return;

  const message = "پیوند وب بیرونی در نسخهٔ نصب‌شده باز نمی‌شود";

  function isInsideSourcesDialog(anchor) {
    for (let node = anchor; node; node = node.parentElement) {
      if (node.id === "sources-dialog") return true;
    }
    return false;
  }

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
      const isSourceLink = isInsideSourcesDialog(anchor);
      const citation = document.createElement("span");
      citation.className = isSourceLink ? "citation-only-link source-link-pill" : "citation-only-link";
      citation.setAttribute("role", "note");
      citation.setAttribute("aria-label", `${label || "ارجاع منبع"}؛ ${message}`);
      if (isSourceLink) {
        // Keep the source directory's capsule layout in the offline APK while
        // retaining the existing policy that external sites do not open there.
        citation.title = message;
        citation.textContent = anchor.textContent.trim() || message;
      } else {
        citation.textContent = label ? `${label} · ${message}` : message;
      }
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
