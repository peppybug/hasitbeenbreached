/* Has it been Breached? — the account dashboard: watchlist and settings. Needs assets/vendor/supabase.js and assets/sb.js. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var M = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  var H = window.HIB || {}, c = null, user = null;
  var DATA = [], BY = {}, WATCH = [], ready = false, tableOk = true, ALERTS = null;

  // ---------- the same helpers the search page uses ----------
  function slug(s) { return String(s).normalize("NFKD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, ""); }
  function norm(s) { return String(s || "").normalize("NFKD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/^https?:\/\//, "").replace(/^www\./, "").replace(/[^a-z0-9]+/g, ""); }
  var HIGH = /social security|insurance number|citizen service|bsn|passport|licen[cs]e|id number|id document|government id|payment card|card number|security code|cvv|bank account|brokerage account|password|passcode|puk code|authentication key|session token|private key|certificate key|security question|health|medicare|medical|claims|test result|genetic|ancestry|ethnicity|income|credit|criminal|sexual|camera video|camera stream|login|salary|home access|resident registration|clinical|payment information|tax file|card pin/i;
  var MED = /date of birth|dates of birth|home address|billing address|shipping address|phone|location|family tree|expiry|booking|stay|order|contact details|ip address|household|demographic|employment|call and text|emails and attachments|customer service|support messages|account balance|transaction|portfolio|payout|sim card|banking|delivery address|direct message|private message|mortgage|mailing address|loan/i;
  var PARTIAL = /masked|partial|last four/i;
  function sev(cat) { if ((PARTIAL.test(cat) && !/social security/i.test(cat)) || /sim card number/i.test(cat)) return "med"; return HIGH.test(cat) ? "high" : MED.test(cat) ? "med" : "low"; }
  function key(d) { var p = String(d || "").split("-"); return (+p[0] || 0) * 100 + (+p[1] || 0); }
  function fmt(d) { var p = String(d).split("-"); return p.length === 1 ? p[0] : M[+p[1] - 1] + " " + p[0]; }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  function summary(co) {
    var bs = co.breaches || [], worst = "none", latest = null;
    bs.forEach(function (b) {
      if (!latest || key(b.date) > key(latest.date)) latest = b;
      (b.categories || []).forEach(function (cat) {
        var s = sev(cat);
        if (s === "high" || (s === "med" && worst !== "high") || (s === "low" && worst === "none")) worst = s;
      });
    });
    return { n: bs.length, latest: latest, worst: bs.length ? worst : "none" };
  }

  // ---------- small UI helpers ----------
  function el(t, cls, text) { var e = document.createElement(t); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function busy(btn, on, label) {
    var l = $(".btn-label", btn);
    if (on) { btn.dataset.label = l.textContent; if (label) l.textContent = label; btn.disabled = true; btn.classList.add("loading"); btn.setAttribute("aria-busy", "true"); }
    else { if (btn.dataset.label) l.textContent = btn.dataset.label; btn.disabled = false; btn.classList.remove("loading"); btn.removeAttribute("aria-busy"); }
  }
  var toastTimer = 0;
  function toast(text, undo) {
    var t = $("#toast"), u = $(".toast-undo", t);
    $("[data-msg]", t).textContent = text;
    u.hidden = !undo; u.onclick = undo ? function () { t.hidden = true; undo(); } : null;
    t.hidden = false; clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.hidden = true; }, undo ? 6000 : 3500);
  }
  function fieldErr(input, text) {
    var p = document.getElementById(input.id + "-err");
    if (text) { input.setAttribute("aria-invalid", "true"); p.textContent = text; } else { input.removeAttribute("aria-invalid"); p.textContent = ""; }
    return !text;
  }
  function friendly(err) {
    var code = (err && err.code) || "", msg = ((err && err.message) || "").toLowerCase();
    if ((err && err.name === "AuthRetryableFetchError") || /failed to fetch|network/.test(msg)) return "We couldn’t reach the server. Check your connection and try again.";
    if (code === "P0001" || /watchlist_full/.test(msg)) return "Your watchlist is full (500 companies). Remove some to add more.";
    if (code === "weak_password" || /password should/.test(msg)) return "Please choose a stronger password: at least 10 characters.";
    if (code === "same_password") return "That’s already your password. Choose a different one.";
    if (code === "reauthentication_needed") return "For your security, sign out and sign back in, then change your password.";
    if (code === "over_request_rate_limit" || (err && err.status === 429)) return "Too many attempts. Please wait a few minutes and try again.";
    return "Something went wrong. Please try again.";
  }
  function missingTable(err) { return err && (err.code === "PGRST205" || err.code === "42P01" || err.code === "42501" || /does not exist|schema cache|permission denied/i.test(err.message || "")); }

  // ---------- tabs ----------
  function wireTabs() {
    var tabs = $$("[role=tab]");
    function show(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false"); t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) tab.focus();
      try { history.replaceState(null, "", tab.id === "tab-settings" ? "#settings" : location.pathname); } catch (e) {}
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { show(t); });
      t.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); show(tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length], true); }
      });
    });
    if (location.hash === "#settings") show($("#tab-settings"));
  }

  // ---------- watchlist ----------
  function render() {
    var list = $("#watch"), items = WATCH.filter(function (w) { return BY[w.slug]; });
    var sort = $("#sort").value;
    items.sort(function (a, b) {
      var A = BY[a.slug], B = BY[b.slug], sa = summary(A), sb2 = summary(B);
      if (sort === "name") return A.name.localeCompare(B.name);
      if (sort === "most") return sb2.n - sa.n || A.name.localeCompare(B.name);
      if (sort === "added") return String(b.added).localeCompare(String(a.added));
      return (sb2.latest ? key(sb2.latest.date) : -1) - (sa.latest ? key(sa.latest.date) : -1) || A.name.localeCompare(B.name);
    });
    list.textContent = "";
    items.forEach(function (w) { list.appendChild(card(w.slug)); });
    $("#empty").hidden = items.length > 0;
    $("#list-head").hidden = items.length === 0;
    $("[data-count]").textContent = items.length;
    $$(".chip[data-add]").forEach(function (b) { b.disabled = saved(b.getAttribute("data-add")); });
    stats(items);
    if (H.cacheWatch) H.cacheWatch(WATCH.map(function (w) { return w.slug; }));
  }

  function stats(items) {
    var breached = 0, high = 0, latest = null, latestCo = null;
    items.forEach(function (w) {
      var s = summary(BY[w.slug]);
      if (s.n) breached++;
      if (s.worst === "high") high++;
      if (s.latest && (!latest || key(s.latest.date) > key(latest.date))) { latest = s.latest; latestCo = BY[w.slug]; }
    });
    $("[data-stat=watched]").textContent = items.length;
    $("[data-sub=watched]").textContent = items.length === 1 ? "company" : "companies";
    $("[data-stat=breached]").textContent = breached;
    $("[data-sub=breached]").textContent = !items.length ? "add a company to see this" : items.length === 1 ? "of your 1 company" : "of your " + items.length + " companies";
    $("[data-stat=high]").textContent = high;
    $("[data-stat=high]").parentNode.classList.toggle("is-zero", high === 0);
    $("[data-sub=high]").textContent = high === 1 ? "company" : "companies";
    $("[data-stat=latest]").textContent = latestCo ? latestCo.name : "None";
    $("[data-sub=latest]").textContent = latest ? fmt(latest.date) : items.length ? "among your companies" : "nothing to show yet";
  }

  var REMOVE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  function card(s) {
    var co = BY[s], sm = summary(co);
    var li = el("li", "wcard sev-" + sm.worst);
    var id = el("div", "wc-id");
    var av = el("span", "wc-av c" + (co.name.charCodeAt(0) % 4), co.name.charAt(0)); av.setAttribute("aria-hidden", "true");
    var nm = el("div"), h = el("h3"), a = el("a", 0, co.name); a.href = "company/" + s; h.appendChild(a); nm.appendChild(h); nm.appendChild(el("p", "wc-site", co.website));
    id.appendChild(av); id.appendChild(nm); li.appendChild(id);

    var f = el("dl", "wc-facts");
    function fact(k, v, sub) { var d = el("div"); d.appendChild(el("dt", 0, k)); var dd = el("dd"); if (typeof v === "string") dd.textContent = v; else dd.appendChild(v); if (sub) dd.appendChild(el("span", "s", sub)); d.appendChild(dd); f.appendChild(d); }
    fact("Breaches", String(sm.n));
    fact("Latest", sm.latest ? fmt(sm.latest.date) : "None on record", sm.latest ? sm.latest.title : "");
    var label = { high: "High risk", med: "Medium risk", low: "Lower risk", none: "No breaches" }[sm.worst];
    fact("Worst data exposed", el("span", "badge " + sm.worst, label));
    li.appendChild(f);

    var act = el("div", "wc-act");
    var view = el("a", "btn ghost sm", "View report"); view.href = "company/" + s; view.setAttribute("aria-label", "View report for " + co.name);
    var rm = el("button", "icon-btn"); rm.type = "button"; rm.innerHTML = REMOVE; rm.setAttribute("aria-label", "Remove " + co.name + " from your watchlist");
    rm.addEventListener("click", function () { remove(s); });
    act.appendChild(view); act.appendChild(rm); li.appendChild(act);
    return li;
  }

  function saved(s) { return WATCH.some(function (w) { return w.slug === s; }); }

  async function add(s, quiet) {
    var co = BY[s];
    if (!co) return false;
    if (saved(s)) { if (!quiet) toast(co.name + " is already on your watchlist."); return true; }
    if (!tableOk) { $("#setup-warn").hidden = false; return false; }
    var r = await c.from("watchlist").insert({ company_slug: s });
    if (r.error && r.error.code !== "23505") {
      if (missingTable(r.error)) { tableOk = false; $("#setup-warn").hidden = false; return false; }
      $("#add-err").textContent = friendly(r.error); return false;
    }
    WATCH.push({ slug: s, added: new Date().toISOString() });
    render();
    toast("Added " + co.name + " to your watchlist.");
    return true;
  }

  async function remove(s) {
    var co = BY[s], prev = WATCH.slice();
    WATCH = WATCH.filter(function (w) { return w.slug !== s; });
    render();
    var r = await c.from("watchlist").delete().eq("company_slug", s);
    if (r.error) { WATCH = prev; render(); toast(friendly(r.error)); return; }
    toast("Removed " + co.name + ".", function () { add(s, true).then(function (ok) { if (ok) toast("Put " + co.name + " back on your watchlist."); }); });
  }

  // ---------- add-a-company search box (an ARIA combobox) ----------
  function matches(term) {
    var t = norm(term); if (t.length < 2) return [];
    var out = [];
    DATA.forEach(function (co) {
      var keys = [co.name, co.website].concat(co.aliases || [], co.domains || []).map(norm), best = 9;
      keys.forEach(function (k, i) { if (k === t) best = Math.min(best, 0); else if (k.indexOf(t) === 0) best = Math.min(best, i === 0 ? 1 : 2); else if (k.indexOf(t) > 0) best = Math.min(best, 3); });
      if (best < 9) out.push({ co: co, rank: best });
    });
    out.sort(function (a, b) { return a.rank - b.rank || a.co.name.localeCompare(b.co.name); });
    return out.slice(0, 8).map(function (x) { return x.co; });
  }
  function wireAdd() {
    var form = $("#add-form"), q = $("#add-q"), list = $("#add-list"), btn = $(".btn", form), opts = [], active = -1;
    function close() { list.hidden = true; q.setAttribute("aria-expanded", "false"); q.removeAttribute("aria-activedescendant"); active = -1; }
    function paint() {
      $$("li", list).forEach(function (li, i) { li.setAttribute("aria-selected", i === active ? "true" : "false"); });
      if (active >= 0) { q.setAttribute("aria-activedescendant", "opt-" + active); var li = document.getElementById("opt-" + active); if (li) li.scrollIntoView({ block: "nearest" }); }
      else q.removeAttribute("aria-activedescendant");
    }
    function open() {
      opts = matches(q.value); list.textContent = ""; active = -1;
      if (norm(q.value).length < 2) { close(); return; }
      if (!opts.length) {
        var n = el("li", "none", "No company found. You can ask us to add it from the Contact page."); n.setAttribute("role", "option"); n.setAttribute("aria-disabled", "true"); list.appendChild(n);
      }
      opts.forEach(function (co, i) {
        var li = el("li"); li.id = "opt-" + i; li.setAttribute("role", "option");
        var left = el("span"); left.appendChild(el("span", "o-name", co.name)); left.appendChild(document.createTextNode(" ")); left.appendChild(el("span", "o-site", co.website));
        li.appendChild(left);
        var isSaved = saved(slug(co.name));
        li.appendChild(el("span", "o-tag" + (isSaved ? " saved" : ""), isSaved ? "Saved" : plural(co.breaches.length, "breach").replace("breachs", "breaches")));
        li.addEventListener("mousedown", function (e) { e.preventDefault(); choose(i); });
        list.appendChild(li);
      });
      list.hidden = false; q.setAttribute("aria-expanded", "true");
    }
    async function choose(i) {
      var co = opts[i]; if (!co) return;
      close(); $("#add-err").textContent = "";
      busy(btn, true, "Adding…");
      var ok = await add(slug(co.name));
      busy(btn, false);
      if (ok) { q.value = ""; }
      q.focus();
    }
    q.addEventListener("input", function () { $("#add-err").textContent = ""; open(); });
    q.addEventListener("focus", function () { if (q.value) open(); });
    q.addEventListener("blur", function () { setTimeout(close, 100); });
    q.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); if (list.hidden) open(); active = Math.min(active + 1, opts.length - 1); paint(); }
      else if (e.key === "ArrowUp") { e.preventDefault(); active = Math.max(active - 1, 0); paint(); }
      else if (e.key === "Escape") { close(); }
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (norm(q.value).length < 2) { $("#add-err").textContent = "Type at least two letters of a company name or website."; q.focus(); return; }
      opts = matches(q.value);
      if (!opts.length) { $("#add-err").textContent = "We couldn’t find that company. Check the spelling, or ask us to add it from the Contact page."; return; }
      choose(active >= 0 ? active : 0);
    });
    $$(".chip[data-add]").forEach(function (b) {
      b.addEventListener("click", async function () { b.disabled = true; var ok = await add(b.getAttribute("data-add")); if (!ok) b.disabled = false; });
    });
    $("#sort").addEventListener("change", function () { try { localStorage.setItem("hib-sort", this.value); } catch (e) {} render(); });
    try { var s = localStorage.getItem("hib-sort"); if (s && $('#sort option[value="' + s + '"]')) $("#sort").value = s; } catch (e) {}
  }

  // ---------- settings ----------
  function wireSettings() {
    var m = user.user_metadata || {}, prov = (user.app_metadata && user.app_metadata.providers) || [user.app_metadata && user.app_metadata.provider].filter(Boolean);
    var name = m.full_name || m.name || "";
    $("#name").value = name;
    $("[data-email]").textContent = user.email || "";
    $("[data-providers]").textContent = prov.map(function (p) { return p === "google" ? "Google" : p === "email" ? "Email and password" : p; }).join(", ") || "Email and password";
    $("[data-since]").textContent = new Date(user.created_at).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
    if (prov.indexOf("email") < 0) {
      $("[data-pw-title]").textContent = "Set a password";
      $("[data-pw-note]").textContent = "You sign in with Google. You can also set a password to sign in with your email address. Use at least 10 characters.";
    }

    $("#name-form").addEventListener("submit", async function (e) {
      e.preventDefault();
      var i = $("#name"), v = i.value.trim(), btn = $(".btn", this);
      if (!fieldErr(i, !v ? "Enter your name." : "")) return i.focus();
      busy(btn, true, "Saving…");
      var r = await c.auth.updateUser({ data: { full_name: v } });
      busy(btn, false);
      if (r.error) return fieldErr(i, friendly(r.error));
      user = r.data.user; greet(); toast("Your name has been saved.");
    });

    $("#pw-form").addEventListener("submit", async function (e) {
      e.preventDefault();
      var a = $("#pw"), b = $("#pw2"), btn = $(".btn", this);
      var ok1 = fieldErr(a, !a.value ? "Choose a new password." : a.value.length < 10 ? "Use at least 10 characters." : a.value.length > 72 ? "Use 72 characters or fewer." : "");
      var ok2 = fieldErr(b, !b.value ? "Type the password again." : b.value !== a.value ? "The passwords don’t match." : "");
      if (!ok1) return a.focus(); if (!ok2) return b.focus();
      busy(btn, true, "Saving…");
      var r = await c.auth.updateUser({ password: a.value });
      busy(btn, false);
      if (r.error) return fieldErr(a, friendly(r.error));
      a.value = b.value = "";
      await c.auth.signOut({ scope: "others" });
      toast("Password saved. You’ve been signed out on your other devices.");
    });

    $("#signout").addEventListener("click", async function () {
      busy(this, true, "Signing out…");
      await c.auth.signOut({ scope: "local" });
      if (H.clearLocal) H.clearLocal();
      location.replace("login.html?signedout=1");
    });
    $("#signout-all").addEventListener("click", async function () {
      busy(this, true, "Signing out…");
      await c.auth.signOut({ scope: "global" });
      if (H.clearLocal) H.clearLocal();
      location.replace("login.html?signedout=1");
    });

    $("#del-form").addEventListener("submit", async function (e) {
      e.preventDefault();
      var i = $("#del"), btn = $(".btn", this);
      if (!fieldErr(i, i.value.trim() !== "DELETE" ? "Type DELETE in capital letters to confirm." : "")) return i.focus();
      busy(btn, true, "Deleting…");
      var r = await c.rpc("delete_my_account");
      if (r.error) { busy(btn, false); return fieldErr(i, missingTable(r.error) ? "Deleting accounts isn’t available yet. Email contact@hasitbeenbreached.com and we’ll do it for you." : friendly(r.error)); }
      await c.auth.signOut({ scope: "local" });
      if (H.clearLocal) H.clearLocal();
      location.replace("login.html?deleted=1");
    });
  }

  function greet() {
    var m = user.user_metadata || {}, name = (m.full_name || m.name || "").trim();
    $("[data-first]").textContent = name ? name.split(/\s+/)[0] : "there";
    $("[data-initial]").textContent = (name || user.email || "?").charAt(0);
  }

  // ---------- start ----------
  function fail(text) { $("#dash-wait").hidden = true; var e = $("#dash-error"); e.textContent = text; e.hidden = false; }

  async function start() {
    c = H.client ? H.client() : null;
    if (!c) return fail("Your account can’t be loaded right now. Please refresh, or try again later.");
    var q = new URLSearchParams(location.search), addSlug = (q.get("add") || "").match(/^[a-z0-9-]{1,120}$/) ? q.get("add") : "";
    var hadLink = q.has("code") || q.has("token_hash");
    var linkErr = /error/.test(location.hash) || q.has("error");
    if (q.get("token_hash")) { try { await c.auth.verifyOtp({ token_hash: q.get("token_hash"), type: q.get("type") || "email" }); } catch (e) {} }
    var s = (await c.auth.getSession()).data.session;
    try { history.replaceState(null, "", location.pathname + (location.hash === "#settings" ? "#settings" : "")); } catch (e) {}
    if (!s) {
      var nxt = addSlug ? "account.html?add=" + addSlug : "account.html";
      location.replace(hadLink && !linkErr ? "login.html?confirmed=1&next=" + encodeURIComponent(nxt) : "login.html?next=" + encodeURIComponent(nxt));
      return;
    }
    user = s.user;
    greet();

    try {
      var results = await Promise.all([
        fetch("data/breaches.json", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw new Error("data"); return r.json(); }),
        c.from("watchlist").select("company_slug, added_at"),
        c.rpc("my_email_alerts").then(function (r) { return r; }, function () { return { error: true }; })
      ]);
      ALERTS = results[2] && !results[2].error ? results[2].data !== false : null;
      DATA = results[0].companies; DATA.forEach(function (co) { BY[slug(co.name)] = co; });
      var w = results[1];
      if (w.error) { if (missingTable(w.error)) { tableOk = false; $("#setup-warn").hidden = false; } else throw w.error; }
      WATCH = (w.data || []).map(function (r) { return { slug: r.company_slug, added: r.added_at }; });
    } catch (e) { return fail("We couldn’t load your watchlist. Check your connection and refresh the page."); }

    wireTabs(); wireAdd(); wireSettings(); wireAlerts();
    render();
    $("#dash-wait").hidden = true; $("#dash").hidden = false; ready = true;
    if (hadLink && !linkErr) toast("Your email is confirmed. Welcome!");
    if (addSlug && BY[addSlug]) await add(addSlug);
  }

  // ---------- breach alert emails ----------
  // Hidden when alerts aren't set up in the database yet (ALERTS is null).
  function showAlerts() {
    var email = user && user.email ? user.email : "your email address";
    $$("[data-alerts-switch]").forEach(function (b) { b.setAttribute("aria-checked", ALERTS ? "true" : "false"); });
    $$("[data-alerts-note]").forEach(function (n) {
      n.textContent = ALERTS ? "We’ll email " + email + " when a company on your watchlist has a new breach."
                             : "Off. Turn on to get an email when a company on your watchlist has a new breach.";
    });
  }
  function wireAlerts() {
    if (ALERTS === null) return;
    $$("[data-alerts]").forEach(function (e) { e.hidden = false; });
    showAlerts();
    var saving = false;
    $$("[data-alerts-switch]").forEach(function (b) {
      b.addEventListener("click", async function () {
        if (saving) return;
        saving = true; var was = ALERTS; ALERTS = !was; showAlerts();
        var r = await c.rpc("set_email_alerts", { p_on: ALERTS });
        saving = false;
        if (r.error) { ALERTS = was; showAlerts(); toast("We couldn’t change your alert setting. Please try again."); return; }
        toast(ALERTS ? "Breach alerts are on" : "Breach alerts are off");
      });
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
