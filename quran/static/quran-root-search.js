(function registerQuranRootSearch(root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.QuranRootSearch = factory();
  }
})(typeof globalThis === "undefined" ? this : globalThis, function createQuranRootSearch() {
  "use strict";

  // Buckwalter letters used by Quranic Arabic Corpus morphology 0.4.
  // The source text is shipped verbatim; only root annotations are parsed at runtime.
  const BUCKWALTER_TO_ARABIC = Object.freeze({
    "'": "ء", "|": "آ", ">": "أ", "&": "ؤ", "<": "إ", "}": "ئ", "{": "ا",
    A: "ا", b: "ب", p: "ة", t: "ت", v: "ث", j: "ج", H: "ح", x: "خ",
    d: "د", "*": "ذ", r: "ر", z: "ز", s: "س", "$": "ش", S: "ص", D: "ض",
    T: "ط", Z: "ظ", E: "ع", g: "غ", f: "ف", q: "ق", k: "ك", l: "ل",
    m: "م", n: "ن", h: "ه", w: "و", Y: "ى", y: "ي",
  });

  function buckwalterToArabic(value = "") {
    return [...String(value)].map((letter) => BUCKWALTER_TO_ARABIC[letter] || letter).join("");
  }

  function normalizedKey(value, normalizeText) {
    return normalizeText(String(value || "")).replace(/\s+/g, "");
  }

  function addToSetMap(map, key, value) {
    if (!map.has(key)) map.set(key, new Set());
    map.get(key).add(value);
  }

  function containsExactPhrase(haystack, needle) {
    const words = String(haystack || "").trim().split(/\s+/).filter(Boolean);
    const phrase = String(needle || "").trim().split(/\s+/).filter(Boolean);
    if (!phrase.length || phrase.length > words.length) return false;
    outer: for (let start = 0; start <= words.length - phrase.length; start += 1) {
      for (let offset = 0; offset < phrase.length; offset += 1) {
        if (words[start + offset] !== phrase[offset]) continue outer;
      }
      return true;
    }
    return false;
  }

  function buildIndex(morphologyText, records, normalizeText) {
    if (typeof normalizeText !== "function") throw new TypeError("A Quran text normalizer is required");
    const rawByVerse = new Map();
    let rootAnnotations = 0;

    for (const line of String(morphologyText || "").split(/\r?\n/)) {
      if (!line || line[0] === "#") continue;
      const columns = line.split("\t");
      if (columns.length < 4) continue;
      const location = columns[0].match(/^\((\d+):(\d+):(\d+):\d+\)$/);
      const rootMatch = columns[3].match(/(?:^|\|)ROOT:([^|\s]+)/);
      if (!location || !rootMatch) continue;

      const verseId = `${location[1]}:${location[2]}`;
      const wordIndex = Number(location[3]) - 1;
      const root = normalizedKey(buckwalterToArabic(rootMatch[1]), normalizeText);
      if (!root || !Number.isInteger(wordIndex) || wordIndex < 0) continue;
      if (!rawByVerse.has(verseId)) rawByVerse.set(verseId, new Map());
      const byPosition = rawByVerse.get(verseId);
      if (!byPosition.has(wordIndex)) byPosition.set(wordIndex, new Set());
      byPosition.get(wordIndex).add(root);
      rootAnnotations += 1;
    }

    const rootToVerses = new Map();
    const surfaceToRoots = new Map();
    const rootsByVerse = new Map();
    let mappedRootPositions = 0;
    let unmatchedRootPositions = 0;

    for (const record of records || []) {
      const verseId = String(record.id || `${record.surah}:${record.ayah}`);
      const locationKey = `${record.surah}:${record.ayah}`;
      const text = record.arabicNormalized || normalizeText(record.arabic || "");
      const surfaces = String(text).split(/\s+/).filter(Boolean);
      const positions = rawByVerse.get(locationKey);
      const byRoot = new Map();
      if (positions) {
        for (const [wordIndex, roots] of positions.entries()) {
          const surface = surfaces[wordIndex];
          if (!surface) {
            unmatchedRootPositions += roots.size;
            continue;
          }
          for (const root of roots) {
            if (!byRoot.has(root)) byRoot.set(root, []);
            byRoot.get(root).push({ wordIndex, surface });
            addToSetMap(rootToVerses, root, verseId);
            addToSetMap(surfaceToRoots, surface, root);
            mappedRootPositions += 1;
          }
        }
      }
      rootsByVerse.set(verseId, byRoot);
    }

    return {
      rootToVerses,
      surfaceToRoots,
      rootsByVerse,
      stats: { rootAnnotations, mappedRootPositions, unmatchedRootPositions, rootCount: rootToVerses.size },
    };
  }

  function rootsForQuery(query, index, normalizeText) {
    if (!index) return [];
    const key = normalizedKey(query, normalizeText);
    if (!key) return [];
    if (index.rootToVerses.has(key)) return [key];
    return [...(index.surfaceToRoots.get(key) || [])];
  }

  function matchesRoot(record, query, index, normalizeText) {
    const id = String(record.id || `${record.surah}:${record.ayah}`);
    const knownRoots = index?.rootsByVerse?.get(id);
    if (!knownRoots) return [];
    return rootsForQuery(query, index, normalizeText)
      .filter((root) => knownRoots.has(root))
      .map((root) => {
        const occurrences = knownRoots.get(root) || [];
        return {
          root,
          forms: [...new Set(occurrences.map((item) => item.surface))],
          wordPositions: [...new Set(occurrences.map((item) => item.wordIndex + 1))],
        };
      });
  }

  return Object.freeze({
    buckwalterToArabic,
    buildIndex,
    containsExactPhrase,
    matchesRoot,
    rootsForQuery,
  });
});
