/*
 * Solution Architect Studio: a small badge beside each tool in the left
 * navigation, saying where it runs, as in the prototype.
 */
(function () {
  "use strict";

  const WHERE = {
    "Discovery checklist": "Browser",
    "Paper finder": "Claude Code",
    "Framework picks": "Claude Code",
    "Architecture choice": "Browser",
    "Diagrams and pictures": "C4 Lens",
    "Decision records": "Browser",
    "AI Cost Advisor": "Laptop",
    "5-pillar trustworthy agent scorecard": "Claude Code",
    "Solution write-up": "Claude Code",
    "Proposal and SOW": "Browser",
  };

  function addBadges() {
    document.querySelectorAll(".md-nav--primary a.md-nav__link").forEach((link) => {
      if (link.querySelector(".sa-where")) return;
      const label = link.textContent.trim();
      const where = WHERE[label];
      if (!where) return;
      const badge = document.createElement("span");
      badge.className = "sa-where sa-where--" + where.toLowerCase().replace(/\s+/g, "-");
      badge.textContent = where;
      link.appendChild(badge);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", addBadges);
  } else {
    addBadges();
  }
})();
