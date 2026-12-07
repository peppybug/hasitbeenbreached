"""Builds the sign-in pages (login, signup, forgot-password, reset-password, account) from one template.

They are separate from the public site: their own stylesheet (assets/auth.css) and script (assets/auth.js),
no links from the existing pages, and not listed in the sitemap.
Run:  python3 tools/build_auth.py
"""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNT = len(json.loads((ROOT / "data" / "breaches.json").read_text(encoding="utf-8"))["companies"])
V = "2"  # bump to refresh cached auth.css / auth.js

# ---------- the illustration: flat characters keeping watch (shield, magnifier blob, yellow friend, padlock) ----------
INK, BLUE, PINK, YELLOW, WHITE = "#14172B", "#105BFF", "#FF80B5", "#FFC83D", "#FFFFFF"

def eye(cx, cy, r, pr, n, look=-0.6, lid=INK):
    """An eye that can follow the pointer (.pupil moves up to data-m units) and close (.lid shows)."""
    m = round(r - pr - 2, 1)
    return ('<g class="eye b%d" data-m="%s">'
            '<g class="open"><ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>'
            '<g class="pupil" transform="translate(%.1f 0)"><circle cx="%s" cy="%s" r="%s" fill="%s"/>'
            '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/></g></g>'
            '<path class="lid" d="M%.1f %.1f Q %s %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
            '</g>') % (n, m, cx, cy, r, round(r * 1.1, 1), WHITE, m * look, cx, cy, pr, INK,
                       cx + pr * .35, cy - pr * .35, max(1.6, pr * .3), WHITE,
                       cx - r * .75, cy, cx, cy + r * .55, cx + r * .75, cy, lid, max(3, r * .22))

def art():
    return '''<svg class="art-svg" viewBox="0 70 600 450" role="img" aria-labelledby="art-t" focusable="false">
<title id="art-t">A blue shield, a pink blob with a magnifying glass, a yellow friend and a small padlock, keeping watch</title>
<path d="M92 92 l26 62 l9 -25 l25 -9 z" fill="''' + INK + '''"/>
<path class="spark s1" d="M500 96 q4 18 22 22 q-18 4 -22 22 q-4 -18 -22 -22 q18 -4 22 -22z" fill="''' + PINK + '''"/>
<path class="spark s2" d="M70 300 q3 12 15 15 q-12 3 -15 15 q-3 -12 -15 -15 q12 -3 15 -15z" fill="''' + BLUE + '''"/>
<circle cx="450" cy="200" r="9" fill="none" stroke="''' + INK + '''" stroke-width="4"/>

<g class="ch c-yellow">
 <rect x="392" y="300" width="138" height="250" rx="40" fill="''' + YELLOW + '''"/>
 ''' + eye(438, 360, 14, 6.5, 3) + eye(486, 360, 14, 6.5, 3) + '''
 <path d="M448 402 h30" stroke="''' + INK + '''" stroke-width="5" stroke-linecap="round"/>
</g>

<g class="ch c-shield">
 <rect x="258" y="440" width="22" height="90" rx="8" fill="''' + BLUE + '''"/>
 <rect x="326" y="440" width="22" height="90" rx="8" fill="''' + BLUE + '''"/>
 <path d="M302 88 C352 114 392 120 414 122 L414 290 C414 368 366 420 302 456 C238 420 190 368 190 290 L190 122 C212 120 252 114 302 88 Z" fill="''' + BLUE + '''"/>
 <path d="M302 126 C340 146 368 151 384 152 L384 288 C384 350 349 392 302 420 C255 392 220 350 220 288 L220 152 C236 151 264 146 302 126 Z" fill="none" stroke="''' + WHITE + '''" stroke-opacity=".28" stroke-width="5"/>
 ''' + eye(268, 238, 30, 13, 1) + eye(338, 238, 30, 13, 1) + '''
 <path class="mouth" d="M282 312 Q 302 334 322 312" fill="none" stroke="''' + INK + '''" stroke-width="7" stroke-linecap="round"/>
</g>

<g class="ch c-pink">
 <path d="M18 540 A 128 128 0 0 1 274 540 Z" fill="''' + PINK + '''"/>
 ''' + eye(112, 470, 16, 7, 2) + eye(168, 470, 16, 7, 2) + '''
 <ellipse cx="140" cy="508" rx="11" ry="9" fill="''' + INK + '''"/>
 <g class="lens">
  <path d="M232 474 L268 438" stroke="''' + INK + '''" stroke-width="13" stroke-linecap="round"/>
  <circle cx="292" cy="414" r="36" fill="''' + WHITE + '''" fill-opacity=".55" stroke="''' + INK + '''" stroke-width="10"/>
  <path d="M272 402 a22 22 0 0 1 16 -14" fill="none" stroke="''' + WHITE + '''" stroke-width="5" stroke-linecap="round"/>
 </g>
</g>

<g class="ch c-lock">
 <path d="M488 446 V420 a30 30 0 0 1 60 0 V446" fill="none" stroke="#9AA2BE" stroke-width="12"/>
 <rect x="470" y="440" width="96" height="100" rx="18" fill="''' + INK + '''"/>
 ''' + eye(502, 478, 11, 5, 4, lid=WHITE) + eye(534, 478, 11, 5, 4, lid=WHITE) + '''
 <path d="M510 504 Q 518 512 526 504" fill="none" stroke="''' + WHITE + '''" stroke-width="4" stroke-linecap="round"/>
</g>
</svg>'''

ART = art()

# ---------- page template ----------
GOOGLE = '''<svg viewBox="0 0 18 18" width="18" height="18" aria-hidden="true"><path fill="#4285F4" d="M17.64 9.2c0-.64-.06-1.25-.16-1.84H9v3.48h4.84a4.14 4.14 0 0 1-1.8 2.72v2.26h2.92c1.7-1.57 2.68-3.88 2.68-6.62z"/><path fill="#34A853" d="M9 18c2.43 0 4.47-.8 5.96-2.18l-2.92-2.26c-.8.54-1.84.86-3.04.86-2.34 0-4.32-1.58-5.03-3.7H.96v2.33A9 9 0 0 0 9 18z"/><path fill="#FBBC05" d="M3.97 10.72A5.4 5.4 0 0 1 3.68 9c0-.6.1-1.18.29-1.72V4.95H.96A9 9 0 0 0 0 9c0 1.45.35 2.83.96 4.05l3.01-2.33z"/><path fill="#EA4335" d="M9 3.58c1.32 0 2.5.45 3.44 1.35l2.58-2.58A9 9 0 0 0 .96 4.95l3.01 2.33C4.68 5.16 6.66 3.58 9 3.58z"/></svg>'''

EYE = '<svg class="ic-show" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg><svg class="ic-hide" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 3l18 18M10.6 5.1A10 10 0 0 1 12 5c6.4 0 10 7 10 7a17 17 0 0 1-3.2 4.1M6.6 6.6C3.7 8.4 2 12 2 12s3.6 7 10 7a9.6 9.6 0 0 0 5.4-1.6M9.9 9.9a3 3 0 0 0 4.2 4.2"/></svg>'

def field(id_, label, type_="text", autocomplete="", extra="", hint="", password=False, aside=""):
    inp = '<input id="%s" name="%s" type="%s" autocomplete="%s" aria-describedby="%s-err%s" %s>' % (
        id_, id_, type_, autocomplete, id_, (" %s-hint" % id_) if hint else "", extra)
    if password:
        inp = ('<div class="pw">%s<button type="button" class="pw-toggle" aria-controls="%s" aria-pressed="false" aria-label="Show password">%s</button></div>'
               '<p class="caps" id="%s-caps" hidden>Caps Lock is on</p>' % (inp, id_, EYE, id_))
    head = '<div class="lbl"><label for="%s">%s</label>%s</div>' % (id_, label, aside)
    return ('<div class="field">%s%s%s<p class="err" id="%s-err"></p></div>'
            % (head, inp, ('<p class="hint" id="%s-hint">%s</p>' % (id_, hint)) if hint else "", id_))

def google_block(verb):
    return ('<div class="oauth" data-google hidden><div class="or"><span>or</span></div>'
            '<button type="button" class="btn-alt" data-google-btn>%s<span>%s with Google</span></button></div>' % (GOOGLE, verb))

def spinner(label):
    return '<span class="btn-label">%s</span><span class="spin" aria-hidden="true"></span>' % label

PAGES = {
 "login": dict(title="Sign in", lead_h="Welcome back", lead_p="Sign in to pick up where you left off.", body=f'''
<form class="auth-form" id="login-form" novalidate>
 <div class="alert" role="alert" hidden></div>
 {field("email", "Email address", "email", "email", 'inputmode="email" required maxlength="254" placeholder="you@example.com"')}
 {field("password", "Password", "password", "current-password", 'required maxlength="72"', password=True, aside='<a class="lbl-link" href="forgot-password.html">Forgot password?</a>')}
 <label class="check"><input type="checkbox" id="remember" checked><span class="box" aria-hidden="true"></span>Keep me signed in on this device</label>
 <button class="btn-main" type="submit">{spinner("Sign in")}</button>
 {google_block("Continue")}
</form>
<p class="switch">Don’t have an account? <a href="signup.html">Create one</a></p>'''),

 "signup": dict(title="Create an account", lead_h="Create your account", lead_p="It takes a minute. We only ask for what we need.", body=f'''
<form class="auth-form" id="signup-form" novalidate>
 <div class="alert" role="alert" hidden></div>
 {field("name", "Full name", "text", "name", 'required maxlength="80" placeholder="Alex Morgan"')}
 {field("email", "Email address", "email", "email", 'inputmode="email" required maxlength="254" placeholder="you@example.com"')}
 {field("password", "Password", "password", "new-password", 'required minlength="10" maxlength="72"', password=True, hint="At least 10 characters. A short phrase works well.")}
 <div class="meter" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
 <p class="meter-txt" id="meter-txt" aria-live="polite"></p>
 {field("confirm", "Confirm password", "password", "new-password", 'required maxlength="72"', password=True)}
 <button class="btn-main" type="submit">{spinner("Create account")}</button>
 {google_block("Sign up")}
 <p class="fine">By creating an account you agree to our <a href="terms.html">terms</a> and <a href="privacy.html">privacy policy</a>.</p>
</form>
<div class="done" id="signup-done" hidden tabindex="-1">
 <div class="done-ic" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 7l9 6 9-6M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/></svg></div>
 <h2>Check your inbox</h2>
 <p>If <strong data-email></strong> can be used for a new account, we’ve sent a link to confirm it. Open it to finish signing up.</p>
 <p class="muted">Nothing there after a few minutes? Check spam, or <a href="signup.html">try again</a>.</p>
</div>
<p class="switch">Already have an account? <a href="login.html">Sign in</a></p>'''),

 "forgot-password": dict(title="Reset your password", lead_h="Forgot your password?", lead_p="Enter the email you signed up with and we’ll send you a link to choose a new one.", body=f'''
<form class="auth-form" id="forgot-form" novalidate>
 <div class="alert" role="alert" hidden></div>
 {field("email", "Email address", "email", "email", 'inputmode="email" required maxlength="254" placeholder="you@example.com"')}
 <button class="btn-main" type="submit">{spinner("Send reset link")}</button>
</form>
<div class="done" id="forgot-done" hidden tabindex="-1">
 <div class="done-ic" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 7l9 6 9-6M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/></svg></div>
 <h2>Check your inbox</h2>
 <p>If there’s an account for <strong data-email></strong>, a reset link is on its way. It works once and expires after an hour.</p>
 <p class="muted">Wrong address? <a href="forgot-password.html">Try another one</a>.</p>
</div>
<p class="switch">Remembered it? <a href="login.html">Back to sign in</a></p>'''),

 "reset-password": dict(title="Choose a new password", lead_h="Choose a new password", lead_p="Pick something you haven’t used here before.", body=f'''
<p class="checking" id="reset-wait">Checking your reset link…</p>
<form class="auth-form" id="reset-form" novalidate hidden>
 <div class="alert" role="alert" hidden></div>
 {field("password", "New password", "password", "new-password", 'required minlength="10" maxlength="72"', password=True, hint="At least 10 characters. A short phrase works well.")}
 <div class="meter" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
 <p class="meter-txt" id="meter-txt" aria-live="polite"></p>
 {field("confirm", "Confirm new password", "password", "new-password", 'required maxlength="72"', password=True)}
 <button class="btn-main" type="submit">{spinner("Save new password")}</button>
</form>
<div class="done bad" id="reset-bad" hidden tabindex="-1">
 <h2>This link has expired</h2>
 <p>Reset links work once and only for an hour. Ask for a new one and use the newest email.</p>
 <p><a class="btn-main as-link" href="forgot-password.html">Send a new link</a></p>
</div>
<p class="switch"><a href="login.html">Back to sign in</a></p>'''),

 "account": dict(title="Your account", lead_h="Your account", lead_p="You’re signed in.", body='''
<p class="checking" id="acct-wait">Loading your account…</p>
<div class="acct" id="acct" hidden>
 <div class="alert ok" role="status" hidden></div>
 <dl class="acct-facts">
  <div><dt>Name</dt><dd data-name>—</dd></div>
  <div><dt>Email</dt><dd data-email>—</dd></div>
  <div><dt>Member since</dt><dd data-since>—</dd></div>
 </dl>
 <p class="muted">Accounts are new, so there isn’t anything else here yet. Search works the same whether you’re signed in or not.</p>
 <div class="acct-actions"><a class="btn-main as-link" href="./">Search companies</a><button type="button" class="btn-alt" id="signout">''' + spinner("Sign out") + '''</button></div>
</div>
<p class="switch"><a href="forgot-password.html">Change your password</a></p>'''),
}

TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<!-- Generated by tools/build_auth.py. Edit that file, not this one. -->
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://tqgikyodvusrsulkagxn.supabase.co; form-action 'self'; base-uri 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="robots" content="noindex">
<title>{title} – Has it been Breached?</title>
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="favicon.ico?v=2" sizes="48x48">
<link rel="icon" href="assets/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<link rel="preload" href="assets/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/auth.css?v={v}">
<script src="assets/vendor/supabase.js" defer></script>
<script src="assets/auth.js?v={v}" defer></script>
</head>
<body class="auth" data-page="{page}">
<div class="auth-shell">
 <main class="auth-main" id="main">
  <div class="auth-top">
   <a class="logo" href="./" aria-label="Has it been Breached? home"><i aria-hidden="true">?</i><span>Has it been Breached?</span></a>
   <a class="back" href="./"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg>Back to search</a>
  </div>
  <div class="auth-card">
   <h1>{lead_h}</h1>
   <p class="lead">{lead_p}</p>
   <div class="config-warn" hidden role="alert">Sign-in isn’t available right now. Please try again later.</div>
   {body}
  </div>
  <p class="auth-foot"><a href="privacy.html">Privacy</a><span aria-hidden="true">·</span><a href="terms.html">Terms</a><span aria-hidden="true">·</span><a href="contact.html">Help</a></p>
 </main>
 <aside class="auth-art" aria-label="About Has it been Breached?">
  <div class="art-copy">
   <p class="tagline">Know what happened.<br><em>Stay one step ahead.</em></p>
   <p class="art-sub">{count} companies on record, each breach linked to its source.</p>
  </div>
  <div class="art-stage">{art}</div>
 </aside>
</div>
</body>
</html>
'''

for page, m in PAGES.items():
    html = TEMPLATE.format(page=page, title=m["title"], lead_h=m["lead_h"], lead_p=m["lead_p"], body=m["body"].strip(),
                           art=ART, count=COUNT, v=V)
    (ROOT / (page + ".html")).write_text(html, encoding="utf-8")
    print("built", page + ".html")
