# Security exercise kits page. Executed by build_site.py after partners.py (uses site_page, OUT).
# The kits are sold through the PlainWarden Payhip store; this page describes them and links there.
import shutil as _sh
_sh.copy(os.path.join(HERE, 'assets', 'kit-ransomware-friday.jpg'), OUT + '/kit-ransomware-friday.jpg')
KIT_URL = 'https://payhip.com/b/4KtP8'
STORE_URL = 'https://payhip.com/PlainWarden'
kits_body = (
  '<h1>Security exercise kits</h1>'
  '<p class="lead">Ready-to-run tabletop exercises that help a small office find the gaps in its incident response before a real attacker does. No technical skills needed to run one.</p>'
  '<img class="shot" src="kit-ransomware-friday.jpg" alt="Cover of the Ransomware Friday tabletop exercise kit, showing two of its inject cards" width="1200" height="900" loading="lazy">'
  '<h2>Ransomware Friday</h2>'
  '<p>A 90-minute discussion exercise for offices of 5 to 50 people. Your team works through a ransomware attack that starts late on a Friday: odd file names, the ransom note, backups that aren\'t what everyone assumed, a threat to publish client data, and Monday morning with clients calling.</p>'
  '<p><a class="cta" href="' + KIT_URL + '">Get the kit</a></p>'
  '<h3>What\'s included</h3><ul>'
  '<li>Facilitator script with six timed modules, read-aloud text and discussion questions</li>'
  '<li>Nine print-and-cut inject cards that move the story forward</li>'
  '<li>Roles, a setup checklist and ground rules</li>'
  '<li>After-action report template</li>'
  '<li>Improvement plan tracker, started with the fixes this scenario most often uncovers</li></ul>'
  '<p class="muted">Editable Word file and printable PDFs (US Letter), delivered by download right after checkout.</p>'
  '<h3>Your team will find out</h3><ul>'
  '<li>Who makes decisions during an incident, and who backs them up</li>'
  '<li>Whether your backups actually work, and how long a full restore takes</li>'
  '<li>What your cyber insurance policy requires, and when the clock starts</li>'
  '<li>Who talks to clients, and what they say</li></ul>'
  '<h3>Licenses</h3>'
  '<div class="tw"><table><tr><th>License</th><th>For</th><th>Price</th></tr>'
  '<tr><td>Single organization</td><td>Running the exercise within your own organization</td><td>$39</td></tr>'
  '<tr><td>Multi-client</td><td>IT providers and consultants running it for any number of their clients</td><td>$149</td></tr></table></div>'
  '<p><a class="cta" href="' + KIT_URL + '">Get the kit</a><a class="cta sec" href="' + STORE_URL + '">See all kits</a></p>'
  '<p class="muted">Kits are sold and delivered through our store on Payhip. A tabletop exercise is an educational discussion, not legal advice, and running one does not by itself satisfy any law or regulation. Questions: <a href="mailto:support@plainwarden.com">support@plainwarden.com</a>.</p>'
  '<p>Run a tax or accounting practice? See how PlainWarden <a href="index.html">builds your Written Information Security Plan</a>.</p>'
)
_kcss = ('.cta{display:inline-block;background:#1D5C47;color:#fff!important;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:6px;margin:6px 10px 6px 0}'
         '.cta.sec{background:#fff;color:#1D5C47!important;border:1px solid #1D5C47}'
         '.shot{width:100%;height:auto;border-radius:6px;display:block;margin:12px 0 20px}'
         'table{border-collapse:collapse;width:100%;font-size:16px;margin:8px 0;background:#fff}td,th{border:1px solid #D5DAD6;padding:8px 10px;text-align:left}th{background:#EAF2EE}.tw{overflow-x:auto}')
site_page('kits.html', 'Tabletop exercise kits for small offices',
          'Ransomware Friday: a ready-to-run 90-minute tabletop exercise kit for offices of 5 to 50 people, with facilitator script, inject cards and after-action report.',
          kits_body, _kcss)
# The shared template adds a guides disclaimer paragraph; it doesn't belong on this page.
_kp = OUT + '/kits.html'
_ks = open(_kp).read()
_ks = re.sub(r'<p class="muted">General guidance for small tax and accounting firms.*?</p>\n', '', _ks, count=1, flags=re.S)
open(_kp, 'w').write(_ks)
# Point the tabletop how-to guide at the ready-made kit.
_tp = OUT + '/guides/tabletop.html'
_ts = open(_tp).read()
assert _ts.count('<p class="refs">') == 1
_ts = _ts.replace('<p class="refs">', '<p>Want a ready-made scenario? Our <a href="../kits.html">Ransomware Friday tabletop exercise kit</a> includes a facilitator script, printable inject cards and an after-action report.</p><p class="refs">', 1)
open(_tp, 'w').write(_ts)
