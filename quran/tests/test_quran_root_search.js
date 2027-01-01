const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const QuranRootSearch = require("../static/quran-root-search.js");

const root = path.resolve(__dirname, "..");
const corpus = JSON.parse(fs.readFileSync(path.join(root, "static/offline-corpus.json"), "utf8")).verses;
const morphology = fs.readFileSync(path.join(root, "static/quranic-corpus-morphology-0.4.txt"), "utf8");
const normalize = (value = "") => String(value)
  .replace(/[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u08d4-\u08ff]/g, "")
  .replace(/[ٱأإآ]/g, "ا")
  .replace(/ى/g, "ی")
  .replace(/ي/g, "ی")
  .replace(/ئ/g, "ی")
  .replace(/ؤ/g, "و")
  .replace(/ك/g, "ک")
  .replace(/ة/g, "ه")
  .replace(/[ـ‌]/g, " ")
  .replace(/[^\w\s\u0600-\u06ff]/g, " ")
  .replace(/\s+/g, " ")
  .trim()
  .toLowerCase();
const records = corpus.map((row) => ({
  id: `${row[0]}:${row[1]}`,
  surah: row[0],
  ayah: row[1],
  arabic: row[2],
  arabicNormalized: normalize(row[2]),
}));
const index = QuranRootSearch.buildIndex(morphology, records, normalize);
const byId = new Map(records.map((record) => [record.id, record]));

assert.ok(index.rootToVerses.has("لبس"), "the source root لبس should be indexed");
assert.ok(index.rootToVerses.has("کتب"), "the source root كتب should be normalized and indexed");
assert.equal(index.stats.unmatchedRootPositions, 0, "all tagged root positions should map to Quran text words");
assert.ok(QuranRootSearch.matchesRoot(byId.get("2:187"), "لبس", index, normalize).length);
assert.ok(QuranRootSearch.matchesRoot(byId.get("2:187"), "لباس", index, normalize).length,
  "an exact inflected form should resolve to its attested root");
assert.ok(QuranRootSearch.matchesRoot(byId.get("2:2"), "كتب", index, normalize).length,
  "a root should match another form in the same morphological family");

assert.equal(QuranRootSearch.containsExactPhrase("الباس", "لباس"), false,
  "a word inside another word must not count as an exact match");
const alBaAsRecords = records.filter((record) => record.arabicNormalized.split(" ").includes("الباس"));
assert.ok(alBaAsRecords.length, "the corpus should include the normalized word البأس");
assert.ok(alBaAsRecords.every((record) =>
  !QuranRootSearch.matchesRoot(record, "لبس", index, normalize).length),
"the root لبس must not capture البأس just because its spelling contains a partial sequence");

console.log(`Quran root search OK: ${index.stats.rootCount} roots, ${index.stats.mappedRootPositions} mapped word annotations`);
