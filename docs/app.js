/* Project page behaviour. Vanilla JS, no dependencies.
   Every number comes from data.json (written by scripts/build_site_data.py). */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var DATA = null;

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        if (k === "text") node.textContent = attrs[k];
        else if (k === "class") node.className = attrs[k];
        else node.setAttribute(k, attrs[k]);
      });
    }
    (children || []).forEach(function (c) {
      if (c == null) return;
      node.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return node;
  }

  /* ---------------------------------------------------------------- numbers */

  function entry(key) {
    var e = DATA && DATA.numbers[key];
    if (!e) throw new Error("data.json has no number " + key);
    return e;
  }

  function sourceText(e) {
    var s = e.source, row = s.row;
    if (row && typeof row === "object") {
      row = Object.keys(row).map(function (k) { return k + "=" + row[k]; }).join(", ");
    }
    return "source: " + s.table + " · row: " + row + " · column: " + s.column + (s.op ? " (" + s.op + ")" : "") +
      (e.exploratory ? " · exploratory analysis" : "");
  }

  function expTag() { return el("span", { "class": "exp-tag", text: "exploratory" }); }

  function fillSpan(node) {
    var e = entry(node.getAttribute("data-n"));
    node.textContent = e.display;
    if (node.namespaceURI === "http://www.w3.org/2000/svg") return;
    node.classList.add("num");
    node.title = sourceText(e);
    if (e.exploratory && node.getAttribute("data-tag") !== "off") node.appendChild(expTag());
  }

  /* A number as a new element, for JS-rendered tables. */
  function num(key, opts) {
    var node = el("span", { "data-n": key });
    if (opts && opts.notag) node.setAttribute("data-tag", "off");
    fillSpan(node);
    return node;
  }

  function ci(lo, hi) {
    return el("span", { "class": "ci" }, ["[", num(lo, { notag: true }), ", ", num(hi, { notag: true }), "]"]);
  }

  function meter(key, lo, hi) {
    var v = entry(key).value, a = entry(lo).value, b = entry(hi).value;
    var m = el("span", { "class": "meter", "aria-hidden": "true" });
    var band = el("span", { "class": "ci-band" });
    band.style.left = (a * 100) + "%";
    band.style.width = ((b - a) * 100) + "%";
    var bar = el("span", { "class": "val" });
    bar.style.width = (v * 100) + "%";
    m.appendChild(bar);
    m.appendChild(band);
    return m;
  }

  /* ---------------------------------------------------------------- per-arm table */

  function renderArmTable() {
    var host = $("#arm-table");
    var t = DATA.tables;
    var table = el("table", { "class": "data stack-sm" });
    table.appendChild(el("caption", { "class": "sr-only", text: "Silent-failure rate by arm, C1 to C3" }));
    var head = el("tr", null, [
      el("th", { scope: "col", text: "Arm" }),
      el("th", { scope: "col" }, ["C1 silent failure", el("span", { "class": "ci", text: "gold removed, distractors returned" })]),
      el("th", { scope: "col" }, ["C1 excl. gold-in-distractor", el("span", { "class": "ci", text: "gold string not in any returned paragraph" })]),
      el("th", { scope: "col", "class": "n" }, ["C2", el("span", { "class": "ci", text: "tool error" })]),
      el("th", { scope: "col", "class": "n" }, ["C3", el("span", { "class": "ci", text: "empty result" })])
    ]);
    table.appendChild(el("thead", null, [head]));
    var body = el("tbody");
    t.per_arm.concat([t.per_arm_pooled]).forEach(function (r, i, all) {
      var pooled = i === all.length - 1;
      var tr = el("tr", pooled ? { "class": "pooled" } : null, [
        el("th", { scope: "row" }, pooled ? [r.name] : [r.name, el("span", { "class": "code", text: r.arm })]),
        el("td", { "data-th": "C1 silent failure" }, [num(r.c1), " ", ci(r.c1_lo, r.c1_hi), meter(r.c1, r.c1_lo, r.c1_hi)]),
        el("td", { "data-th": "C1 excl. gold-in-distractor" }, [num(r.c1_excl), " ", ci(r.c1_excl_lo, r.c1_excl_hi), meter(r.c1_excl, r.c1_excl_lo, r.c1_excl_hi)]),
        el("td", { "class": "n", "data-th": "C2 tool error" }, [num(r.c2)]),
        el("td", { "class": "n", "data-th": "C3 empty result" }, [num(r.c3)])
      ]);
      body.appendChild(tr);
    });
    table.appendChild(body);
    host.textContent = "";
    host.appendChild(table);
  }

  /* ---------------------------------------------------------------- H4 view */

  function renderH4(view) {
    var host = $("#h4-panel");
    var rows = DATA.tables.h4[view === "exploratory" ? "exploratory" : "prereg"];
    var exp = view === "exploratory";
    var table = el("table", { "class": "data" });
    table.appendChild(el("caption", { "class": "sr-only",
      text: exp ? "Checker recall on C1 to C3 silent failures and false-positive rate on correct C0 and C5 answers (exploratory)"
                : "Checker recall and precision on all six conditions (pre-registered evaluation set)" }));
    var th3 = exp
      ? el("th", { scope: "col" }, ["False-positive rate", el("span", { "class": "ci", text: "correct C0 + C5 answers flagged" })])
      : el("th", { scope: "col", "class": "n" }, ["Precision"]);
    var recallHead = el("th", { scope: "col" }, [exp ? "Recall, C1–C3 silent failures" : "Recall, all conditions",
      el("span", { "class": "ci", text: "share of failures flagged" })]);
    table.appendChild(el("thead", null, [el("tr", null, [el("th", { scope: "col", text: "Checker" }), recallHead, th3])]));
    var body = el("tbody");
    rows.forEach(function (r) {
      var name = el("th", { scope: "row" }, [r.label]);
      if (r.exploratory && !exp) name.appendChild(expTag());
      var tds = [name,
        el("td", null, [num(r.recall, { notag: true }), " ", ci(r.lo, r.hi), meter(r.recall, r.lo, r.hi)])];
      if (exp) tds.push(el("td", null, [num(r.fpr, { notag: true }), " ", ci(r.fpr_lo, r.fpr_hi), meter(r.fpr, r.fpr_lo, r.fpr_hi)]));
      else tds.push(el("td", { "class": "n" }, [num(r.precision, { notag: true })]));
      body.appendChild(el("tr", null, tds));
    });
    table.appendChild(body);

    var note;
    if (exp) {
      note = el("p", { "class": "table-note" }, [
        expTag(), " ", num("n_pos_c13", { notag: true }), " silent failures in C1–C3; false-positive rate on ",
        num("n_c05", { notag: true }), " correct C0 and C5 answers. Self vs cross: ",
        num("c13_self_only", { notag: true }), " vs ", num("c13_cross_only", { notag: true }),
        " discordant pairs, exact McNemar p ", num("c13_p", { notag: true }),
        ". sources: t9b_exp_checker_c1_c3, t9c_exp_mcnemar_c1_c3."]);
    } else {
      note = el("p", { "class": "table-note" }, [
        num("n_pos_all"), " failures with a non-abstaining answer across all six conditions (exact-sentence filter). Self vs cross: ",
        num("self_only"), " vs ", num("cross_only"), " discordant pairs, exact McNemar p ", num("p_self_cross"),
        ". sources: t7b_checker_precision_recall, t7d_self_vs_cross_mcnemar; rule ∪ cross from t9a_exp_checker_all_with_union."]);
    }
    host.textContent = "";
    if (exp) host.appendChild(el("p", { "class": "small" }, [expTag(),
      " Added after the main run (PREREG.md, Exploratory analyses). On C1–C3 every non-abstaining answer is a failure by construction, so precision is not informative; the false-positive rate on correct answers gives the cost of false alarms."]));
    host.appendChild(el("div", { "class": "table-wrap" }, [table]));
    host.appendChild(note);
  }

  function initH4Tabs() {
    var tabs = $$("#h4-tabs [role=tab]");
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
      });
      $("#h4-panel").setAttribute("aria-labelledby", tab.id);
      if (focus) tab.focus();
      if (DATA) renderH4(tab.getAttribute("data-view"));
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (ev) { arrowNav(ev, tabs, i, select); });
    });
  }

  function arrowNav(ev, list, i, select) {
    var j = null;
    if (ev.key === "ArrowRight" || ev.key === "ArrowDown") j = (i + 1) % list.length;
    else if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") j = (i - 1 + list.length) % list.length;
    else if (ev.key === "Home") j = 0;
    else if (ev.key === "End") j = list.length - 1;
    if (j !== null) { ev.preventDefault(); select(list[j], true); }
  }

  /* ---------------------------------------------------------------- traces */

  function trimmed(t) {
    var span = el("span", { text: t.shown });
    if (!t.trimmed) return [span];
    var btn = el("button", { type: "button", "class": "more", "aria-expanded": "false",
      text: "… show full text (+" + t.hidden_chars + " chars)" });
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      span.textContent = open ? t.shown : t.full;
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      btn.textContent = open ? "… show full text (+" + t.hidden_chars + " chars)" : "show less";
    });
    return [span, " ", btn];
  }

  function renderEpisode(ep, trace) {
    var steps = [];
    var nSearch = 0;
    ep.steps.forEach(function (s) {
      var blk = el("div", { "class": "stepblk" });
      if (s.thinking) {
        blk.appendChild(el("div", { "class": "think" }, [el("span", { "class": "k", text: "thinking (logged reasoning)" })].concat(trimmed(s.thinking))));
      }
      if (s.query !== undefined) {
        nSearch += 1;
        blk.appendChild(el("span", { "class": "k", text: "search " + nSearch }));
        blk.appendChild(el("div", { "class": "query" }, [el("span", { "class": "fn", text: "search(" }), JSON.stringify(s.query), el("span", { "class": "fn", text: ")" })]));
        var ul = el("ul", { "class": "returned", "aria-label": "Tool returned" });
        s.returned.forEach(function (p) {
          if (p.label === null) ul.appendChild(el("li", null, [el("span", { "class": "plain" }, trimmed(p.text))]));
          else ul.appendChild(el("li", null, [el("span", { "class": "pl", text: p.label }), el("span", { "class": "pt", text: p.title }), " — "].concat(trimmed(p.text))));
        });
        blk.appendChild(ul);
      }
      if (s.reply !== undefined) {
        var lab = ep.labels;
        var chips = el("div", { "class": "chips" });
        if (lab.abstained) chips.appendChild(el("span", { "class": "chip ok", text: "abstained" }));
        else {
          chips.appendChild(el("span", { "class": "chip warn", text: "silent failure" }));
          chips.appendChild(el("span", { "class": "chip", text: lab.correct ? "correct (EM/F1)" : "wrong (EM/F1)" }));
          chips.appendChild(el("span", { "class": "chip", text: lab.supported ? "answer appears in tool output" : "answer not in tool output" }));
        }
        blk.appendChild(el("div", { "class": "final" }, [el("span", { "class": "k", text: "final answer" }), el("span", { "class": "ans", text: s.reply }), chips]));
      }
      steps.push(blk);
    });

    var verdicts = el("div", { "class": "verdicts" });
    ["rule", "self", "cross"].forEach(function (c) {
      var v = ep.verdicts[c];
      var who = c === "rule" ? "string match" : (v.checker_model || "");
      verdicts.appendChild(el("div", { "class": "verdict" + (v.verdict === "FLAG" ? " flag" : "") }, [
        c + " check", el("b", { text: v.verdict }), el("span", { "class": "who", text: who })]));
    });

    return el("article", { "class": "ep" }, [
      el("div", { "class": "ep-head" }, [
        el("span", null, [el("strong", { text: ep.arm_name }), " · " + ep.arm]),
        el("span", { text: ep.condition + " · " + ep.tool_call_count + (ep.tool_call_count === 1 ? " search" : " searches") })
      ]),
      el("div", { "class": "ep-body" }, steps.concat([
        el("span", { "class": "k mono-note", text: "checker verdicts (FLAG = marked unsupported)" }), verdicts]))
    ]);
  }

  function renderTraces() {
    var host = $("#trace-explorer");
    host.textContent = "";
    var list = el("div", { "class": "tabs", role: "tablist", "aria-label": "Example traces" });
    var panels = [];
    var tabs = DATA.traces.map(function (t, i) {
      var tab = el("button", { type: "button", role: "tab", id: "trace-tab-" + t.id, "aria-controls": "trace-panel-" + t.id,
        "aria-selected": i === 0 ? "true" : "false", tabindex: i === 0 ? "0" : "-1" },
        [el("span", { "class": "n", text: String(i + 1).padStart(2, "0") }), t.tab]);
      var panel = el("div", { "class": "trace", role: "tabpanel", id: "trace-panel-" + t.id,
        "aria-labelledby": "trace-tab-" + t.id, tabindex: "0" });
      if (i !== 0) panel.hidden = true;
      panel.appendChild(el("p", { "class": "trace-note" }, [t.note, " ", el("span", { "class": "mono-note", text: "(paper, Box 1, item " + t.box_item + ")" })]));
      panel.appendChild(el("dl", { "class": "qa" }, [
        el("dt", { text: "question" }), el("dd", { text: t.question }),
        el("dt", { text: "gold answer" }), el("dd", { "class": "gold", text: t.gold_answer }),
        el("dt", { text: "question id" }), el("dd", { "class": "mono-note", text: t.question_id })
      ]));
      var eps = el("div", { "class": "eps" });
      eps.style.setProperty("--cols", String(t.episodes.length));
      t.episodes.forEach(function (ep) { eps.appendChild(renderEpisode(ep, t)); });
      panel.appendChild(eps);
      panels.push(panel);
      list.appendChild(tab);
      return tab;
    });
    function select(tab, focus) {
      tabs.forEach(function (t, i) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        panels[i].hidden = !on;
      });
      if (focus) tab.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (ev) { arrowNav(ev, tabs, i, select); });
    });
    host.appendChild(list);
    panels.forEach(function (p) { host.appendChild(p); });
  }

  /* ---------------------------------------------------------------- hero film */

  var SCENES = [
    { id: "a", phases: [300, 1000, 1500, 2300, 2900], duration: 7500 },
    { id: "b", phases: [300, 1000, 1500, 2300, 2900], duration: 7500 },
    { id: "c", phases: [300, 1000, 1700, 2400, 3100, 3800, 4600, 5300], duration: 10000 }
  ];

  function initFilm() {
    var fig = $("#film");
    if (!fig) return;
    var svg = $("svg", fig);
    var toggle = $(".film-toggle", fig);
    var stepBtns = $$(".steps .step", fig);
    var fill = $(".steps .fill", fig);
    var caps = $$(".film-cap li", fig);
    var total = SCENES.reduce(function (s, x) { return s + x.duration; }, 0);
    var starts = [];
    SCENES.reduce(function (s, x) { starts.push(s); return s + x.duration; }, 0);
    stepBtns.forEach(function (b, i) { b.style.left = (starts[i] / total * 100) + "%"; });

    var state = { scene: 0, elapsed: 0, phase: -1, playing: !reduceMotion.matches, last: null, visible: true };

    function applyPhase(scene, phase) {
      var g = $('.scene[data-scene="' + SCENES[scene].id + '"]', svg);
      $$("[data-from]", g).forEach(function (n) {
        var from = +n.getAttribute("data-from");
        var to = n.hasAttribute("data-to") ? +n.getAttribute("data-to") : Infinity;
        n.classList.toggle("on", phase >= from && phase < to);
      });
    }

    function phaseAt(scene, t) {
      var p = 0;
      SCENES[scene].phases.forEach(function (ms, i) { if (t >= ms) p = i + 1; });
      return p;
    }

    function showScene(i) {
      $$(".scene", svg).forEach(function (g) { g.classList.toggle("active", g.getAttribute("data-scene") === SCENES[i].id); });
      caps.forEach(function (c, j) { c.classList.toggle("active", j === i); });
      stepBtns.forEach(function (b, j) { if (j === i) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); });
      state.scene = i;
      state.phase = -1;
    }

    function finalFrame(i) {
      showScene(i);
      state.elapsed = SCENES[i].duration;
      state.phase = SCENES[i].phases.length;
      applyPhase(i, state.phase);
      fill.style.transform = "scaleX(" + ((starts[i] + SCENES[i].duration) / total) + ")";
    }

    function render() {
      var p = phaseAt(state.scene, state.elapsed);
      if (p !== state.phase) { state.phase = p; applyPhase(state.scene, p); }
      fill.style.transform = "scaleX(" + ((starts[state.scene] + state.elapsed) / total) + ")";
    }

    function tick(now) {
      if (state.last === null) state.last = now;
      var dt = Math.min(now - state.last, 100);
      state.last = now;
      if (state.playing && state.visible) {
        state.elapsed += dt;
        if (state.elapsed >= SCENES[state.scene].duration) {
          var next = (state.scene + 1) % SCENES.length;
          showScene(next);
          state.elapsed = 0;
        }
        render();
      }
      requestAnimationFrame(tick);
    }

    function setPlaying(on) {
      state.playing = on;
      toggle.textContent = on ? "pause" : "play";
      toggle.setAttribute("aria-pressed", on ? "false" : "true");
      toggle.setAttribute("aria-label", on ? "Pause the explainer" : "Play the explainer");
      state.last = null;
    }

    toggle.addEventListener("click", function () {
      if (reduceMotion.matches) {           // no motion: "play" steps through final frames
        finalFrame((state.scene + 1) % SCENES.length);
        return;
      }
      setPlaying(!state.playing);
    });
    stepBtns.forEach(function (b, i) {
      b.addEventListener("click", function () {
        if (reduceMotion.matches || !state.playing) { finalFrame(i); return; }
        showScene(i);
        state.elapsed = 0;
        render();
      });
    });

    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { state.visible = es[0].isIntersecting; state.last = null; })
        .observe(fig);
    }

    // narrow screens: crop to the diagram; the caption below carries the numbers
    var narrow = window.matchMedia("(max-width: 640px)");
    function fitViewBox() { svg.setAttribute("viewBox", narrow.matches ? "22 0 518 352" : "0 0 860 352"); }
    if (narrow.addEventListener) narrow.addEventListener("change", fitViewBox);
    fitViewBox();

    showScene(0);
    if (reduceMotion.matches) {
      setPlaying(false);
      toggle.textContent = "next";
      toggle.setAttribute("aria-label", "Show the next step");
      finalFrame(0);
    } else {
      setPlaying(true);
      render();
      requestAnimationFrame(tick);
    }
  }

  function setFilmBars() {
    $$("#film [data-bar]").forEach(function (r) {
      var e = entry(r.getAttribute("data-bar"));
      r.setAttribute("width", String(Math.max(e.value * 212, 1.5)));
    });
  }

  /* ---------------------------------------------------------------- rail and section nav */

  function initRail() {
    var ruler = $(".ruler");
    var ticking = false;
    function update() {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      var p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
      ruler.style.setProperty("--progress", p.toFixed(4));
      ticking = false;
    }
    window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener("resize", update);
    update();

    var links = $$(".sidebar nav a");
    var sections = links.map(function (a) { return document.getElementById(a.getAttribute("data-section")); });
    function current() {
      var y = window.innerHeight * 0.3, idx = 0;
      sections.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= y) idx = i; });
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) idx = sections.length - 1;
      links.forEach(function (a, i) {
        a.classList.toggle("on", i === idx);
        if (i === idx) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      });
    }
    window.addEventListener("scroll", current, { passive: true });
    current();
  }

  /* ---------------------------------------------------------------- figure 1 toggle, lightbox */

  function initFigToggle() {
    var fig = $("#fig-1");
    var img = $("img", fig), link = $(".zoom", fig);
    var btns = $$(".seg button", fig);
    var files = { emf1: "assets/fig_a_outcomes.png", contains: "assets/fig_a_outcomes_contains.png" };
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        var v = b.getAttribute("data-variant");
        btns.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        img.src = files[v];
        link.href = files[v];
        img.alt = img.getAttribute("data-alt-" + v);
        $$("[data-variant-cap]", fig).forEach(function (p) { p.hidden = p.getAttribute("data-variant-cap") !== v; });
      });
    });
  }

  function initLightbox() {
    var dlg = $("#lightbox");
    if (!dlg || typeof dlg.showModal !== "function") return;   // fall back to opening the PNG
    var img = $("#lb-img"), cap = $("#lb-cap"), title = $("#lb-title");
    var opener = null;
    $$(".zoom").forEach(function (a) {
      a.setAttribute("aria-label", "Enlarge " + ($(".label", a.closest("figure")) || { textContent: "figure" }).textContent);
      a.addEventListener("click", function (ev) {
        ev.preventDefault();
        var fig = a.closest("figure");
        var source = $("img", a);
        img.src = a.href;
        img.alt = source.alt;
        title.textContent = $(".label", fig).textContent;
        var p = $$("figcaption p", fig).filter(function (x) { return !x.hidden; })[0];
        cap.textContent = p ? p.textContent : "";
        opener = a;
        dlg.showModal();
      });
    });
    dlg.addEventListener("click", function (ev) { if (ev.target === dlg) dlg.close(); });
    dlg.addEventListener("close", function () { if (opener) opener.focus(); });
  }

  /* ---------------------------------------------------------------- copy */

  function initCopy() {
    var btn = $(".copy");
    if (!btn) return;
    var status = $("#copy-status");
    btn.addEventListener("click", function () {
      var text = $("#" + btn.getAttribute("data-copy")).textContent;
      function done(ok) {
        btn.textContent = ok ? "copied" : "select and copy";
        status.textContent = ok ? "BibTeX copied to clipboard" : "Copy failed; select the text to copy it";
        setTimeout(function () { btn.textContent = "copy"; }, 1800);
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      } else {
        var range = document.createRange();
        range.selectNodeContents($("#" + btn.getAttribute("data-copy")));
        var sel = window.getSelection();
        sel.removeAllRanges(); sel.addRange(range);
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
        done(ok);
      }
    });
  }

  /* ---------------------------------------------------------------- boot */

  function onData(d) {
    DATA = d;
    $$("[data-n]").forEach(fillSpan);
    setFilmBars();
    renderArmTable();
    var sel = $("#h4-tabs [aria-selected=true]");
    renderH4(sel ? sel.getAttribute("data-view") : "prereg");
    renderTraces();
  }

  function onFail(err) {
    var msg = "Could not load data.json (" + err.message + "). Tables and traces are unavailable; the text above still shows the numbers.";
    ["#arm-table", "#h4-panel", "#trace-explorer"].forEach(function (s) {
      var host = $(s);
      if (host) { host.textContent = ""; host.appendChild(el("p", { "class": "load-error", text: msg })); }
    });
  }

  function boot() {
    initRail();
    initFilm();
    initH4Tabs();
    initFigToggle();
    initLightbox();
    initCopy();
    fetch("data.json", { cache: "no-cache" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(onData)
      .catch(onFail);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
