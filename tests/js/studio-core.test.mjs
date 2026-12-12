import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..", "..");
const require = createRequire(import.meta.url);
const core = require(join(root, "docs", "assets", "studio-core.js"));

test("steps match the table in CLAUDE.md, in order", () => {
  const claude = readFileSync(join(root, "CLAUDE.md"), "utf8");
  const section = claude.split("## The six steps and their files")[1].split("\n## ")[0];
  const files = section
    .split("\n")
    .filter((line) => line.startsWith("| ") && line.includes("`"))
    .map((line) => line.split("|")[3].trim().replace(/`/g, ""));
  assert.deepEqual(
    files,
    core.STEPS.map((s) => s.file)
  );
});

test("toMarkdown and parseMarkdown round-trip", () => {
  const step = core.stepById("discovery");
  const sections = [
    { heading: "Who is the client?", text: "Monsoon Air, a made-up airline." },
    { heading: "What do they want?", text: "Rebook passengers on a cancelled flight.\n\nWithin 15 minutes." },
    { heading: "Open questions", text: "" },
  ];
  const md = core.toMarkdown(step, sections);
  assert.ok(md.startsWith("# 1 · Discovery checklist\n\n## Who is the client?"));
  const parsed = core.parseMarkdown(md);
  assert.equal(parsed.title, "1 · Discovery checklist");
  assert.deepEqual(parsed.sections, sections);
});

test("stepByFileName finds steps and ignores other files", () => {
  assert.equal(core.stepByFileName("4-cost.md").id, "cost");
  assert.equal(core.stepByFileName("monsoon-air/2-papers.md").id, "papers");
  assert.equal(core.stepByFileName("notes.md"), null);
  assert.equal(core.stepByFileName("3-diagrams/"), null);
});

test("status follows content and review", () => {
  assert.equal(core.stepStatus(undefined), core.STATUS.NOT_STARTED);
  assert.equal(core.stepStatus({ sections: [{ heading: "A", text: "  " }] }), core.STATUS.NOT_STARTED);
  assert.equal(core.stepStatus({ sections: [{ heading: "A", text: "x" }] }), core.STATUS.DRAFT);
  assert.equal(core.stepStatus({ sections: [{ heading: "A", text: "x" }], reviewed: true }), core.STATUS.REVIEWED);
  assert.equal(core.stepStatus({ raw: "# 4 · AI Cost Advisor\n" }), core.STATUS.DRAFT);
});

test("progress.md lists every step with its status", () => {
  const md = core.progressMarkdown("Monsoon Air", {
    discovery: { sections: [{ heading: "A", text: "x" }], reviewed: true },
    papers: { sections: [{ heading: "A", text: "x" }] },
  });
  assert.ok(md.startsWith("# Progress · Monsoon Air"));
  assert.match(md, /\| 1 Discover · Discovery checklist \| `1-discovery.md` \| Reviewed by you \|/);
  assert.match(md, /\| 2 Research · Paper finder \| `2-papers.md` \| Draft \|/);
  assert.match(md, /\| 6 Write up · Proposal and SOW \| `6-proposal.md` \| Not started \|/);
  assert.equal(md.split("\n").filter((l) => l.startsWith("| ") && l.includes("`")).length, core.STEPS.length);
});

test("client folder holds progress.md and only started files, loaded files kept as is", () => {
  const raw = "# 4 · AI Cost Advisor\n\nCustom output\n";
  const files = core.clientFolderFiles("Monsoon Air", {
    discovery: { sections: [{ heading: "A", text: "x" }] },
    cost: { raw, sections: [] },
    proposal: { sections: [{ heading: "A", text: "" }] },
  });
  assert.deepEqual(
    files.map((f) => f.name),
    ["monsoon-air/progress.md", "monsoon-air/1-discovery.md", "monsoon-air/4-cost.md"]
  );
  assert.equal(files[2].text, raw);
});

test("crc32 matches the standard check value", () => {
  assert.equal(core.crc32(new TextEncoder().encode("123456789")), 0xcbf43926);
});

test("zip has a header per file and a valid end record", () => {
  const files = [
    { name: "a/progress.md", text: "# Progress\n" },
    { name: "a/1-discovery.md", text: "# 1 · Discovery checklist\n" },
  ];
  const bytes = core.zip(files, new Date(2026, 11, 12, 10, 30, 0));
  const view = new DataView(bytes.buffer);
  assert.equal(view.getUint32(0, true), 0x04034b50);
  const end = bytes.length - 22;
  assert.equal(view.getUint32(end, true), 0x06054b50);
  assert.equal(view.getUint16(end + 10, true), 2);
  const text = new TextDecoder().decode(bytes);
  assert.ok(text.includes("a/1-discovery.md"));
  assert.ok(text.includes("# 1 · Discovery checklist"));
});

test("parseMarkdown drops template hints", () => {
  const md = "# 1 · Discovery checklist\n\n## Business problem\n\n<!-- The problem in their words. -->\n\nQueues at the desk.\n";
  assert.deepEqual(core.parseMarkdown(md).sections, [{ heading: "Business problem", text: "Queues at the desk." }]);
});

test("renderMarkdown draws headings, lists, tables and inline marks", () => {
  const html = core.renderMarkdown(
    "# Title\n\n## Part\n\nA **bold** and *soft* line with `code`.\n\n- one\n- two\n\n1. first\n2. second\n\n| A | B |\n|---|---|\n| 1 | 2 |\n"
  );
  assert.match(html, /<h1>Title<\/h1>/);
  assert.match(html, /<h2>Part<\/h2>/);
  assert.match(html, /<strong>bold<\/strong>/);
  assert.match(html, /<em>soft<\/em>/);
  assert.match(html, /<code>code<\/code>/);
  assert.match(html, /<ul><li>one<\/li><li>two<\/li><\/ul>/);
  assert.match(html, /<ol><li>first<\/li><li>second<\/li><\/ol>/);
  assert.match(html, /<table><thead><tr><th>A<\/th><th>B<\/th><\/tr><\/thead><tbody><tr><td>1<\/td><td>2<\/td><\/tr><\/tbody><\/table>/);
});

test("renderMarkdown never lets typed HTML run", () => {
  const html = core.renderMarkdown('<script>alert(1)</script>\n\n[bad](javascript:alert(1)) <img src=x onerror="y">');
  assert.ok(!html.includes("<script"));
  assert.ok(!html.includes("<img"));
  assert.ok(!html.includes('href="javascript'));
  assert.match(html, /&lt;script&gt;/);
});

test("renderMarkdown links only https and http addresses", () => {
  assert.match(core.renderMarkdown("[Docs](https://example.com/a)"), /<a href="https:\/\/example.com\/a">Docs<\/a>/);
});

test("renderMarkdown hides template hints", () => {
  assert.equal(core.renderMarkdown("## Part\n\n<!-- hint -->\n\nText"), "<h2>Part</h2>\n<p>Text</p>");
});

test("every Monsoon Air step file survives loading and saving again", () => {
  const folder = join(root, "examples", "monsoon-air");
  const plain = (text) => text.replace(/<!--[\s\S]*?-->\n*/g, "").replace(/\s+/g, " ").trim();
  for (const step of core.STEPS) {
    if (step.file.endsWith("/")) continue;
    const text = readFileSync(join(folder, step.file), "utf8");
    const again = core.toMarkdown(step, core.parseMarkdown(text).sections);
    assert.equal(plain(again), plain(text), step.file);
  }
});
