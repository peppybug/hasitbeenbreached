/* Has it been Breached? — the "Turn off breach alerts" link in alert emails. Works without signing in.
   Nothing happens until the button is clicked, so email scanners that open links can't turn alerts off by accident. */
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); };
  function start() {
    var H = window.HIB || {}, t = new URLSearchParams(location.search).get("t") || "";
    try { history.replaceState(null, "", location.pathname); } catch (e) {}
    var title = $("[data-u-title]"), note = $("[data-u-note]"), actions = $("[data-u-actions]"), btn = $("#unsub-btn");
    function done(h, n, keepAccount) {
      title.textContent = h; note.textContent = n;
      btn.hidden = true; if (!keepAccount) actions.hidden = true;
      title.setAttribute("tabindex", "-1"); title.focus();
    }
    if (!/^[0-9a-f-]{36}$/i.test(t)) {
      done("This link doesn’t work", "Sign in and turn breach alerts off in your account settings instead.", true);
      return;
    }
    btn.addEventListener("click", function () {
      btn.disabled = true; btn.classList.add("loading");
      fetch(H.URL + "/rest/v1/rpc/alerts_unsubscribe", {
        method: "POST",
        headers: { apikey: H.KEY, "Content-Type": "application/json" },
        body: JSON.stringify({ p_token: t })
      }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (ok) {
        if (ok) done("Breach alerts are off", "We won’t email you about new breaches. You can turn alerts back on in your account settings at any time.", true);
        else done("This link doesn’t work", "Sign in and turn breach alerts off in your account settings instead.", true);
      }).catch(function () {
        btn.disabled = false; btn.classList.remove("loading");
        note.textContent = "Something went wrong. Check your connection and try again.";
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
