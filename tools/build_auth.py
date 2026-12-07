"""Builds the sign-in pages (login, signup, forgot-password, reset-password, account) from one template.

They are separate from the public site: their own stylesheet (assets/auth.css) and script (assets/auth.js),
no links from the existing pages, and not listed in the sitemap.
Run:  python3 tools/build_auth.py
"""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNT = len(json.loads((ROOT / "data" / "breaches.json").read_text(encoding="utf-8"))["companies"])
V = "1"  # bump to refresh cached auth.css / auth.js

# ---------- the illustration: an isometric records vault watched over by a shield ----------
S = 34                      # cube edge in px
C30, S30 = math.cos(math.pi / 6), 0.5
OX, OY = 300, 330           # origin of the iso grid on the 600x640 canvas

def pt(x, y, z):
    return (OX + (x - y) * C30 * S, OY + (x + y) * S30 * S - z * S)

def poly(points, fill, extra=""):
    d = " ".join("%.1f,%.1f" % pt(*p) for p in points)
    return '<polygon points="%s" fill="%s"%s/>' % (d, fill, extra)

def box(x, y, z, w, d, h, top, left, right, edge="#ffffff", edge_op=".22", cls=""):
    """An axis-aligned box from (x,y,z) of size w*d*h. Only the three visible faces are drawn."""
    t = [(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)]
    l = [(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)]
    r = [(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)]
    g = '<g%s>' % (' class="%s"' % cls if cls else "")
    g += poly(l, left) + poly(r, right) + poly(t, top)
    # a hairline on the top edges catches the light
    e = " ".join("%.1f,%.1f" % pt(*p) for p in [t[3], t[0], t[1]])
    g += '<polyline points="%s" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="1"/>' % (e, edge, edge_op)
    return g + "</g>"

def art():
    out = []
    out.append('''<svg class="art-svg" viewBox="0 0 600 640" role="img" aria-labelledby="art-t" focusable="false">
<title id="art-t">A stack of record blocks with one pink block lifted out, watched by a shield with eyes</title>
<defs>
 <radialGradient id="glow" cx="50%" cy="38%" r="55%"><stop offset="0" stop-color="#3D6BFF" stop-opacity=".55"/><stop offset=".55" stop-color="#2440B8" stop-opacity=".12"/><stop offset="1" stop-color="#0D1023" stop-opacity="0"/></radialGradient>
 <radialGradient id="pinkglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FF80B5" stop-opacity=".55"/><stop offset="1" stop-color="#FF80B5" stop-opacity="0"/></radialGradient>
 <linearGradient id="shield" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DCE5FF"/></linearGradient>
 <linearGradient id="shieldrim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7FA2FF"/><stop offset="1" stop-color="#105BFF"/></linearGradient>
 <linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FF80B5" stop-opacity=".0"/><stop offset="1" stop-color="#FF80B5" stop-opacity=".35"/></linearGradient>
 <pattern id="dots" width="22" height="12.7" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#8FA6FF" fill-opacity=".18"/></pattern>
</defs>
<rect width="600" height="640" fill="url(#dots)"/>
<ellipse cx="300" cy="250" rx="320" ry="260" fill="url(#glow)"/>''')
    # the floor slab
    out.append(box(-2.6, -2.6, -0.6, 5.2, 5.2, 0.6, "#1B2252", "#121637", "#0F1330", "#7FA2FF", ".35"))
    # the records: columns of data blocks, like a city of filed reports
    heights = {(0, 0): 5, (1, 0): 4, (2, 0): 3,
               (0, 1): 4, (1, 1): 3, (2, 1): 2,
               (0, 2): 3, (1, 2): 2, (2, 2): 1}
    lifted = (1, 0)  # this column's top block is the breach: lifted out and glowing pink
    pal = [("#DCE6FF", "#1F63FF", "#0B3BB0"), ("#CFDCFF", "#1A5CF5", "#0A37A6"), ("#E8EEFF", "#2468FF", "#0C3DB6")]
    cells = sorted(heights, key=lambda c: (c[0] + c[1], c[0]))
    for (cx, cy) in cells:
        h = heights[(cx, cy)]
        x, y = cx - 1.5 + 0.03, cy - 1.5 + 0.03
        top, left, right = pal[(cx * 3 + cy) % 3]
        if (cx, cy) == lifted:
            out.append(box(x, y, 0, 0.94, 0.94, h - 1, top, left, right))
            # dashed outline of the empty slot the pink block came from
            z = h - 1
            slot = [(x, y, z + 1), (x + .94, y, z + 1), (x + .94, y + .94, z + 1), (x, y + .94, z + 1)]
            out.append('<polygon class="slot" points="%s" fill="none" stroke="#FF80B5" stroke-width="1.4" stroke-dasharray="4 4"/>'
                       % " ".join("%.1f,%.1f" % pt(*p) for p in slot))
            # thin seams between the stacked blocks in this column
        else:
            out.append(box(x, y, 0, 0.94, 0.94, h, top, left, right))
        for k in range(1, h if (cx, cy) != lifted else h - 1):
            a, b = pt(x, y + .94, k), pt(x + .94, y + .94, k)
            c = pt(x + .94, y, k)
            out.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#0D1023" stroke-opacity=".28" stroke-width="1"/>' % (a + b + c))
    # the lifted pink block, floating with a soft beam beneath it
    x, y = lifted[0] - 1.5 + 0.03, lifted[1] - 1.5 + 0.03
    bx, by = pt(x + .42, y + .42, heights[lifted])
    out.append('<polygon class="beam" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="url(#beam)"/>'
               % (bx - 26, by - 4, bx + 26, by - 4, bx + 12, by - 120, bx - 12, by - 120))
    out.append('<g class="float-pink"><ellipse cx="%.1f" cy="%.1f" rx="70" ry="70" fill="url(#pinkglow)"/>' % (bx, by - 150))
    out.append(box(x, y, heights[lifted] + 3.3, 0.94, 0.94, 1, "#FFE8F1", "#FF80B5", "#E35A95", "#ffffff", ".6"))
    out.append("</g>")
    # a floating record card, tied to the pink block
    out.append('''<g class="float-card">
 <path d="M%.1f %.1fC %.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="#FF80B5" stroke-opacity=".55" stroke-width="1.2" stroke-dasharray="3 5"/>
 <rect x="392" y="58" width="168" height="74" rx="14" fill="#FFFFFF" fill-opacity=".07" stroke="#FFFFFF" stroke-opacity=".18"/>
 <circle cx="412" cy="80" r="5" fill="#FF80B5"/>
 <rect x="424" y="76" width="70" height="8" rx="4" fill="#FFFFFF" fill-opacity=".8"/>
 <rect x="408" y="96" width="132" height="6" rx="3" fill="#FFFFFF" fill-opacity=".28"/>
 <rect x="408" y="110" width="96" height="6" rx="3" fill="#FFFFFF" fill-opacity=".28"/>
</g>''' % (bx + 26, by - 168, bx + 80, by - 190, 360, 120, 392, 100))
    # small drifting cubes and rings for depth
    for (gx, gy, s, cls, col) in [(120, 120, .45, "drift a", ("#C9D8FF", "#2A6BFF", "#0D44C4")),
                                  (510, 300, .35, "drift b", ("#E3ECFF", "#105BFF", "#0B3BB0")),
                                  (80, 360, .3, "drift c", ("#FFE8F1", "#FF80B5", "#E35A95"))]:
        out.append('<g transform="translate(%d %d) scale(%.2f) translate(-300 -330)"><g class="%s">%s</g></g>'
                   % (gx, gy, s, cls, box(0, 0, 0, 1, 1, 1, *col)))
    out.append('<circle class="drift b" cx="470" cy="190" r="9" fill="none" stroke="#8FA6FF" stroke-opacity=".5" stroke-width="1.5"/>')
    out.append('<circle class="drift a" cx="150" cy="250" r="5" fill="#FF80B5" fill-opacity=".8"/>')
    # the mascot: a shield on watch, eyes on the lifted block (they follow the pointer when allowed)
    out.append('''<g class="mascot" transform="translate(120 360)">
 <ellipse cx="62" cy="214" rx="64" ry="12" fill="#05071A" fill-opacity=".55"/>
 <path d="M62 6 C 92 22 112 24 124 26 C 124 110 108 170 62 202 C 16 170 0 110 0 26 C 12 24 32 22 62 6 Z" fill="url(#shieldrim)"/>
 <path d="M62 18 C 88 31 104 34 113 35 C 112 108 98 160 62 188 C 26 160 12 108 11 35 C 20 34 36 31 62 18 Z" fill="url(#shield)"/>
 <path d="M24 44 C 34 42 46 38 58 31" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-opacity=".9"/>
 <g class="eyes">
  <ellipse cx="42" cy="92" rx="15" ry="18" fill="#FFFFFF" stroke="#14172B" stroke-opacity=".12"/>
  <ellipse cx="82" cy="92" rx="15" ry="18" fill="#FFFFFF" stroke="#14172B" stroke-opacity=".12"/>
  <g class="pupils"><circle cx="47" cy="86" r="7.5" fill="#14172B"/><circle cx="87" cy="86" r="7.5" fill="#14172B"/>
  <circle cx="49.5" cy="83.5" r="2.2" fill="#FFFFFF"/><circle cx="89.5" cy="83.5" r="2.2" fill="#FFFFFF"/></g>
 </g>
 <path d="M48 132 Q 62 142 76 132" fill="none" stroke="#14172B" stroke-width="4" stroke-linecap="round"/>
 <circle cx="104" cy="16" r="11" fill="#FF80B5" stroke="#0D1023" stroke-width="3"/>
</g>''')
    out.append("</svg>")
    return "\n".join(out)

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
<meta name="theme-color" content="#F7F7F9">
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
  <div class="art-stage">{art}</div>
  <div class="art-copy">
   <p class="tagline">Know what happened.<br><em>Stay one step ahead.</em></p>
   <p class="art-sub">{count} companies on record, each breach linked to its source.</p>
  </div>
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
