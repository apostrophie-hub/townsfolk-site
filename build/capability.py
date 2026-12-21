exec(open('/home/claude/build/build.py').read())
css='''
body{background:var(--sky2)}
.sheet{background:#fff;max-width:980px;margin:96px auto 56px;padding:clamp(24px,4vw,56px);border-radius:18px;box-shadow:0 30px 60px -40px #0f3d3688}
.sheet header{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between;border-bottom:4px solid var(--pine);padding-bottom:18px}
.sheet header .logo{margin:0}.sheet header p{font:700 1.2rem/1.2 var(--head)}
.sheet h1{font-size:clamp(1.9rem,3.4vw,2.6rem);margin-top:26px;max-width:22ch}
.sheet .lede{margin-top:12px;max-width:60ch}
.cols{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:8px clamp(24px,4vw,48px);margin-top:10px}
.sheet h2{font-size:1.3rem;margin:26px 0 10px;color:var(--pine2)}
.sheet li{position:relative;padding:3px 0 3px 22px;line-height:1.45}.sheet li::before{content:"";position:absolute;left:2px;top:.72em;width:8px;height:8px;border-radius:50%;background:var(--sun)}
.sheet li,.sheet dd,.sheet header p{overflow-wrap:anywhere}
.sheet dl{margin:0;display:grid;gap:8px}.sheet dt{font-weight:700}.sheet dd{margin:0}
.sheet .new{background:var(--dawn);border-radius:12px;padding:14px 18px;margin-top:26px}
.sheet .new p{max-width:none}
.pr{display:flex;justify-content:center;margin:0 0 56px}
@media(max-width:720px){.cols{grid-template-columns:minmax(0,1fr)}.sheet{margin-top:84px;border-radius:0}}
@media print{@page{size:letter;margin:.45in}body{background:#fff;font-size:9.6pt;line-height:1.38}.top,footer,.pr{display:none!important}.sheet{margin:0;padding:0;box-shadow:none;max-width:none}.sheet h1{font-size:19pt;margin-top:12pt}.sheet h2{font-size:11.5pt;margin:11pt 0 4pt}.sheet .logo .mk{width:30pt;height:30pt}.sheet .logo .wm{height:22pt}.cols{grid-template-columns:1.25fr 1fr;gap:0 22pt}.sheet li{padding:1pt 0 1pt 14pt}.sheet .new{margin-top:10pt;padding:8pt 12pt}a[href^="http"]::after,a::after{content:none!important}}
'''
page=head(f'Capability statement | {BRAND}',f'One page of facts about {BRAND} for purchasing staff: services, what sets the studio apart, who it serves and company details.',f'A one page capability statement for {BRAND}, a public web studio. It lists services, what sets the studio apart, who it serves, proof a buyer can check and company details such as the legal name and industry codes. It is a web page that also prints on one sheet of letter paper.',css=css)+f'''{top()}<main id="main" tabindex="-1" style="outline:none"><article class="sheet">
<header><span class="logo">{logo()}</span><p>Capability statement</p></header>
<h1>Websites the whole town can use</h1><p class="lede">{BRAND} designs and builds accessible public websites for towns, schools, libraries, museums, tourism offices and community agencies. Your staff can run the site, and you own all of it.</p>
<div class="cols"><div>
<h2>What we do</h2><ul><li>Website design and development on open source software</li><li>Accessibility to WCAG 2.1 AA or 2.2 AA, tested by hand, with a written report</li><li>Content moves, plain language editing and PDF repair</li><li>Web forms that replace printed forms</li><li>Search, with AI answers when you want them</li><li>Staff training, a written guide, hosting and support</li></ul>
<h2>What sets us apart</h2><ul><li><strong>You own everything.</strong> Domain, content, design, code, hosting account and logins. No exit fee.</li><li><strong>People test it.</strong> Keyboard, screen reader, phone and large text, not software alone.</li><li><strong>Staff can run it.</strong> An alert goes up in about a minute, without a call to us.</li><li><strong>Prices you can check.</strong> One time and yearly costs apart, for year 1, year 2 and year 3.</li><li><strong>Straight answers.</strong> If we are not the right fit, we tell you before you score us.</li></ul>
<h2>Proof you can check today</h2><ul><li>A town website you can use: {SITE.replace("https://","")}/demo</li><li>Answers for evaluators: {SITE.replace("https://","")}/evaluate.html</li><li>Our accessibility checks, on the same page</li></ul>
</div><div>
<h2>Who we serve</h2><ul><li>Towns, cities and counties</li><li>Schools and districts</li><li>Libraries and library systems</li><li>Museums, archives and heritage groups</li><li>Tourism offices, chambers and main streets</li><li>Housing, human services and workforce agencies</li></ul>
<h2>Company facts</h2><dl><div><dt>Legal name</dt><dd>{LEGAL}</dd></div><div><dt>Trade name</dt><dd>{BRAND}</dd></div><div><dt>Based in</dt><dd>Metro Atlanta, Georgia. We work across the United States.</dd></div><div><dt>Business size</dt><dd>Small business</dd></div><div><dt>NAICS codes</dt><dd>541511, 541512, 541430</dd></div><div><dt>Contact</dt><dd>{SITE.replace("https://","")}/#talk, or <a href="mailto:{MAIL}">email us</a></dd></div><div><dt>On file</dt><dd>Form W-9 on request. Proof of insurance before work starts.</dd></div></dl>
</div></div>
<div class="new"><p><strong>Our experience.</strong> Our founder has designed websites and print for nonprofits and civic campaigns since 2017, including the North Carolina State Conference of the NAACP, the Poor People’s Campaign and the Truth for Raleigh campaign. We ask you to judge us by what you can test.</p></div>
</article><p class="pr noprint"><a class="btn line" href="evaluate.html">More answers for evaluators</a></p></main>{foot()}<script>{MENU}</script></body></html>'''
open(O+'capability.html','w').write(page); print('capability',len(page))
