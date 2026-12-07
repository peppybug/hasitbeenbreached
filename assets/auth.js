/* Has it been Breached? — sign-in pages. Talks to Supabase Auth; nothing here runs on the public pages.
   The publishable key is meant to be public. Never put a secret or service_role key in this file. */
(function () {
  "use strict";
  var ORIGIN = location.origin;
  var page = document.body.getAttribute("data-page");
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var H = window.HIB || {};
  var SUPABASE_URL = H.URL, SUPABASE_KEY = H.KEY;
  var client = function () { return H.client ? H.client() : null; };
  var setRemember = function (on) { if (H.setRemember) H.setRemember(on); };

  // ---------- messages people can act on ----------
  function friendly(err) {
    if (!err) return "Something went wrong. Please try again.";
    var code = err.code || "", msg = (err.message || "").toLowerCase(), status = err.status;
    if (err.name === "AuthRetryableFetchError" || status === 0 || /failed to fetch|network/.test(msg))
      return "We couldn’t reach the sign-in service. Check your connection and try again.";
    if (code === "invalid_credentials" || /invalid login credentials/.test(msg))
      return "That email and password don’t match. Check them and try again.";
    if (code === "email_not_confirmed" || /email not confirmed/.test(msg))
      return "You need to confirm your email first. Open the link we sent when you signed up.";
    if (code === "over_request_rate_limit" || code === "over_email_send_rate_limit" || status === 429)
      return "Too many attempts. Please wait a few minutes and try again.";
    if (code === "weak_password" || /password should/.test(msg))
      return "Please choose a stronger password: at least 10 characters, ideally a short phrase.";
    if (code === "same_password") return "Your new password must be different from your old one.";
    if (code === "email_address_invalid") return "That email address can’t be used. Please try another one.";
    if (code === "signup_disabled") return "New accounts can’t be created right now. Please try again later.";
    if (code === "otp_expired" || /expired|invalid.*(link|token)/.test(msg)) return "This link has expired or was already used.";
    return "Something went wrong. Please try again.";
  }

  function alertBox(form, text, kind) {
    var a = $(".alert", form); if (!a) return;
    if (!text) { a.hidden = true; a.textContent = ""; return; }
    a.className = "alert" + (kind ? " " + kind : "");
    a.textContent = text; a.hidden = false;
  }

  function busy(btn, on, label) {
    if (!btn) return;
    var l = $(".btn-label", btn);
    if (on) { btn.dataset.label = l.textContent; l.textContent = label; btn.disabled = true; btn.setAttribute("aria-busy", "true"); btn.classList.add("loading"); }
    else { if (btn.dataset.label) l.textContent = btn.dataset.label; btn.disabled = false; btn.removeAttribute("aria-busy"); btn.classList.remove("loading"); }
  }

  // ---------- field validation ----------
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function setErr(input, text) {
    var p = document.getElementById(input.id + "-err"), f = input.closest(".field");
    if (text) { input.setAttribute("aria-invalid", "true"); f && f.classList.add("bad"); if (p) p.textContent = text; }
    else { input.removeAttribute("aria-invalid"); f && f.classList.remove("bad"); if (p) p.textContent = ""; }
    return !text;
  }
  var rules = {
    name: function (v) { return v.trim() ? (v.trim().length > 80 ? "Use 80 characters or fewer." : "") : "Enter your name."; },
    email: function (v) { v = v.trim(); return !v ? "Enter your email address." : (!EMAIL.test(v) || v.length > 254 ? "Enter an email address like name@example.com." : ""); },
    password: function (v) {
      if (!v) return page === "login" ? "Enter your password." : "Choose a password.";
      if (page === "login") return "";
      if (v.length < 10) return "Use at least 10 characters.";
      if (v.length > 72) return "Use 72 characters or fewer.";
      if (COMMON.indexOf(v.toLowerCase()) >= 0) return "That password is too common. Try a short phrase instead.";
      return "";
    },
    confirm: function (v) { var p = $("#password"); return !v ? "Type the password again." : (p && v !== p.value ? "The passwords don’t match." : ""); }
  };
  var COMMON = ["password123", "password1234", "1234567890", "qwertyuiop", "iloveyou12", "letmein123", "welcome123", "passw0rd123", "abcdefghij", "0987654321", "1q2w3e4r5t", "qwerty1234", "administrator", "hasitbeenbreached"];
  function check(input) { var r = rules[input.id]; return r ? setErr(input, r(input.value)) : true; }
  function validate(form) {
    var first = null;
    $$("input[id]", form).forEach(function (i) { if (rules[i.id] && !check(i) && !first) first = i; });
    if (first) first.focus();
    return !first;
  }
  function wireValidation(form) {
    $$("input[id]", form).forEach(function (i) {
      if (!rules[i.id]) return;
      i.addEventListener("blur", function () { if (i.value || i.dataset.touched) { i.dataset.touched = "1"; check(i); } });
      i.addEventListener("input", function () {
        if (i.getAttribute("aria-invalid")) check(i);
        if (i.id === "password") { var c = $("#confirm"); if (c && c.getAttribute("aria-invalid")) check(c); }
      });
    });
  }

  // ---------- password extras: show/hide, caps lock, strength ----------
  function wirePasswords() {
    $$(".pw-toggle").forEach(function (b) {
      var input = document.getElementById(b.getAttribute("aria-controls"));
      b.addEventListener("click", function () {
        var show = input.type === "password";
        input.type = show ? "text" : "password";
        b.setAttribute("aria-pressed", show ? "true" : "false");
        b.setAttribute("aria-label", show ? "Hide password" : "Show password");
        mascotMood();
        input.focus({ preventScroll: true });
      });
    });
    $$(".pw input").forEach(function (i) {
      var caps = document.getElementById(i.id + "-caps");
      var f = function (e) { if (caps && e.getModifierState) caps.hidden = !e.getModifierState("CapsLock"); };
      i.addEventListener("keydown", f); i.addEventListener("keyup", f);
      i.addEventListener("blur", function () { if (caps) caps.hidden = true; });
    });
    var pw = $("#password"), meter = $(".meter"), txt = $("#meter-txt");
    if (pw && meter) pw.addEventListener("input", function () {
      var v = pw.value, s = 0;
      if (v.length >= 10) s++;
      if (v.length >= 14) s++;
      var kinds = [/[a-z]/, /[A-Z]/, /\d/, /[^A-Za-z0-9]/].filter(function (r) { return r.test(v); }).length;
      if (kinds >= 3 || /\s/.test(v.trim())) s++;
      if (v.length >= 18) s++;
      if (v.length < 10 || COMMON.indexOf(v.toLowerCase()) >= 0) s = v ? 0 : -1;
      meter.setAttribute("data-s", String(s));
      txt.textContent = s < 0 ? "" : ["Too short", "Okay", "Good", "Strong", "Very strong"][s];
    });
  }

  // ---------- the mascot watches the pointer, and covers its eyes while you type a password ----------
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function mascotMood() {
    var art = $(".auth-art"); if (!art) return;
    var a = document.activeElement;
    var typing = a && a.matches && a.matches(".pw input");
    var shown = typing && a.type === "text";
    art.classList.toggle("shy", !!typing && !shown);
    art.classList.toggle("peek", !!shown);
  }
  function wireMascot() {
    document.addEventListener("focusin", mascotMood);
    document.addEventListener("focusout", function () { setTimeout(mascotMood, 0); });
    var eyes = $$(".eye");
    if (!eyes.length || reduce) return;
    var raf = 0, last = null;
    window.addEventListener("pointermove", function (e) {
      last = e; if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        eyes.forEach(function (eye) {
          var r = eye.getBoundingClientRect(); if (!r.width) return;
          var dx = last.clientX - (r.left + r.width / 2), dy = last.clientY - (r.top + r.height / 2);
          var d = Math.sqrt(dx * dx + dy * dy) || 1, k = Math.min(1, d / 220), m = parseFloat(eye.getAttribute("data-m")) || 0;
          eye.querySelector(".pupil").setAttribute("transform", "translate(" + (dx / d * m * k).toFixed(1) + " " + (dy / d * m * k).toFixed(1) + ")");
        });
      });
    }, { passive: true });
  }

  // ---------- helpers ----------
  function next() {
    var n = new URLSearchParams(location.search).get("next");
    // Only addresses on this site: the home page, an auth page, a company page, or the dashboard (optionally saving a company).
    return /^(\.\/|[a-z-]+\.html|company\/[a-z0-9-]+\.html|account\.html\?add=[a-z0-9-]+)$/.test(n || "") ? n : "account.html";
  }
  function urlError() {
    var h = new URLSearchParams(location.hash.slice(1)), q = new URLSearchParams(location.search);
    var code = h.get("error_code") || q.get("error_code"), e = h.get("error") || q.get("error");
    return code || e ? { code: code || e, message: h.get("error_description") || q.get("error_description") || "" } : null;
  }
  function cleanUrl() { try { history.replaceState(null, "", location.pathname); } catch (e) {} }
  function showDone(form, id, email) {
    var d = document.getElementById(id);
    form.hidden = true;
    $$("[data-email]", d).forEach(function (n) { n.textContent = email; });
    d.hidden = false; d.focus();
  }
  async function getSession() {
    var c = client(); if (!c) return null;
    var r = await c.auth.getSession();
    return r.data && r.data.session;
  }

  // Show Google buttons only when Google sign-in is switched on in Supabase.
  async function wireGoogle() {
    var blocks = $$("[data-google]"); if (!blocks.length) return;
    try {
      var r = await fetch(SUPABASE_URL + "/auth/v1/settings", { headers: { apikey: SUPABASE_KEY } });
      var s = await r.json();
      if (!(s.external && s.external.google)) return;
    } catch (e) { return; }
    blocks.forEach(function (b) { b.hidden = false; });
    $$("[data-google-btn]").forEach(function (btn) {
      btn.addEventListener("click", async function () {
        var form = btn.closest("form");
        alertBox(form, "");
        btn.disabled = true; btn.classList.add("loading");
        setRemember(true);
        var r = await client().auth.signInWithOAuth({ provider: "google", options: { redirectTo: ORIGIN + "/" + next() } });
        if (r.error) { btn.disabled = false; btn.classList.remove("loading"); alertBox(form, friendly(r.error)); }
      });
    });
  }

  // ---------- pages ----------
  async function login() {
    var form = $("#login-form"), btn = $(".btn-main", form);
    var q = new URLSearchParams(location.search);
    if (q.get("confirmed")) alertBox(form, "Your email is confirmed. Sign in to continue.", "ok");
    if (q.get("reset")) alertBox(form, "Your password has been changed. Sign in with your new password.", "ok");
    if (q.get("signedout")) alertBox(form, "You’ve been signed out.", "ok");
    if (q.get("deleted")) alertBox(form, "Your account and watchlist have been deleted.", "ok");
    if (/add=/.test(next())) alertBox(form, "Sign in or create a free account to save companies to your watchlist.", "ok");
    if (await getSession()) { location.replace(next()); return; }
    form.addEventListener("submit", async function (e) {
      e.preventDefault(); alertBox(form, "");
      if (!validate(form)) return;
      busy(btn, true, "Signing in…");
      setRemember($("#remember").checked);
      try {
        var r = await client().auth.signInWithPassword({ email: $("#email").value.trim(), password: $("#password").value });
        if (r.error) throw r.error;
        btn.classList.add("ok"); $(".btn-label", btn).textContent = "Signed in";
        location.assign(next());
      } catch (err) {
        busy(btn, false); alertBox(form, friendly(err));
        if ((err.code || "") === "invalid_credentials") { $("#password").value = ""; $("#password").focus(); }
      }
    });
  }

  async function signup() {
    var form = $("#signup-form"), btn = $(".btn-main", form);
    if (await getSession()) { location.replace(next()); return; }
    form.addEventListener("submit", async function (e) {
      e.preventDefault(); alertBox(form, "");
      if (!validate(form)) return;
      busy(btn, true, "Creating account…");
      var email = $("#email").value.trim();
      try {
        var r = await client().auth.signUp({
          email: email, password: $("#password").value,
          options: { data: { full_name: $("#name").value.trim() }, emailRedirectTo: ORIGIN + "/" + next() }
        });
        if (r.error) throw r.error;
        if (r.data.session) { location.assign("account.html"); return; }
        // The same message whether or not the address already has an account, so this page can’t be used to check who has one.
        showDone(form, "signup-done", email);
      } catch (err) { busy(btn, false); alertBox(form, friendly(err)); }
    });
  }

  async function forgot() {
    var form = $("#forgot-form"), btn = $(".btn-main", form);
    form.addEventListener("submit", async function (e) {
      e.preventDefault(); alertBox(form, "");
      if (!validate(form)) return;
      busy(btn, true, "Sending…");
      var email = $("#email").value.trim();
      try {
        var r = await client().auth.resetPasswordForEmail(email, { redirectTo: ORIGIN + "/reset-password.html" });
        if (r.error && r.error.status !== 404) throw r.error;
        showDone(form, "forgot-done", email);
      } catch (err) { busy(btn, false); alertBox(form, friendly(err)); }
    });
  }

  async function reset() {
    var form = $("#reset-form"), btn = $(".btn-main", form), wait = $("#reset-wait"), bad = $("#reset-bad");
    var c = client(), q = new URLSearchParams(location.search), ok = false;
    if (!urlError()) {
      try {
        if (q.get("token_hash")) {
          var v = await c.auth.verifyOtp({ token_hash: q.get("token_hash"), type: "recovery" });
          ok = !v.error && !!v.data.session;
        } else {
          // detectSessionInUrl swaps the ?code= in the link for a session during start-up.
          ok = !!(await getSession());
        }
      } catch (e) { ok = false; }
    }
    cleanUrl(); wait.hidden = true;
    if (!ok) { bad.hidden = false; bad.focus(); return; }
    form.hidden = false; $("#password").focus();
    form.addEventListener("submit", async function (e) {
      e.preventDefault(); alertBox(form, "");
      if (!validate(form)) return;
      busy(btn, true, "Saving…");
      try {
        var r = await c.auth.updateUser({ password: $("#password").value });
        if (r.error) throw r.error;
        await c.auth.signOut({ scope: "others" });
        await c.auth.signOut();
        location.replace("login.html?reset=1");
      } catch (err) { busy(btn, false); alertBox(form, friendly(err)); }
    });
  }

  // ---------- start ----------
  function carryNext() {
    var n = new URLSearchParams(location.search).get("next");
    if (!n || next() !== n) return;
    $$('a[href="signup.html"], a[href="login.html"]').forEach(function (a) { a.href = a.getAttribute("href") + "?next=" + encodeURIComponent(n); });
  }

  function start() {
    carryNext();
    wirePasswords(); wireMascot();
    $$("form.auth-form").forEach(wireValidation);
    if (!client()) {
      var w = $(".config-warn"); if (w) w.hidden = false;
      $$("form.auth-form button, form.auth-form input").forEach(function (el) { el.disabled = true; });
      $$(".checking").forEach(function (el) { el.hidden = true; });
      return;
    }
    wireGoogle();
    var run = { login: login, signup: signup, "forgot-password": forgot, "reset-password": reset }[page];
    if (run) run().catch(function () {
      var w = $(".config-warn"); if (w) { w.textContent = "We couldn’t reach the sign-in service. Check your connection and refresh."; w.hidden = false; }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
