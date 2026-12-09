# Anonymous page events for the key pages (no cookies, nothing personal).
# Sends three kinds of event to /e (a Netlify proxy to an n8n webhook that saves them in the n8n table
# plainwarden_site_events): a page view, each link or button click (labelled, never the visitor's input),
# and one "leave" event with seconds on the page and how far down it was scrolled. A random visit id
# lives in sessionStorage for the tab only, so a visit's events can be grouped. No IP address is stored.
# Disclosed in the Privacy Policy, section 5. Runs after attribution.py so it can read the channel tag.
TRACK_PAGES = ['start.html', 'index.html', 'sample-plan.html', 'security-check.html', 'partners.html']
TRACK = ("<script>(function(){try{"
         "var P=location.pathname.replace(/\\.html$/,'').replace(/\\/index$/,'/')||'/';"
         "var V='';try{V=sessionStorage.getItem('pw_v')||'';if(!V){V=Math.random().toString(36).slice(2,10);sessionStorage.setItem('pw_v',V);}}catch(e){}"
         "var A={};try{A=JSON.parse(sessionStorage.getItem('pw_attr')||'{}')||{};}catch(e){}"
         "var C=A.utm_source||(A.ref?'partner':'');"
         "var W=window.innerWidth||0,T=window.matchMedia&&matchMedia('(pointer:coarse)').matches;"
         "var D=W<768?'mobile':(T?'tablet':'desktop');"
         "var send=function(o){o.p=P;o.c=C;o.d=D;o.v=V;try{fetch('/e',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(o),keepalive:true}).catch(function(){});}catch(e){}};"
         "var t0=Date.now(),S=0;"
         "var sc=function(){var h=document.documentElement,m=(h.scrollHeight-window.innerHeight)||1;var p=Math.round(100*(window.scrollY||h.scrollTop)/m);if(p>S){S=Math.min(100,p);}};"
         "window.addEventListener('scroll',sc,{passive:true});"
         "send({e:'view'});"
         "document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a,button');if(!a){return;}"
         "var h=a.getAttribute('href')||'',l='';"
         "if(h.indexOf('tally.so/r/bZZkz2')>-1){var m=h.match(/[?&]plan=([a-z]+)/);l='questionnaire'+(m?':'+m[1]:'');}"
         "else if(h.indexOf('tally.so')>-1){l='form';}"
         "else if(h.indexOf('sample-plan')>-1){l='sample-plan';}"
         "else if(h.indexOf('mailto:')===0){l='email';}"
         "else if(h){l='link:'+h.replace(/^https?:\\/\\/(www\\.)?plainwarden\\.com/,'').split('?')[0];}"
         "else{l='button:'+(a.textContent||'').trim().slice(0,40);}"
         "send({e:'click',l:l});},true);"
         "var gone=false,leave=function(){if(gone){return;}gone=true;sc();send({e:'leave',t:Math.round((Date.now()-t0)/1000),s:S});};"
         "document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden'){leave();}});"
         "window.addEventListener('pagehide',leave);"
         "}catch(e){}})();</script>")
for _f in TRACK_PAGES:
    _p = os.path.join(OUT, _f)
    if not os.path.exists(_p): continue
    _s = open(_p).read()
    if 'pw_v' in _s or '</body>' not in _s: continue
    open(_p, 'w').write(_s.replace('</body>', TRACK + '\n</body>', 1))
