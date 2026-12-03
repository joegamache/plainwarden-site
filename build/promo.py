# Promotes the free security check (/security-check) where readers who aren't ready to buy yet land:
# a slim bar at the top of the homepage, guides and /learn/ articles, plus a short box partway through
# each /learn/ article. Not on /start (the ad landing page), legal pages, checkout or the portal.
# Links carry ?from=<placement>; the check form sends it along so requests show which placement works.
# Executed by build_site.py after seo.py (uses OUT).
def _promo_bar(prefix, place):
    return ('<div class="pw-promo" style="background:#1D5C47;color:#fff;font-family:\'Public Sans\',system-ui,-apple-system,\'Segoe UI\',sans-serif;'
            'font-size:15px;line-height:1.4;text-align:center;padding:9px 16px">'
            '<a href="' + prefix + 'security-check.html?from=' + place + '" style="color:#fff;text-decoration:none">'
            '<b>New:</b> free email and website security check for tax firms. '
            '<span style="text-decoration:underline;text-underline-offset:3px;white-space:nowrap">Run it free &rarr;</span></a></div>')
_PROMO_BOX = ('<aside class="pw-check-box" style="background:#fff;border:1px solid #D5DAD6;border-left:4px solid #1D5C47;border-radius:6px;padding:14px 18px;margin:24px 0">'
              '<p style="margin:0 0 6px;font-weight:700">Could someone send fake invoices from your firm\'s email?</p>'
              '<p style="margin:0 0 10px;font-size:15px">Our free security check looks at your email spoofing protection and website encryption from the outside, and emails you plain-English fixes in a few minutes.</p>'
              '<a href="../security-check.html?from=article" style="display:inline-block;background:#1D5C47;color:#fff;text-decoration:none;font-weight:700;padding:9px 16px;border-radius:6px">Run the free check</a></aside>')
def _promo(path, prefix, place, box=False):
    s = open(path).read()
    if 'pw-promo' in s or '<body>' not in s:
        return
    s = s.replace('<body>', '<body>\n' + _promo_bar(prefix, place), 1)
    if box:
        heads = [m.start() for m in re.finditer(r'<h2[ >]', s)]
        if len(heads) >= 3:
            s = s[:heads[2]] + _PROMO_BOX + '\n' + s[heads[2]:]
    open(path, 'w').write(s)
_promo(OUT + '/index.html', '', 'home-bar')
for _f in sorted(os.listdir(OUT + '/guides')):
    if _f.endswith('.html'): _promo(OUT + '/guides/' + _f, '../', 'guides-bar')
for _f in sorted(os.listdir(OUT + '/learn')):
    if _f.endswith('.html'): _promo(OUT + '/learn/' + _f, '../', 'learn-bar', box=(_f != 'index.html'))
