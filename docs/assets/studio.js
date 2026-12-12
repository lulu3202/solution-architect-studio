/*
 * Solution Architect Studio: saving in the browser.
 * - Template forms (<form class="sa-form" data-step="...">) save as you type.
 * - The Saved work and progress page (<div id="sa-my-work">) lists every step,
 *   marks steps reviewed, loads files, and downloads progress.md or the whole client folder.
 * Nothing leaves the browser. Work is kept in localStorage under one key.
 */
(function () {
  "use strict";

  const core = window.SAStudioCore;
  const KEY = "sa-studio:v1";

  // ---------- storage ----------

  function emptyStore() {
    return { version: 1, current: null, clients: {} };
  }

  function load() {
    try {
      const parsed = JSON.parse(localStorage.getItem(KEY));
      if (parsed && parsed.version === 1 && parsed.clients) return parsed;
    } catch (_) {
      /* fall through to an empty store */
    }
    return emptyStore();
  }

  function save(store) {
    localStorage.setItem(KEY, JSON.stringify(store));
  }

  function addClient(store, name) {
    const clean = String(name || "").trim() || "My first client";
    let id = core.slugify(clean) || "client";
    let n = 2;
    while (store.clients[id]) id = `${core.slugify(clean) || "client"}-${n++}`;
    store.clients[id] = { name: clean, records: {} };
    store.current = id;
    return id;
  }

  function currentClient(store) {
    if (!store.current || !store.clients[store.current]) {
      const ids = Object.keys(store.clients);
      if (ids.length) store.current = ids[0];
      else addClient(store, "My first client");
    }
    return store.clients[store.current];
  }

  function record(client, stepId) {
    if (!client.records[stepId]) client.records[stepId] = { sections: [], raw: null, reviewed: false };
    return client.records[stepId];
  }

  // ---------- small helpers ----------

  function el(tag, attrs, children) {
    const node = document.createElement(tag);
    for (const [key, value] of Object.entries(attrs || {})) {
      if (key === "class") node.className = value;
      else if (key === "text") node.textContent = value;
      else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
      else node.setAttribute(key, value);
    }
    for (const child of [].concat(children || [])) {
      if (child) node.append(child);
    }
    return node;
  }

  function download(name, data, type) {
    const blob = data instanceof Blob ? data : new Blob([data], { type: type || "text/markdown" });
    const url = URL.createObjectURL(blob);
    const a = el("a", { href: url, download: name });
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function readFile(file) {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = () => resolve(String(reader.result));
      reader.onerror = () => reject(reader.error);
      reader.readAsText(file);
    });
  }

  function chip(status) {
    const kind = { [core.STATUS.NOT_STARTED]: "todo", [core.STATUS.DRAFT]: "draft", [core.STATUS.REVIEWED]: "done" }[status];
    return el("span", { class: `sa-chip sa-chip--${kind}`, text: status });
  }

  // ---------- template forms ----------

  function fieldsOf(form) {
    return Array.from(form.querySelectorAll("[data-heading]"));
  }

  function sectionsFrom(form) {
    return fieldsOf(form).map((field) => ({ heading: field.dataset.heading, text: field.value }));
  }

  function fillForm(form, sections) {
    const byHeading = new Map(sections.map((s) => [s.heading, s.text]));
    for (const field of fieldsOf(form)) field.value = byHeading.get(field.dataset.heading) || "";
  }

  function initForm(form) {
    const step = core.stepById(form.dataset.step);
    if (!step) return;
    const store = load();
    const client = currentClient(store);
    save(store);
    fillForm(form, record(client, step.id).sections);

    const status = el("span", { class: "sa-saved", text: `Saving to ${client.name} in this browser` });
    const fileInput = el("input", { type: "file", accept: ".md,text/markdown", hidden: "" });

    const persist = () => {
      const s = load();
      const c = currentClient(s);
      const r = record(c, step.id);
      r.sections = sectionsFrom(form);
      r.raw = null;
      r.reviewed = false; // an edit after review goes back to Draft
      r.updated = new Date().toISOString();
      save(s);
      status.textContent = `Saved to ${c.name} in this browser`;
    };

    let timer = null;
    form.addEventListener("input", () => {
      status.textContent = "Saving…";
      clearTimeout(timer);
      timer = setTimeout(persist, 300);
    });
    form.addEventListener("submit", (event) => event.preventDefault());

    fileInput.addEventListener("change", async () => {
      const file = fileInput.files && fileInput.files[0];
      if (!file) return;
      fillForm(form, core.parseMarkdown(await readFile(file)).sections);
      persist();
      fileInput.value = "";
    });

    // Three ways to look at the same step: write it, read it, or copy it for Claude.
    const writePanel = el("div", { class: "sa-panel" }, Array.from(form.childNodes));
    const readable = el("div", { class: "sa-readable sa-panel", hidden: "" });
    const mdCode = el("code");
    const copyStatus = el("span", { class: "sa-saved" });
    const mdPanel = el("div", { class: "sa-panel", hidden: "" }, [
      el("div", { class: "sa-toolbar" }, [
        el("button", {
          type: "button",
          class: "md-button",
          text: "Copy Markdown",
          onclick: async () => {
            try {
              await navigator.clipboard.writeText(mdCode.textContent);
              copyStatus.textContent = "Copied. Paste it into Claude.";
            } catch (_) {
              copyStatus.textContent = "Couldn't copy. Select the text and copy it.";
            }
          },
        }),
        copyStatus,
      ]),
      el("pre", { class: "sa-markdown" }, mdCode),
    ]);
    const markdownNow = () => core.toMarkdown(step, sectionsFrom(form));
    const tabs = [
      { label: "Write", panel: writePanel },
      { label: "Readable view", panel: readable },
      { label: "Markdown for Claude", panel: mdPanel },
    ];
    const tabButtons = tabs.map((tab) =>
      el("button", {
        type: "button",
        role: "tab",
        class: "sa-tab",
        text: tab.label,
        onclick: () => show(tab),
      })
    );
    function show(tab) {
      if (tab.panel === readable) readable.innerHTML = core.renderMarkdown(markdownNow());
      if (tab.panel === mdPanel) mdCode.textContent = markdownNow();
      tabs.forEach((t, i) => {
        t.panel.hidden = t !== tab;
        tabButtons[i].setAttribute("aria-selected", String(t === tab));
      });
    }
    show(tabs[0]);

    const printPdf = () => {
      const sheet = el("div", { class: "sa-print sa-readable" });
      sheet.innerHTML = core.renderMarkdown(markdownNow());
      document.body.append(sheet);
      document.documentElement.classList.add("sa-printing");
      const done = () => {
        document.documentElement.classList.remove("sa-printing");
        sheet.remove();
        window.removeEventListener("afterprint", done);
      };
      window.addEventListener("afterprint", done);
      window.print();
      setTimeout(done, 1000); // some browsers never send afterprint
    };

    const bar = el("div", { class: "sa-toolbar" }, [
      status,
      el("button", {
        type: "button",
        class: "md-button",
        text: "Download Markdown",
        onclick: () => download(step.file, core.toMarkdown(step, sectionsFrom(form))),
      }),
      el("button", { type: "button", class: "md-button", text: "Load Markdown", onclick: () => fileInput.click() }),
      el("button", { type: "button", class: "md-button", text: "Download PDF", onclick: printPdf }),
      fileInput,
    ]);
    form.append(bar, el("div", { class: "sa-tabs", role: "tablist" }, tabButtons), writePanel, readable, mdPanel);
  }

  // ---------- saved work and progress ----------

  function renderMyWork(root) {
    const store = load();
    const client = currentClient(store);
    save(store);
    root.replaceChildren();

    // Which client
    const picker = el(
      "select",
      {
        "aria-label": "Client",
        onchange: (event) => {
          const s = load();
          s.current = event.target.value;
          save(s);
          renderMyWork(root);
        },
      },
      Object.entries(store.clients).map(([id, c]) => {
        const option = el("option", { value: id, text: c.name });
        if (id === store.current) option.selected = true;
        return option;
      })
    );
    const nameInput = el("input", { type: "text", value: client.name, "aria-label": "Client name" });
    nameInput.addEventListener("change", () => {
      const s = load();
      s.clients[s.current].name = nameInput.value.trim() || "Unnamed client";
      save(s);
      renderMyWork(root);
    });

    root.append(
      el("div", { class: "sa-client" }, [
        el("label", {}, [el("strong", { text: "Client " }), picker]),
        el("label", {}, [el("strong", { text: "Name " }), nameInput]),
        el("button", {
          type: "button",
          class: "md-button",
          text: "New client",
          onclick: () => {
            const name = window.prompt("Client name");
            if (!name) return;
            const s = load();
            addClient(s, name);
            save(s);
            renderMyWork(root);
          },
        }),
      ])
    );

    // The steps
    const rows = core.STEPS.map((step) => {
      const r = client.records[step.id];
      const status = core.stepStatus(r);
      const actions = [];
      if (status === core.STATUS.DRAFT) {
        actions.push(
          el("button", {
            type: "button",
            class: "md-button md-button--primary",
            text: "Mark reviewed",
            onclick: () => {
              const s = load();
              record(currentClient(s), step.id).reviewed = true;
              save(s);
              renderMyWork(root);
            },
          })
        );
      }
      if (core.hasContent(r)) {
        actions.push(
          el("button", {
            type: "button",
            class: "md-button",
            text: "Download",
            onclick: () => download(step.file, core.fileText(step, r)),
          })
        );
      }
      return el("tr", {}, [
        el("td", { text: `${step.n} ${step.stage}` }),
        el("td", { text: step.name }),
        el("td", {}, el("code", { text: step.file })),
        el("td", {}, chip(status)),
        el("td", { class: "sa-actions" }, actions),
      ]);
    });
    root.append(
      el("table", { class: "sa-steps" }, [
        el(
          "thead",
          {},
          el("tr", {}, ["Step", "Tool", "File", "Status", ""].map((h) => el("th", { text: h })))
        ),
        el("tbody", {}, rows),
      ])
    );

    // Load files made by skills or the Cost Advisor
    const filesInput = el("input", { type: "file", accept: ".md,text/markdown", multiple: "", hidden: "" });
    const note = el("p", { class: "sa-note" });
    filesInput.addEventListener("change", async () => {
      const s = load();
      const c = currentClient(s);
      const loaded = [];
      const skipped = [];
      for (const file of Array.from(filesInput.files || [])) {
        const step = core.stepByFileName(file.name);
        if (!step) {
          skipped.push(file.name);
          continue;
        }
        const text = await readFile(file);
        const r = record(c, step.id);
        r.raw = text;
        r.sections = core.parseMarkdown(text).sections;
        r.reviewed = false;
        r.updated = new Date().toISOString();
        loaded.push(step.file);
      }
      save(s);
      renderMyWork(root);
      const message = [];
      if (loaded.length) message.push(`Loaded ${loaded.join(", ")}.`);
      if (skipped.length) message.push(`Skipped ${skipped.join(", ")}: the name doesn't match a step file.`);
      root.querySelector(".sa-note").textContent = message.join(" ");
    });

    const progress = core.progressMarkdown(client.name, client.records);
    root.append(
      el("div", { class: "sa-toolbar" }, [
        el("button", {
          type: "button",
          class: "md-button md-button--primary",
          text: "Download client folder",
          onclick: () => {
            const files = core.clientFolderFiles(client.name, client.records);
            const folder = core.slugify(client.name) || "client";
            download(`${folder}.zip`, new Blob([core.zip(files, new Date())], { type: "application/zip" }));
          },
        }),
        el("button", {
          type: "button",
          class: "md-button",
          text: "Download progress.md",
          onclick: () => download("progress.md", progress),
        }),
        el("button", { type: "button", class: "md-button", text: "Load step files", onclick: () => filesInput.click() }),
        filesInput,
      ]),
      note,
      el("details", { class: "sa-preview" }, [
        el("summary", { text: "See progress.md" }),
        el("pre", {}, el("code", { text: progress })),
      ])
    );
  }

  // ---------- start ----------

  function start() {
    if (!core) return;
    document.querySelectorAll("form.sa-form[data-step]").forEach((form) => {
      if (!form.dataset.saReady) {
        form.dataset.saReady = "1";
        initForm(form);
      }
    });
    const myWork = document.getElementById("sa-my-work");
    if (myWork) renderMyWork(myWork);
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(start); // instant navigation, if turned on
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
