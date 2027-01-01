(() => {
  "use strict";

  const REPORT_EMAIL = "ssadra635@gmail.com";

  function escapeAttribute(value) {
    return String(value ?? "")
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#039;");
  }

  function singleLine(value, limit) {
    return String(value ?? "")
      .replace(/[\r\n\t]+/g, " ")
      .replace(/[\u0000-\u001f\u007f]/g, "")
      .trim()
      .slice(0, limit);
  }

  function reportButton(type, targetId, reference) {
    if (!targetId || !["verse", "topic"].includes(type)) return "";
    return `<button type="button" class="community-report-button" data-community-report="true" data-report-type="${type}" data-report-target-id="${escapeAttribute(targetId)}" data-report-reference="${escapeAttribute(reference || "")}">گزارش محتوای نامناسب</button>`;
  }

  function mailto({ type, targetId, reference, reason, note }) {
    const typeLabel = type === "verse"
      ? "پیشنهاد آیه‌ای"
      : type === "topic"
        ? "پیشنهاد موضوعی"
        : "محتوای مشارکتی";
    const cleanNote = String(note ?? "").replace(/\u0000/g, "").trim().slice(0, 500);
    const body = [
      "سلام،",
      "لطفاً این محتوای عمومی را بازبینی کنید.",
      `نوع محتوا: ${typeLabel}`,
      `شناسهٔ محتوا: ${singleLine(targetId, 200) || "نامشخص"}`,
      `ارجاع: ${singleLine(reference, 300) || "نامشخص"}`,
      `دلیل گزارش: ${singleLine(reason, 200) || "نامشخص"}`,
      ...(cleanNote ? [`توضیح: ${cleanNote}`] : []),
      "",
      "این گزارش خودکار ارسال نمی‌شود؛ پیش از ارسال، متن را بررسی کنید.",
    ].join("\n");
    const subject = `گزارش محتوای عمومی قرآن پژوهه · ${typeLabel}`;
    return `mailto:${REPORT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  }

  window.ZehnyarCommunityReport = Object.freeze({ reportButton, mailto });
})();
