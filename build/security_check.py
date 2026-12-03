# Free external security check (/security-check). Lead magnet for the plan: a firm enters its website and email,
# n8n runs a passive outside-in check (public DNS, certificate logs, a normal homepage visit) and emails a private
# 30-day results link. The form posts to /security-check/run, which netlify.toml proxies to the n8n workflow
# "PlainWarden — Free Security Check". Executed by build_site.py after content.py (uses site_page, OUT).
_SF = 'https://tally.so/r/bZZkz2'
check_body = (
  '<p class="kicker">Free for tax and accounting firms</p>'
  '<h1>Free email and website security check</h1>'
  '<p class="lead">See what anyone on the internet can learn about your firm\'s email and website security. '
  'Enter your website and we\'ll email you the results in a few minutes, with plain-English fixes your IT provider can make.</p>'
  '<form id="pw-check" class="checkform" novalidate>'
  '<label for="pwc-domain">Your firm\'s website</label>'
  '<input id="pwc-domain" name="domain" type="text" inputmode="url" placeholder="yourfirm.com" autocomplete="url" required maxlength="253">'
  '<label for="pwc-email">Your work email</label>'
  '<input id="pwc-email" name="email" type="email" placeholder="you@yourfirm.com" autocomplete="email" required maxlength="254">'
  '<input name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">'
  '<label class="confirm"><input name="confirm" type="checkbox" required> '
  '<span>This is my firm\'s website, or I\'m authorized to request this check for it.</span></label>'
  '<button type="submit">Run my free check</button>'
  '<p id="pwc-msg" class="msg" role="status" aria-live="polite"></p>'
  '</form>'
  '<p class="muted">We use your email only to send your results. The results link is private and expires after 30 days.</p>'
  '<h2>What we check</h2><div class="grid">'
  '<div class="card"><h3>Email spoofing protection</h3><p>Whether your SPF, DKIM and DMARC records stop criminals from sending fake invoices and payment requests that look like they come from you.</p></div>'
  '<div class="card"><h3>Website encryption</h3><p>Whether your site uses HTTPS everywhere, when your certificate expires, and whether basic browser protections are switched on.</p></div>'
  '<div class="card"><h3>Public footprint</h3><p>Old or unsupported web server software your site announces, and remote-access or admin system names listed in public certificate records.</p></div>'
  '</div>'
  '<h2>What we don\'t do</h2>'
  '<p>We only look at information anyone on the internet can already see: public DNS records, public certificate logs, and an ordinary visit to your homepage. '
  'We don\'t scan your network, try to log in, or test for vulnerabilities, and we don\'t need access to any of your systems.</p>'
  '<h2>What you get</h2><ol>'
  '<li><b>A summary by email</b> with the number of issues found and how many are high priority.</li>'
  '<li><b>A private results page</b> with an example finding in full: what we saw, why it matters and how to fix it. Anything critical is always shown in full.</li>'
  '<li><b>Fixes your IT provider can act on.</b> Most are configuration changes that take under an hour.</li></ol>'
  '<h2>Why it matters for your security plan</h2>'
  '<p>The FTC Safeguards Rule expects tax preparers to keep a written information security plan and to monitor their safeguards. '
  'Email spoofing and unpatched websites are common ways criminals target small firms and their clients. '
  'The findings from this check belong in your plan\'s action list.</p>'
  '<p><a class="cta sec" href="' + _SF + '?plan=yearone">Build your security plan</a><a class="cta sec" href="sample-plan.html">See a sample plan</a></p>'
  '<h2>Common questions</h2>'
  '<p><b>Is this a penetration test?</b> No. It\'s a passive, outside-in review of public information. It can point to likely problems, but it can\'t confirm vulnerabilities, and it doesn\'t certify compliance.</p>'
  '<p><b>Can I check someone else\'s firm?</b> Only if you\'re authorized to, for example as their IT provider. Detailed findings are only shown to someone who can show they control the domain.</p>'
  '<p><b>I use Gmail or Outlook.com for work.</b> Enter your firm\'s website domain, not your email provider. If your firm has no website or domain of its own, there isn\'t anything for this check to look at.</p>'
  '<p class="muted">Questions: <a href="mailto:support@plainwarden.com">support@plainwarden.com</a></p>'
)
# Form handler. Sends the same channel and partner tags the rest of the site records (see attribution.py).
check_js = ("<script>(function(){var f=document.getElementById('pw-check');if(!f){return;}var m=document.getElementById('pwc-msg');"
  "f.addEventListener('submit',function(e){e.preventDefault();m.className='msg';"
  "if(!f.domain.value.trim()||!f.email.value.trim()){m.textContent='Please enter your website and email.';m.className='msg err';return;}"
  "if(!f.confirm.checked){m.textContent='Please confirm this is your firm\\u2019s website.';m.className='msg err';return;}"
  "var a={};try{a=JSON.parse(sessionStorage.getItem('pw_'+'attr')||'{}')||{};}catch(x){a={};}"
  "var src=String(new URLSearchParams(location.search).get('from')||'').toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,30);var b=f.querySelector('button');b.disabled=true;m.textContent='Starting your check\\u2026';"
  "fetch('/security-check/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({"
  "domain:f.domain.value,email:f.email.value,website:f.website.value,confirm:'on',"
  "utm_source:a.utm_source||'',utm_campaign:a.utm_campaign||'',ref:a.ref||'',from:src})})"
  ".then(function(r){return r.json().catch(function(){return{};});})"
  ".then(function(j){m.textContent=j.message||'We couldn\\u2019t start the check. Please try again in a moment.';"
  "m.className=j.ok?'msg ok':'msg err';if(j.ok){f.reset();}})"
  ".catch(function(){m.textContent='We couldn\\u2019t start the check. Please try again in a moment.';m.className='msg err';})"
  ".then(function(){b.disabled=false;});});})();</script>")
_ccss = ('.kicker{font-size:14px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#1D5C47;margin:0 0 6px}'
         '.checkform{background:#fff;border:1px solid #D5DAD6;border-radius:6px;padding:20px;margin:18px 0 8px;max-width:520px}'
         '.checkform label{display:block;font-weight:700;font-size:15px;margin:0 0 4px}'
         '.checkform input[type=text],.checkform input[type=email]{width:100%;box-sizing:border-box;font:inherit;padding:10px 12px;border:1px solid #9AA5A0;border-radius:6px;margin:0 0 14px}'
         '.checkform .confirm{display:flex;gap:10px;align-items:flex-start;font-weight:400;margin:2px 0 16px}.checkform .confirm input{margin-top:6px}'
         '.checkform button{font:inherit;font-weight:700;background:#1D5C47;color:#fff;border:0;border-radius:6px;padding:12px 22px;cursor:pointer}'
         '.checkform button[disabled]{opacity:.6;cursor:default}.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}'
         '.msg{margin:12px 0 0;font-size:15px}.msg.ok{color:#1D5C47;font-weight:600}.msg.err{color:#A23B2A}'
         '.cta{display:inline-block;background:#1D5C47;color:#fff!important;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:6px;margin:6px 10px 6px 0}'
         '.cta.sec{background:#fff;color:#1D5C47!important;border:1px solid #1D5C47}'
         '.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:12px 0}'
         '.card{background:#fff;border:1px solid #D5DAD6;border-radius:6px;padding:4px 16px}.card h3{font-size:17px;margin:12px 0 4px}.card p{font-size:15px;margin:0 0 12px}')
site_page('security-check.html', 'Free email and website security check for tax firms',
          'Free, passive check of your tax firm\'s email spoofing protection, website encryption and public footprint, with plain-English fixes by email.',
          check_body, _ccss)
_cp = OUT + '/security-check.html'
_cs = open(_cp).read()
_cs = re.sub(r'<p class="muted">General guidance for small tax and accounting firms.*?</p>\n', '', _cs, count=1, flags=re.S)
_cs = _cs.replace('</body>', check_js + '\n</body>', 1)
open(_cp, 'w').write(_cs)
