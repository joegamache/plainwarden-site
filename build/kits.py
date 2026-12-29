# Security kits: a hub page plus one keyword-focused page per product.
# Executed by build_site.py after partners.py (uses site_page, OUT, HERE, re, os, _h).
# The kits are sold and delivered through the PlainWarden Payhip store; these pages describe them and link there.
# Claim rules: never "compliant", "certified" or "guaranteed"; no founder name.
import shutil as _sh
for _img in ('kit-ransomware-friday', 'kit-vendor-questionnaire', 'kit-real-estate-policies', 'kit-awareness-posters'):
    _sh.copy(os.path.join(HERE, 'assets', _img + '.jpg'), OUT + '/' + _img + '.jpg')
STORE_URL = 'https://payhip.com/PlainWarden'

def _faq(items):
    return '<h2>Questions</h2><dl class="faq">' + ''.join('<dt>%s</dt><dd>%s</dd>' % (q, a) for q, a in items) + '</dl>'

def _lic(rows):
    return ('<div class="tw"><table><tr><th>License</th><th>For</th><th>Price</th></tr>' +
            ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '</table></div>')

def _cta(url, label='Get the kit'):
    return '<p><a class="cta" href="%s">%s</a><a class="cta sec" href="kits.html">See all kits</a></p>' % (url, label)

def _others(skip):
    items = [('ransomware-tabletop-exercise.html', 'Ransomware tabletop exercise kit', 'A 90-minute incident exercise for your team'),
             ('vendor-security-questionnaire.html', 'Vendor security questionnaire kit', 'Check the vendors that hold your clients\' data'),
             ('real-estate-cybersecurity-policy.html', 'Real estate brokerage security policies', 'Wire fraud, acceptable use and incident response'),
             ('security-awareness-posters.html', 'Monthly security awareness posters', 'A poster, one-pager and email every month')]
    return ('<div class="box"><h2 style="margin-top:12px">More security kits</h2><ul>' +
            ''.join('<li><a href="%s"><b>%s</b></a><br><span class="muted">%s</span></li>' % i for i in items if i[0] != skip) + '</ul></div>')

_NOTE = ('<p class="muted">Kits are sold and delivered through our store on Payhip; you get the files by download right after checkout. '
         'They are educational templates written by cybersecurity practitioners, not legal advice, and using them does not by itself satisfy any law, regulation or contract. '
         'Questions: <a href="mailto:support@plainwarden.com">support@plainwarden.com</a>.</p>')

_kcss = ('.cta{display:inline-block;background:#1D5C47;color:#fff!important;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:6px;margin:6px 10px 6px 0}'
         '.cta.sec{background:#fff;color:#1D5C47!important;border:1px solid #1D5C47}'
         '.shot{width:100%;height:auto;border-radius:6px;display:block;margin:12px 0 20px}'
         'table{border-collapse:collapse;width:100%;font-size:16px;margin:8px 0;background:#fff}td,th{border:1px solid #D5DAD6;padding:8px 10px;text-align:left}th{background:#EAF2EE}.tw{overflow-x:auto}'
         '.faq dt{font-weight:700;margin-top:16px}.faq dd{margin:4px 0 0}'
         '.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px;margin:18px 0}'
         '.card{background:#fff;border:1px solid #D5DAD6;border-radius:6px;padding:0 0 14px;overflow:hidden}.card img{width:100%;height:auto;display:block}'
         '.card h2{font-size:19px;margin:14px 16px 4px}.card p{margin:6px 16px}.card a.more{font-weight:700}')

# Structured data for each page, read by seo.py: Product with offers, plus FAQPage from the <dl class="faq">.
KIT_LD = {}
KIT_PAGES = []

def _kit_page(fname, title, desc, body, name, img, url, offer):
    site_page(fname, title, desc, body + _NOTE, _kcss)
    KIT_PAGES.append(fname[:-5])
    KIT_LD[fname] = {'name': name, 'description': desc, 'image': img, 'url': url, 'offers': offer}

def _agg(lo, hi, url):
    return {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': lo, 'highPrice': hi, 'offerCount': 2,
            'availability': 'https://schema.org/InStock', 'url': url}

# ---------- Ransomware tabletop exercise ----------
RF = 'https://payhip.com/b/4KtP8'
_kit_page('ransomware-tabletop-exercise.html', 'Ransomware Tabletop Exercise Template for Small Businesses',
  'Ransomware tabletop exercise template with an example scenario for offices of 5 to 50: facilitator script, inject cards, after-action report. From $39.',
  '<h1>Ransomware tabletop exercise template for small businesses</h1>'
  '<p class="lead">Ransomware Friday is a ready-to-run ransomware tabletop exercise template for offices of 5 to 50 people: a complete example scenario, a 90-minute facilitator script and printable inject cards. Your team talks through a realistic attack and finds the gaps in your response while it is still a drill. No technical skills needed to run it.</p>'
  '<img class="shot" src="kit-ransomware-friday.jpg" alt="Cover of the Ransomware Friday tabletop exercise kit, showing two of its inject cards" width="1200" height="900">'
  + _cta(RF) +
  '<h2>What is a ransomware tabletop exercise?</h2>'
  '<p>A tabletop exercise is a guided discussion. A facilitator presents a security incident one development at a time, and the people who would really handle it say what they would do next. Nobody touches a keyboard. The point is to discover, in a calm room, the questions nobody has answered yet: who decides whether to shut systems down, where the backups really are, who calls the insurer, and what you tell clients.</p>'
  '<p>Large companies hire consultants to run these. Small offices rarely do, which is why we built a kit an office manager or owner can run alone.</p>'
  '<p>New to tabletop exercises? Our free guide shows how to <a href="guides/tabletop.html">walk through your breach checklist</a> with your own plan. The kit adds a ready-made scenario and the materials to run it.</p>'
  '<h2>The example scenario: ransomware late on a Friday</h2>'
  '<p>It starts late on a Friday: files with odd names on the shared drive, then a ransom note. As the exercise moves on, your team learns the backups aren\'t what everyone assumed, the attackers threaten to publish client data, and Monday morning arrives with clients calling. Nine inject cards move the story forward, so the facilitator never has to improvise.</p>'
  '<h2>What\'s included</h2><ul>'
  '<li>Facilitator script with six timed modules, read-aloud text and discussion questions</li>'
  '<li>Nine print-and-cut inject cards</li>'
  '<li>Roles, a setup checklist and ground rules</li>'
  '<li>After-action report template</li>'
  '<li>Improvement plan tracker, started with the fixes this scenario most often uncovers</li></ul>'
  '<p class="muted">Editable Word file and printable PDFs (US Letter).</p>'
  '<h2>How to run it</h2><ol>'
  '<li>Book 90 minutes with the people who would handle a real incident: the owner, the office manager, whoever manages IT (in-house or your IT provider) and one or two staff.</li>'
  '<li>Print the script and cut the inject cards. Read the setup checklist the day before.</li>'
  '<li>Run the six modules, reading each card aloud and working through its questions.</li>'
  '<li>Fill in the after-action report while it is fresh, and assign owners and dates in the improvement tracker.</li></ol>'
  '<h2>Your team will find out</h2><ul>'
  '<li>Who makes decisions during an incident, and who backs them up</li>'
  '<li>Whether your backups actually work, and how long a full restore takes</li>'
  '<li>What your cyber insurance policy requires, and when the clock starts</li>'
  '<li>Who talks to clients, and what they say</li></ul>'
  '<h2>Licenses</h2>' + _lic([('Single organization', 'Running the exercise within your own organization', '$39'),
                              ('Multi-client', 'IT providers and consultants running it for any number of their clients', '$149')]) +
  _cta(RF) +
  _faq([('Do we need an IT person to run it?', 'No. The script tells the facilitator what to read and what to ask. It helps to have whoever manages your IT in the room as a participant.'),
        ('How long does it take?', 'About 90 minutes, plus 15 minutes of setup and 30 minutes afterward to finish the after-action report.'),
        ('How often should we run a tabletop exercise?', 'Once a year is a good rhythm for a small office, and again after a big change such as a new IT provider or new core software.'),
        ('Can an MSP or consultant use it with clients?', 'Yes, with the multi-client license. It covers running the exercise for any number of your clients.'),
        ('What format are the files?', 'An editable Word file plus printable PDFs, sized for US Letter.')]) +
  _others('ransomware-tabletop-exercise.html'),
  'Ransomware Friday — Tabletop Exercise Kit for Small Offices', 'kit-ransomware-friday.jpg', RF, _agg('39.00', '149.00', RF))

# ---------- Vendor security questionnaire ----------
VQ = 'https://payhip.com/b/K3Xy2'
_kit_page('vendor-security-questionnaire.html', 'Vendor Security Questionnaire Template with Scoring Sheet',
  'Vendor security questionnaire template: 25 plain-English questions to send vendors, an Excel scoring sheet, a tracker and a tiering guide. From $49.',
  '<h1>Vendor security questionnaire template for small businesses</h1>'
  '<p class="lead">A ready-to-use vendor security questionnaire template: 25 plain-English security questions to send to the vendors that hold your clients\' data, and an Excel sheet that scores their answers. Plan on about an hour per vendor. Written for offices of 5 to 100 people with no security staff.</p>'
  '<img class="shot" src="kit-vendor-questionnaire.jpg" alt="Cover of the Vendor Security Questionnaire Kit" width="1200" height="900">'
  + _cta(VQ) +
  '<h2>Why small offices need one</h2>'
  '<p>Your practice software, cloud storage, payroll service and IT provider all hold or can reach client information. If one of them is breached, your clients still expect answers from you. Most vendor questionnaires online are built for enterprise risk teams, run to hundreds of questions, and go unanswered by small vendors. This one is short enough that vendors fill it in, and the scoring tells you what the answers mean.</p>'
  '<h2>What the questionnaire asks vendors</h2>'
  '<p>The 25 questions are grouped in six sections, with the critical ones marked:</p><ol>'
  '<li>The vendor\'s security program</li>'
  '<li>Access to your data</li>'
  '<li>How your data is protected</li>'
  '<li>Subcontractors</li>'
  '<li>Systems and staff</li>'
  '<li>Incidents</li></ol>'
  '<p>Want the steps around the questionnaire, such as what to check before you sign up and what the contract should say? See our free guide on <a href="guides/vendor-security.html">how to check a vendor\'s security</a>.</p>'
  '<h2>What\'s included</h2><ul>'
  '<li><b>Vendor tiering guide:</b> decide which vendors need the full questionnaire and which need none</li>'
  '<li><b>Questionnaire (Word):</b> 25 plain-English questions in 6 sections, ready to send. Critical questions are marked.</li>'
  '<li><b>Scoring sheet and tracker (Excel):</b> score up to 15 vendors, flag critical gaps automatically, and track each vendor\'s status and next review date</li>'
  '<li><b>Scoring guide:</b> turn answers into a decision: approve, approve with conditions, or look elsewhere</li>'
  '<li><b>Cover email template</b> to send with the questionnaire</li>'
  '<li><b>Answering a client\'s questionnaire:</b> what to do when a bigger client sends you one</li></ul>'
  '<h2>How it works</h2><ol>'
  '<li>List your vendors in the tracker and give each a tier. Most small offices have 3 to 8 critical vendors.</li>'
  '<li>Send the questionnaire, with the cover email, to every Tier 1 and Tier 2 vendor. It takes a vendor about 30 minutes.</li>'
  '<li>Enter the answers in the scoring sheet. It weights critical questions, counts red flags and suggests a decision.</li>'
  '<li>Record the decision and the next review date: every year for Tier 1, every two years for Tier 2.</li></ol>'
  '<h2>What about Microsoft, Google and Intuit?</h2>'
  '<p>Large providers won\'t fill in your form. The guide shows how to use their published security documents instead, and how to note what you found in the tracker.</p>'
  '<h2>Licenses</h2>' + _lic([('Single organization', 'Assessing your own organization\'s vendors', '$49'),
                              ('Multi-client', 'IT providers and consultants using it for any number of their clients', '$149')]) +
  _cta(VQ) +
  _faq([('What does a vendor security questionnaire cover?', 'This one covers six areas: your vendor\'s security program, access to your data, how your data is protected, subcontractors, systems and staff, and incidents.'),
        ('Which vendors should get it?', 'Any vendor that stores or can reach client or employee personal or financial data, or that you can\'t operate without. Low-risk vendors such as office supply companies need none.'),
        ('What if a vendor doesn\'t answer?', 'Send one reminder after your deadline. If there is still no answer, mark the vendor as no response in the tracker: that tells you something about how they would respond in an incident. Critical questions left blank count as red flags in the scoring sheet.'),
        ('Does it work in Google Sheets?', 'The scoring sheet is built for Excel and uses standard formulas, so it also opens in Google Sheets and LibreOffice.'),
        ('How often should vendors be reassessed?', 'Every year for critical vendors and every two years for important ones. The tracker calculates the next review date for you.')]) +
  _others('vendor-security-questionnaire.html'),
  'Vendor Security Questionnaire Kit for Small Offices', 'kit-vendor-questionnaire.jpg', VQ, _agg('49.00', '149.00', VQ))

# ---------- Real estate brokerage policies ----------
RE_ = 'https://payhip.com/b/g2qDE'
_kit_page('real-estate-cybersecurity-policy.html', 'Real Estate Brokerage Cybersecurity and Wire Fraud Policy Templates',
  'Editable security policies for real estate brokerages of 1 to 50 agents: wire fraud prevention policy and client notice, acceptable use, incident response, onboarding checklist. From $79.',
  '<h1>Real estate brokerage cybersecurity and wire fraud policy templates</h1>'
  '<p class="lead">A starter set of written security policies for brokerages of 1 to 50 agents and staff, built around the risk that costs brokerages and their clients the most: wire fraud at closing.</p>'
  '<img class="shot" src="kit-real-estate-policies.jpg" alt="Cover of the Real Estate Brokerage Security Policy Kit" width="1200" height="900">'
  + _cta(RE_) +
  '<h2>Why brokerages need written policies</h2>'
  '<p>Real estate closings move large sums by wire on predictable dates, and the details of each deal pass through many inboxes. Criminals break into or spoof one of those email accounts and send new wiring instructions. Written policies give every agent the same rules, show clients you take their money seriously, and give you a plan for the day something goes wrong. Your errors and omissions or cyber insurer may also ask whether you have them.</p>'
  '<h2>What\'s included</h2><ul>'
  '<li><b>Wire fraud prevention policy</b>, with a client warning notice to send at the start of every transaction</li>'
  '<li><b>Acceptable use policy:</b> the basic rules for devices, passwords, email and client data, written to cover independent-contractor agents</li>'
  '<li><b>Incident response plan</b>, with a step-by-step wire fraud playbook</li>'
  '<li><b>Onboarding and offboarding checklist</b> for agents joining and leaving</li>'
  '<li><b>Vendor list</b> for every service that holds client or transaction data</li>'
  '<li><b>Acknowledgment form</b> so you have a signed record from each person</li></ul>'
  '<p class="muted">Editable Word file plus PDF. Replace the [bracketed] items with your brokerage\'s details.</p>'
  '<h2>How to adopt them</h2><ol>'
  '<li>Fill in your brokerage\'s details and delete anything that doesn\'t fit how you work.</li>'
  '<li>Have your attorney, and your E&amp;O or cyber insurer, review them against your state\'s laws and your contracts. License law, breach notice rules and contractor rules differ by state.</li>'
  '<li>Adopt them with a date and the broker\'s signature.</li>'
  '<li>Walk agents and staff through them and collect a signed acknowledgment from each person.</li>'
  '<li>Review them once a year, and after any incident or change of systems.</li></ol>'
  '<h2>Licenses</h2>' + _lic([('Single brokerage', 'Adopting the policies at your own brokerage', '$79'),
                              ('Multi-client', 'Consultants and IT providers adapting them for any number of client brokerages', '$199')]) +
  _cta(RE_) +
  _faq([('Do the policies cover independent contractor agents?', 'Yes. They apply to every licensed agent, team member, assistant and staff member, whether an employee or an independent contractor, and to any device used for brokerage business.'),
        ('What should an agent do if a client gets suspicious wiring instructions?', 'The wire fraud playbook walks through it step by step: stop, verify by phone using a number already on file, contact the bank and title or escrow company immediately, and report to the FBI\'s IC3. The faster the bank is called, the better the chance of recovering funds.'),
        ('Are these a substitute for legal advice?', 'No. They are templates. Have your attorney review them for your state before you adopt them.'),
        ('How big a brokerage are they for?', 'Brokerages of 1 to 50 agents and staff, and the people who run their operations.'),
        ('What format are the files?', 'An editable Word file and a PDF.')]) +
  _others('real-estate-cybersecurity-policy.html'),
  'Real Estate Brokerage Security Policy Kit', 'kit-real-estate-policies.jpg', RE_, _agg('79.00', '199.00', RE_))

# ---------- Monthly awareness posters ----------
AW = 'https://payhip.com/b/f3d4r'
_kit_page('security-awareness-posters.html', 'Monthly Security Awareness Posters for Small Offices',
  'A new security awareness pack every month: printable poster, breakroom one-pager and a ready-to-send staff email. Plain English for small offices. $15 a month or $150 a year.',
  '<h1>Monthly security awareness posters for small offices</h1>'
  '<p class="lead">Security Tip of the Month gives you one short, practical security habit each month, ready to print and send. It takes about five minutes a month to keep your team thinking about security.</p>'
  '<img class="shot" src="kit-awareness-posters.jpg" alt="Cover of the Security Tip of the Month awareness pack subscription" width="1200" height="900">'
  + _cta(AW, 'Subscribe') +
  '<h2>What you get each month</h2><ul>'
  '<li><b>Poster</b> (PDF): one tip, three quick checks, and what to do if something goes wrong</li>'
  '<li><b>Breakroom one-pager</b> (PDF): a little more depth for people who want it</li>'
  '<li><b>Staff email</b> (Word): a short newsletter you can paste into an email to your team</li></ul>'
  '<h2>Upcoming topics</h2><div class="tw"><table><tr><th>Month</th><th>Topic</th></tr>'
  '<tr><td>January 2027</td><td>Pause before you click: spotting phishing emails</td></tr>'
  '<tr><td>February 2027</td><td>Turn on the second lock: two-step sign-in</td></tr>'
  '<tr><td>March 2027</td><td>Verify before you pay: payment and invoice fraud</td></tr>'
  '<tr><td>April 2027</td><td>Hang up and call back: phone and text scams</td></tr></table></div>'
  '<h2>Why monthly works better than a yearly training</h2>'
  '<p>A once-a-year training is forgotten within weeks. A small reminder in the breakroom and the inbox every month keeps the most common scams in front of people, and it shows clients, insurers and auditors that security awareness is an ongoing part of how you work.</p>'
  '<h2>Plans</h2><div class="tw"><table><tr><th>Plan</th><th>Price</th></tr>'
  '<tr><td>Monthly</td><td>$15 a month</td></tr><tr><td>Yearly</td><td>$150 a year (two months free)</td></tr></table></div>'
  + _cta(AW, 'Subscribe') +
  _faq([('How do I get each month\'s pack?', 'Each pack is posted to your members area on the first of the month, ready to download.'),
        ('Can I put our logo on them?', 'The staff email is an editable Word file, so you can add your logo and sign it from the owner or office manager. The poster and one-pager are print-ready PDFs.'),
        ('Can I cancel?', 'Yes, at any time from your account. You keep the packs you have already downloaded.'),
        ('Who is it for?', 'Small offices without a security team: professional practices, small businesses, and the IT providers who support them.')]) +
  _others('security-awareness-posters.html'),
  'Security Tip of the Month: Awareness Pack Subscription', 'kit-awareness-posters.jpg', AW,
  {'@type': 'Offer', 'price': '15.00', 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock', 'url': AW,
   'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': '15.00', 'priceCurrency': 'USD',
                          'referenceQuantity': {'@type': 'QuantitativeValue', 'value': 1, 'unitCode': 'MON'}}})

# ---------- Hub ----------
def _card(href, img, alt, name, line, price):
    return ('<div class="card"><a href="%s"><img src="%s" alt="%s" width="1200" height="900" loading="lazy"></a>'
            '<h2><a href="%s">%s</a></h2><p>%s</p><p class="muted">%s</p><p><a class="more" href="%s">Learn more &rarr;</a></p></div>') % (href, img, alt, href, name, line, price, href)
hub = ('<h1>Security kits for small offices</h1>'
  '<p class="lead">Practical, ready-to-use security tools for small offices without a security team, written in plain English by cybersecurity practitioners. Download, fill in your details and put them to work the same day.</p>'
  '<div class="grid">' +
  _card('ransomware-tabletop-exercise.html', 'kit-ransomware-friday.jpg', 'Ransomware Friday tabletop exercise kit cover', 'Ransomware tabletop exercise', 'A 90-minute incident exercise your office can run without an IT person.', 'From $39') +
  _card('vendor-security-questionnaire.html', 'kit-vendor-questionnaire.jpg', 'Vendor Security Questionnaire Kit cover', 'Vendor security questionnaire', '25 questions, Excel scoring with red flags, and a vendor tracker.', 'From $49') +
  _card('real-estate-cybersecurity-policy.html', 'kit-real-estate-policies.jpg', 'Real Estate Brokerage Security Policy Kit cover', 'Real estate brokerage security policies', 'Wire fraud prevention, acceptable use and incident response policies.', 'From $79') +
  _card('security-awareness-posters.html', 'kit-awareness-posters.jpg', 'Security Tip of the Month subscription cover', 'Monthly security awareness posters', 'A poster, breakroom one-pager and staff email every month.', '$15 a month') +
  '</div>'
  '<h2>For IT providers and consultants</h2>'
  '<p>The tabletop exercise, vendor questionnaire and real estate policy kits each come with a multi-client license, so you can use them with any number of your clients. See our <a href="partners.html">partner program</a>.</p>'
  '<p><a class="cta sec" href="' + STORE_URL + '">Visit the store</a></p>'
  '<p>Run a tax or accounting practice? See how PlainWarden <a href="index.html">builds your Written Information Security Plan</a>.</p>' + _NOTE)
site_page('kits.html', 'Security Kits for Small Offices',
          'Ready-to-use security kits for small offices: ransomware tabletop exercise, vendor security questionnaire, real estate brokerage policies and monthly awareness posters.',
          hub, _kcss)

# The shared template adds a guides disclaimer paragraph; it doesn't belong on these pages.
for _f in ['kits'] + KIT_PAGES:
    _kp = OUT + '/' + _f + '.html'
    _ks = open(_kp).read()
    _ks = re.sub(r'<p class="muted">General guidance for small tax and accounting firms.*?</p>\n', '', _ks, count=1, flags=re.S)
    open(_kp, 'w').write(_ks)

# Contextual links from existing guides and articles to the matching kit.
def _link_before_refs(path, html_):
    _ts = open(path).read()
    assert _ts.count('<p class="refs">') == 1, path
    open(path, 'w').write(_ts.replace('<p class="refs">', html_ + '<p class="refs">', 1))
_link_before_refs(OUT + '/guides/tabletop.html', '<p>Want a ready-made scenario? Our <a href="../ransomware-tabletop-exercise.html">ransomware tabletop exercise kit</a> includes a facilitator script, printable inject cards and an after-action report.</p>')
_link_before_refs(OUT + '/guides/vendor-security.html', '<p>Want the questions ready to send? Our <a href="../vendor-security-questionnaire.html">vendor security questionnaire kit</a> includes 25 plain-English questions, an Excel scoring sheet and a vendor tracker.</p>')
_link_before_refs(OUT + '/learn/tax-practice-data-breach-first-48-hours.html', '<p>Practice your response before you need it: our <a href="../ransomware-tabletop-exercise.html">ransomware tabletop exercise kit</a> walks your team through an attack in 90 minutes.</p>')
