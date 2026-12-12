/*
 * Solution Architect Studio: the parts with no browser in them.
 * The six steps, the Markdown file shape, progress.md and the client-folder zip.
 * Works in the browser (as window.SAStudioCore) and in Node (for the tests).
 */
(function (root, factory) {
  const core = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = core;
  } else {
    root.SAStudioCore = core;
  }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  // One entry per output file, in workflow order. CLAUDE.md has the same table.
  const STEPS = [
    { id: "discovery", n: 1, stage: "Discover", name: "Discovery checklist", file: "1-discovery.md", where: "Browser" },
    { id: "papers", n: 2, stage: "Research", name: "Paper finder", file: "2-papers.md", where: "Claude Code" },
    { id: "frameworks", n: 2, stage: "Research", name: "Framework picks", file: "2-frameworks.md", where: "Claude Code" },
    { id: "architecture", n: 3, stage: "Design", name: "Architecture choice", file: "3-architecture.md", where: "Browser" },
    { id: "diagrams", n: 3, stage: "Design", name: "Diagrams and pictures", file: "3-diagrams/", where: "Claude Code or C4 Lens" },
    { id: "decisions", n: 3, stage: "Design", name: "Decision records", file: "3-decisions.md", where: "Browser" },
    { id: "cost", n: 4, stage: "Cost", name: "AI Cost Advisor", file: "4-cost.md", where: "Claude Code or your laptop" },
    { id: "scorecard", n: 5, stage: "Review", name: "5-pillar trustworthy agent scorecard", file: "5-scorecard.md", where: "Claude Code" },
    { id: "writeup", n: 6, stage: "Write up", name: "Solution write-up", file: "6-writeup.md", where: "Claude Code" },
    { id: "proposal", n: 6, stage: "Write up", name: "Proposal and SOW", file: "6-proposal.md", where: "Browser" },
  ];

  const STATUS = Object.freeze({
    NOT_STARTED: "Not started",
    DRAFT: "Draft",
    REVIEWED: "Reviewed by you",
  });

  function slugify(text) {
    return String(text)
      .toLowerCase()
      .normalize("NFKD")
      .replace(/[̀-ͯ]/g, "")
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-+|-+$/g, "");
  }

  function stepById(id) {
    return STEPS.find((s) => s.id === id) || null;
  }

  // Match a file name such as "1-discovery.md" or "monsoon-air/4-cost.md" to its step.
  function stepByFileName(name) {
    const base = String(name).split(/[\\/]/).pop();
    return STEPS.find((s) => !s.file.endsWith("/") && s.file === base) || null;
  }

  function stepTitle(step) {
    return `${step.n} · ${step.name}`;
  }

  // The one file shape: a title, then one "## Heading" section per field.
  function toMarkdown(step, sections) {
    const parts = [`# ${stepTitle(step)}`];
    for (const { heading, text } of sections) {
      const body = String(text || "").trim();
      parts.push(body ? `## ${heading}\n\n${body}` : `## ${heading}`);
    }
    return parts.join("\n\n") + "\n";
  }

  function parseMarkdown(markdown) {
    const lines = String(markdown).replace(/\r\n?/g, "\n").split("\n");
    let title = "";
    const sections = [];
    let current = null;
    for (const line of lines) {
      const h1 = /^#\s+(.*)$/.exec(line);
      const h2 = /^##\s+(.*)$/.exec(line);
      if (h2) {
        current = { heading: h2[1].trim(), lines: [] };
        sections.push(current);
      } else if (h1 && !title && !current) {
        title = h1[1].trim();
      } else if (current) {
        current.lines.push(line);
      }
    }
    return {
      title,
      sections: sections.map((s) => ({ heading: s.heading, text: stripHints(s.lines.join("\n")).trim() })),
    };
  }

  // Template files carry hints as HTML comments. They are notes for people, not content.
  function stripHints(text) {
    return String(text).replace(/<!--[\s\S]*?-->/g, "");
  }

  // ---------- readable view ----------
  // A small Markdown-to-HTML renderer for the readable view and the PDF.
  // It covers what the templates use: headings, paragraphs, lists, tables, bold, italics,
  // inline code and links. Everything is escaped first, so typed HTML never runs.

  function escapeHtml(text) {
    return String(text)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function inline(text) {
    let out = escapeHtml(text);
    out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
    out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    out = out.replace(/(^|[^*])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
    out = out.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2">$1</a>');
    return out;
  }

  function tableRow(line) {
    return line
      .trim()
      .replace(/^\|/, "")
      .replace(/\|$/, "")
      .split("|")
      .map((cell) => cell.trim());
  }

  function renderMarkdown(markdown) {
    const lines = stripHints(markdown).replace(/\r\n?/g, "\n").split("\n");
    const html = [];
    let i = 0;
    const isBlank = (line) => !line.trim();
    const isBullet = (line) => /^\s*[-*]\s+/.test(line);
    const isNumbered = (line) => /^\s*\d+[.)]\s+/.test(line);
    const isTable = (line) => /^\s*\|.*\|\s*$/.test(line);
    const isHeading = (line) => /^#{1,6}\s+/.test(line);

    while (i < lines.length) {
      const line = lines[i];
      if (isBlank(line)) {
        i++;
      } else if (isHeading(line)) {
        const [, hashes, text] = /^(#{1,6})\s+(.*)$/.exec(line);
        html.push(`<h${hashes.length}>${inline(text.trim())}</h${hashes.length}>`);
        i++;
      } else if (isBullet(line) || isNumbered(line)) {
        const numbered = isNumbered(line);
        const tag = numbered ? "ol" : "ul";
        const items = [];
        while (i < lines.length && (numbered ? isNumbered(lines[i]) : isBullet(lines[i]))) {
          items.push(`<li>${inline(lines[i].replace(numbered ? /^\s*\d+[.)]\s+/ : /^\s*[-*]\s+/, ""))}</li>`);
          i++;
        }
        html.push(`<${tag}>${items.join("")}</${tag}>`);
      } else if (isTable(line) && i + 1 < lines.length && /^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) {
        const head = tableRow(line);
        i += 2;
        const body = [];
        while (i < lines.length && isTable(lines[i])) {
          body.push(tableRow(lines[i]));
          i++;
        }
        const th = head.map((c) => `<th>${inline(c)}</th>`).join("");
        const trs = body.map((r) => `<tr>${r.map((c) => `<td>${inline(c)}</td>`).join("")}</tr>`).join("");
        html.push(`<table><thead><tr>${th}</tr></thead><tbody>${trs}</tbody></table>`);
      } else {
        const para = [];
        while (
          i < lines.length &&
          !isBlank(lines[i]) &&
          !isHeading(lines[i]) &&
          !isBullet(lines[i]) &&
          !isNumbered(lines[i]) &&
          !isTable(lines[i])
        ) {
          para.push(lines[i].trim());
          i++;
        }
        html.push(`<p>${para.map(inline).join("<br>")}</p>`);
      }
    }
    return html.join("\n");
  }

  function hasContent(record) {
    if (!record) return false;
    if (record.raw && record.raw.trim()) return true;
    return (record.sections || []).some((s) => String(s.text || "").trim());
  }

  function stepStatus(record) {
    if (!hasContent(record)) return STATUS.NOT_STARTED;
    return record.reviewed ? STATUS.REVIEWED : STATUS.DRAFT;
  }

  // The file a step saves: a loaded file is kept exactly as it was, a form is rebuilt.
  function fileText(step, record) {
    if (record && record.raw) return record.raw;
    return toMarkdown(step, (record && record.sections) || []);
  }

  // progress.md: what the Solution architect agent reads to know where to stop.
  function progressMarkdown(clientName, records) {
    const rows = STEPS.map((step) => {
      const status = stepStatus(records[step.id]);
      return `| ${step.n} ${step.stage} · ${step.name} | \`${step.file}\` | ${status} |`;
    });
    return [
      `# Progress · ${clientName || "Unnamed client"}`,
      "",
      "Each step is Not started, Draft or Reviewed by you. The agent stops at every Draft.",
      "",
      "| Step | File | Status |",
      "|---|---|---|",
      ...rows,
      "",
    ].join("\n");
  }

  // The files that go in the client folder download.
  function clientFolderFiles(clientName, records) {
    const folder = slugify(clientName) || "client";
    const files = [{ name: `${folder}/progress.md`, text: progressMarkdown(clientName, records) }];
    for (const step of STEPS) {
      if (step.file.endsWith("/")) continue;
      const record = records[step.id];
      if (hasContent(record)) files.push({ name: `${folder}/${step.file}`, text: fileText(step, record) });
    }
    return files;
  }

  // A small zip writer (stored, no compression), so the download needs no library.
  const CRC_TABLE = (() => {
    const table = new Uint32Array(256);
    for (let n = 0; n < 256; n++) {
      let c = n;
      for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c >>> 0;
    }
    return table;
  })();

  function crc32(bytes) {
    let crc = 0xffffffff;
    for (let i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
    return (crc ^ 0xffffffff) >>> 0;
  }

  function dosDateTime(date) {
    const d = date || new Date(1980, 0, 1);
    const time = (d.getHours() << 11) | (d.getMinutes() << 5) | Math.floor(d.getSeconds() / 2);
    const day = ((d.getFullYear() - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate();
    return { time, day };
  }

  function zip(files, date) {
    const encoder = new TextEncoder();
    const { time, day } = dosDateTime(date);
    const local = [];
    const central = [];
    let offset = 0;
    for (const file of files) {
      const name = encoder.encode(file.name);
      const data = encoder.encode(file.text);
      const crc = crc32(data);
      const header = new DataView(new ArrayBuffer(30));
      header.setUint32(0, 0x04034b50, true);
      header.setUint16(4, 20, true);
      header.setUint16(6, 0x0800, true); // names are UTF-8
      header.setUint16(8, 0, true); // stored
      header.setUint16(10, time, true);
      header.setUint16(12, day, true);
      header.setUint32(14, crc, true);
      header.setUint32(18, data.length, true);
      header.setUint32(22, data.length, true);
      header.setUint16(26, name.length, true);
      header.setUint16(28, 0, true);
      local.push(new Uint8Array(header.buffer), name, data);

      const entry = new DataView(new ArrayBuffer(46));
      entry.setUint32(0, 0x02014b50, true);
      entry.setUint16(4, 20, true);
      entry.setUint16(6, 20, true);
      entry.setUint16(8, 0x0800, true);
      entry.setUint16(10, 0, true);
      entry.setUint16(12, time, true);
      entry.setUint16(14, day, true);
      entry.setUint32(16, crc, true);
      entry.setUint32(20, data.length, true);
      entry.setUint32(24, data.length, true);
      entry.setUint16(28, name.length, true);
      entry.setUint32(42, offset, true);
      central.push(new Uint8Array(entry.buffer), name);
      offset += 30 + name.length + data.length;
    }
    const centralSize = central.reduce((n, part) => n + part.length, 0);
    const end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true);
    end.setUint16(8, files.length, true);
    end.setUint16(10, files.length, true);
    end.setUint32(12, centralSize, true);
    end.setUint32(16, offset, true);
    const parts = [...local, ...central, new Uint8Array(end.buffer)];
    const out = new Uint8Array(parts.reduce((n, part) => n + part.length, 0));
    let at = 0;
    for (const part of parts) {
      out.set(part, at);
      at += part.length;
    }
    return out;
  }

  return {
    STEPS,
    STATUS,
    slugify,
    stepById,
    stepByFileName,
    stepTitle,
    toMarkdown,
    parseMarkdown,
    stripHints,
    escapeHtml,
    renderMarkdown,
    hasContent,
    stepStatus,
    fileText,
    progressMarkdown,
    clientFolderFiles,
    crc32,
    zip,
  };
});
