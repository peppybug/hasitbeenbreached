/* Has it been Breached? — public pages: shows "Your account" in the header when signed in, and runs the Save button
   on company pages. It reads only this browser's storage; it contacts our sign-in provider only when you click Save. */
(function () {
  "use strict";
  function read(k) { try { return localStorage.getItem(k) || sessionStorage.getItem(k); } catch (e) { return null; } }
  var session = null;
  try { var raw = read("hib-auth"), s = raw && JSON.parse(raw); if (s && s.user && s.refresh_token) session = s; } catch (e) {}

  var link = document.querySelector(".nav-account");
  if (link && session) {
    var u = session.user, m = u.user_metadata || {}, n = String(m.full_name || m.name || u.email || "?");
    link.href = "account.html"; link.textContent = "";
    var av = document.createElement("span"); av.className = "av"; av.setAttribute("aria-hidden", "true"); av.textContent = n.charAt(0);
    var t = document.createElement("span"); t.className = "nav-account-label"; t.textContent = "Your account";
    link.appendChild(av); link.appendChild(t); link.classList.add("in");
  }

  var btn = document.querySelector("[data-save]");
  if (!btn) return;
  var slug = btn.getAttribute("data-save"), name = btn.getAttribute("data-name"), label = btn.querySelector(".save-label");
  var watch = [];
  try { watch = JSON.parse(localStorage.getItem("hib-watch") || "[]") || []; } catch (e) {}
  function setSaved() {
    btn.classList.add("saved"); label.textContent = "On your watchlist";
    btn.href = "account.html"; btn.setAttribute("aria-label", name + " is on your watchlist. Open your watchlist");
  }
  if (session && watch.indexOf(slug) >= 0) { setSaved(); return; }
  function load(src) {
    return new Promise(function (res, rej) { var s = document.createElement("script"); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  }
  btn.addEventListener("click", function (e) {
    if (!session || btn.classList.contains("saved")) return; // signed out: the link goes to sign in, then saves
    e.preventDefault();
    if (btn.classList.contains("busy")) return;
    btn.classList.add("busy"); label.textContent = "Saving…";
    load("assets/vendor/supabase.js").then(function () { return load("assets/sb.js?v=3"); }).then(function () {
      return window.HIB.client().from("watchlist").insert({ company_slug: slug });
    }).then(function (r) {
      if (r.error && r.error.code !== "23505") throw r.error;
      watch.push(slug); window.HIB.cacheWatch(watch);
      btn.classList.remove("busy"); setSaved();
    }).catch(function () { location.href = "account.html?add=" + slug; });
  });
})();
