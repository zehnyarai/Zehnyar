const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const sourcePath = path.join(__dirname, "..", "static", "community-report.js");
const sandbox = { window: {} };
vm.runInNewContext(fs.readFileSync(sourcePath, "utf8"), sandbox, { filename: sourcePath });
const report = sandbox.window.ZehnyarCommunityReport;

test("report button only accepts supported community types and escapes data attributes", () => {
  assert.equal(report.reportButton("private", "proposal-1", "1:1"), "");
  assert.equal(report.reportButton("verse", "", "1:1"), "");

  const button = report.reportButton("topic", 'id" onclick="alert(1)', "عنوان <نامطمئن>");
  assert.match(button, /data-report-type="topic"/);
  assert.match(button, /data-report-target-id="id&quot; onclick=&quot;alert\(1\)"/);
  assert.match(button, /data-report-reference="عنوان &lt;نامطمئن&gt;"/);
  assert.doesNotMatch(button, /<نامطمئن>|onclick="alert/);
});

test("mailto handoff contains bounded report details and a fixed publisher address", () => {
  const uri = report.mailto({
    type: "verse",
    targetId: "community-42",
    reference: "2:255",
    reason: "محتوای نامناسب & گمراه‌کننده",
    note: "نکتهٔ اول\nنکتهٔ دوم",
  });
  assert.match(uri, /^mailto:ssadra635@gmail\.com\?/);
  const query = new URLSearchParams(uri.slice(uri.indexOf("?") + 1));
  assert.equal(query.get("subject"), "گزارش محتوای عمومی قرآن پژوهه · پیشنهاد آیه‌ای");
  const body = query.get("body");
  assert.match(body, /شناسهٔ محتوا: community-42/);
  assert.match(body, /ارجاع: 2:255/);
  assert.match(body, /دلیل گزارش: محتوای نامناسب & گمراه‌کننده/);
  assert.match(body, /توضیح: نکتهٔ اول\nنکتهٔ دوم/);
  assert.match(body, /این گزارش خودکار ارسال نمی‌شود/);
  assert.doesNotMatch(body, /\r/);
});

test("report fields are bounded and single-line metadata cannot forge extra headers", () => {
  const uri = report.mailto({
    type: "topic",
    targetId: `id\nشناسهٔ جعلی: injected${"x".repeat(500)}`,
    reference: `موضوع\nدستکاری${"r".repeat(500)}`,
    reason: `دلیل\nدیگر${"z".repeat(300)}`,
    note: "م".repeat(600),
  });
  const query = new URLSearchParams(uri.slice(uri.indexOf("?") + 1));
  const body = query.get("body");
  assert.doesNotMatch(body, /\nشناسهٔ جعلی/);
  assert.doesNotMatch(body, /\nدستکاری/);
  assert.doesNotMatch(body, /\nدیگر/);
  assert.equal(body.split("توضیح: ")[1].split("\n")[0].length, 500);
});
