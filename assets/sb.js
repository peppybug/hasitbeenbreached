/* Has it been Breached? — shared Supabase setup for the sign-in pages, the account dashboard and the Save button.
   The publishable key is meant to be public. Never put a secret or service_role key in this file. */
(function () {
  "use strict";
  var URL_ = "https://tqgikyodvusrsulkagxn.supabase.co";
  var KEY = "sb_publishable_89PGSPffUtc4izXB3JrWnA_LBl2NRIl";

  // Session storage that honours "Keep me signed in".
  function ls() { try { return window.localStorage; } catch (e) { return null; } }
  function ss() { try { return window.sessionStorage; } catch (e) { return null; } }
  function remember() { var l = ls(); try { return !l || l.getItem("hib-remember") !== "0"; } catch (e) { return true; } }
  function setRemember(on) { var l = ls(); try { l && l.setItem("hib-remember", on ? "1" : "0"); } catch (e) {} }
  var storage = {
    getItem: function (k) {
      try { var l = ls(), s = ss(); return (l && l.getItem(k)) || (s && s.getItem(k)) || null; } catch (e) { return null; }
    },
    setItem: function (k, v) {
      // The code verifier must survive opening the email link in a new tab, so it always lives in localStorage.
      var keep = remember() || /code-verifier$/.test(k);
      try { var a = keep ? ls() : ss(), b = keep ? ss() : ls(); a && a.setItem(k, v); b && b.removeItem(k); } catch (e) {}
    },
    removeItem: function (k) { try { var l = ls(), s = ss(); l && l.removeItem(k); s && s.removeItem(k); } catch (e) {} }
  };

  var sb = null;
  function client() {
    if (sb) return sb;
    if (!window.supabase || !window.supabase.createClient) return null;
    sb = window.supabase.createClient(URL_, KEY, {
      auth: { flowType: "pkce", persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, storage: storage, storageKey: "hib-auth" }
    });
    return sb;
  }

  // The watchlist is cached in this browser so company pages can show "Saved" without contacting anyone.
  function cacheWatch(slugs) { try { var l = ls(); l && l.setItem("hib-watch", JSON.stringify(slugs || [])); } catch (e) {} }
  function clearLocal() { try { var l = ls(); l && l.removeItem("hib-watch"); } catch (e) {} }

  window.HIB = { URL: URL_, KEY: KEY, client: client, remember: remember, setRemember: setRemember, cacheWatch: cacheWatch, clearLocal: clearLocal };
})();
