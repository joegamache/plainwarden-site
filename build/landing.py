# Ad landing page (/start). One job: get a visitor from a search ad to the questionnaire.
# Price up front, what they get, a look at the sample, one primary button. Kept out of search (noindex)
# so it doesn't compete with the learn articles. Executed by build_site.py after content.py (uses site_page).
_F = 'https://tally.so/r/bZZkz2'
start_body = (
  '<p class="kicker">For solo and small tax practices</p>'
  '<h1>Your written security plan, built from your answers</h1>'
  '<p class="lead">Answer about 20 minutes of plain-English questions. Get an editable Word plan, a PDF and a ranked list of what to fix first, by email within minutes. <b>$89</b>, no subscription required.</p>'
  '<p><a class="cta" href="' + _F + '?plan=plan">Build my plan, $89</a><a class="cta sec" href="sample-plan.html">See a sample plan first</a></p>'
  '<p class="muted">14-day money-back guarantee. We never ask for your clients\' information. Current PTINs expire December 31, 2026; renew for 2027 before you prepare returns in the new year.</p>'
  '<h2>What you get</h2><div class="grid">'
  '<div class="card"><h3>A plan that describes your office</h3><p>Built from your answers about your software, devices, storage, staff and vendors. It follows the structure of IRS Publication 5708.</p></div>'
  '<div class="card"><h3>Honest status</h3><p>What you reported as in place is marked that way. Gaps say so plainly, with a priority and a target date. Nothing is checked for you.</p></div>'
  '<div class="card"><h3>Ready to adopt</h3><p>Attachments for incident response, record retention, rules of behavior, staff acknowledgment, device inventory and a draft risk assessment.</p></div>'
  '</div>'
  '<h2>How it works</h2><ol>'
  '<li><b>Answer the questionnaire.</b> About 20 minutes. A computer is easier than a phone.</li>'
  '<li><b>Pay at the end.</b> You see the price before checkout: $89 for the plan, or $149 for Year One.</li>'
  '<li><b>Get your plan by email.</b> Word and PDF, usually within minutes. Review it, fix anything that\'s off, and adopt it.</li></ol>'
  '<h2>Plan or Year One?</h2><div class="tw"><table><tr><th></th><th>Plan</th><th>Year One</th></tr>'
  '<tr><td>Price</td><td>$89 one time</td><td>$149 first year, then $199/year</td></tr>'
  '<tr><td>Complete plan, Word and PDF</td><td>Yes</td><td>Yes</td></tr>'
  '<tr><td>Action plan with target dates</td><td>Yes</td><td>Yes, plus a tracker and due-date reminders</td></tr>'
  '<tr><td>Staff training with sign-off records</td><td>No</td><td>Yes</td></tr>'
  '<tr><td>Vendor tracker and plan updates</td><td>No</td><td>Yes</td></tr>'
  '</table></div>'
  '<p><a class="cta" href="' + _F + '?plan=plan">Build my plan, $89</a><a class="cta sec" href="' + _F + '?plan=yearone">Start with Year One</a></p>'
  '<h2>Common questions</h2>'
  '<p><b>Isn\'t the IRS sample free?</b> Yes. IRS Publication 5708 is a good free starting point if you have the time to fill it in. PlainWarden is for preparers who would rather answer questions than edit a long template.</p>'
  '<p><b>I work alone from home. Does this apply to me?</b> The FTC Safeguards Rule covers tax preparers regardless of size, and the questions adapt to how your office is set up.</p>'
  '<p><b>Does this make my firm compliant?</b> No document does that on its own. The plan records what you have in place and what to fix; you adopt it and follow it. It isn\'t legal advice.</p>'
  '<p class="muted">Questions: <a href="mailto:support@plainwarden.com">support@plainwarden.com</a></p>'
)
_scss = ('.kicker{font-size:14px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#1D5C47;margin:0 0 6px}'
         '.cta{display:inline-block;background:#1D5C47;color:#fff!important;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:6px;margin:6px 10px 6px 0}'
         '.cta.sec{background:#fff;color:#1D5C47!important;border:1px solid #1D5C47}'
         '.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:12px 0}'
         '.card{background:#fff;border:1px solid #D5DAD6;border-radius:6px;padding:4px 16px}.card h3{font-size:17px;margin:12px 0 4px}.card p{font-size:15px;margin:0 0 12px}'
         'table{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0;background:#fff}td,th{border:1px solid #D5DAD6;padding:8px 10px;text-align:left;vertical-align:top}th{background:#EAF2EE}.tw{overflow-x:auto}')
site_page('start.html', 'Written security plan for tax preparers, $89', 'Build a WISP for your tax practice from a 20-minute questionnaire: editable Word plan, PDF and ranked action list, $89.', start_body, _scss)
_sp = OUT + '/start.html'
_ss = open(_sp).read()
_ss = re.sub(r'<p class="muted">General guidance for small tax and accounting firms.*?</p>\n', '', _ss, count=1, flags=re.S)
_ss = _ss.replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', 1)
open(_sp, 'w').write(_ss)
