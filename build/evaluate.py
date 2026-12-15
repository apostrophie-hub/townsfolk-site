exec(open('/home/claude/build/build.py').read())
G=[('About us',['experience','size','team','backup','ai']),('The work',['platform','access','plan','scope','content','formsq','search','lang','systems']),('After opening day',['hosting','training','future','results']),('Terms',['cost','own','forms'])]
QA=[
('experience','Experience','Have you built a public website before?',
 f'''<p>Not yet. {BRAND} is new, and we have not opened a site for a town, a school or a library. You will hear that from us first, in every proposal.</p><p>Here is what you can check today:</p><ul><li><a href="demo/index.html">A working demo of a town website</a>, on your own phone</li><li><a href="index.html#work">Live sites we have built</a></li><li><a href="#this-site">The accessibility checks on this site</a></li></ul><p>Our proposals include references for real web work, with a name, a phone number and a plain line on what we did.</p>'''),
('size','Fit','Is our project the right size for you?',
 '''<p>Our best fit is a small or mid size public body: a town, a small city, a county office, a school or district, a library system, a museum or a community agency.</p><p>If your project needs a large team, we tell you. On a large project we work as the accessibility and design partner on a bigger team, and you see every firm by name.</p>'''),
('team','Team and capacity','Who does the work?',
 '''<p>We are a small studio, led by Jason. He is with your project from the first email to opening day.</p><p>Every proposal lists each role and who fills it: project lead, designer, developer, accessibility specialist and content lead. If a partner joins us for a special skill, you see the name before you sign.</p>'''),
('backup','Continuity','What if Jason is not available?',
 '''<p>It is a fair question for a small studio. Three things protect you:</p><ul><li><strong>You hold the keys.</strong> Every account and login is in your name from the first day.</li><li><strong>Nothing is secret.</strong> The site runs on open source software that many firms can support, and your handoff file stays current.</li><li><strong>There is a second person.</strong> Your contract names a backup contact who can step in.</li></ul>'''),
('ai','Use of AI','Do you use AI tools?',
 '''<p>Yes, and we tell you where. AI tools help us draft code, sort old pages and run checks. That is how a small studio moves fast.</p><p>A person reviews the work before you see it. We do not put private information about your residents, students or patrons into AI tools. If your policy has limits, we follow them.</p>'''),
('platform','Platform','What do you build on?',
 '''<p>Open source software, with no license fee to us. For most public sites we propose WordPress, because many staff already know it and many firms can support it. If your RFP names another system, we follow it, or we tell you plainly that we are not the right fit.</p><p>Your editors get:</p><ul><li>Page editing without code</li><li>Roles, so an editor can draft and a clerk can approve</li><li>Checks before a page goes live, such as a photo with no description</li><li>Two step sign in for every staff account</li></ul>'''),
('access','Accessibility','How do you meet WCAG, and how do you prove it?',
 '''<p>We build to WCAG 2.1 AA, the level named in the federal web rule, and to 2.2 AA when you ask for it.</p><ul><li><strong>We design for it.</strong> Color contrast, text size, focus order and plain words are set before the first page is built.</li><li><strong>We test by hand.</strong> Automated tools, then a keyboard, a screen reader, a phone and text at 200 percent.</li><li><strong>You get a report.</strong> What we tested, what we found and what we fixed. If you ask, we also write an Accessibility Conformance Report in the VPAT format.</li><li><strong>It keeps going.</strong> With a support plan, a scan runs each month and your staff get a short list in plain words.</li><li><strong>We do not sell overlays.</strong> A widget on top of a page does not repair the page.</li></ul>'''),
('plan','Approach and schedule','What happens, and when?',
 '''<p>Your proposal has a schedule with dates. Most small sites take 6 to 12 weeks from kickoff to opening day. The pace depends mostly on content and approvals, so we plan around your board meetings, public notice rules, school calendar and holidays.</p><ol class="ph"><li><b>Listen</b> We talk with the staff who answer the phones, and we read what people search for.</li><li><b>Plan</b> You approve a map of the new site before we design it.</li><li><b>Design</b> You see real pages with your real words, on a phone and on a desktop.</li><li><b>Build and move</b> We build the site and bring your content over.</li><li><b>Test</b> We test for accessibility, speed, links and forms, and fix what we find.</li><li><b>Train and open</b> Your staff can run it before the public sees it.</li></ol>'''),
('scope','Scope','How do you keep the project on scope and on budget?',
 '''<p>The scope is a written list of pages, forms and connections, and your price matches that list. A change gets a written price before any work starts.</p><p>You see progress each week on a private preview link. Nothing is a surprise at the end.</p>'''),
('content','Content and documents','Who moves our pages and all those PDFs?',
 '''<p>We do, with you. First we count what you have. Then we sort it with your staff into four groups: keep, rewrite, combine or archive.</p><p>For PDFs, we say what each one needs. Some become web pages, some are repaired, and some can stay as records. Old web addresses point to the new ones, so links and bookmarks still work.</p>'''),
('formsq','Forms and payments','Can people stop printing PDFs?',
 '''<p>Yes. We rebuild your most used PDFs as web forms that work on a phone. Each form goes to the right desk, and the person gets a clear confirmation and knows what happens next. <a href="demo/index.html#permit-form">Try the fence permit in our demo town.</a></p><p>For payments, we connect the payment service you already use. Card numbers never touch the website.</p>'''),
('search','Search and AI','Can people ask a question in plain words?',
 '''<p>Yes. Good search comes first: one box, plain words, the right page on top.</p><p>If you want AI answers, we set three rules. The tool answers only from your own pages. It shows the page it used. When it does not know, it says so and gives a phone number. We also build the site so that a chat tool can be added later.</p>'''),
('lang','Languages','Can the site speak more than one language?',
 '''<p>Yes. We plan for the languages your community reads. A person translates the pages that matter most, such as alerts, enrollment and how to get help. Machine translation can cover the rest, and we label it.</p>'''),
('systems','Connections','Will it work with the systems we have?',
 '''<p>Tell us what you use: payments, agendas, catalogs, calendars, staff directories, maps, alerts, sign in. For each one, our proposal says how it connects, who provides it, what it costs each year and what people see if it is down.</p><p>If we cannot connect something well, we say so before you score us.</p>'''),
('hosting','Hosting and security','Where does it live, and who looks after it?',
 '''<p>You can use your own host or your own servers, or we can set up hosting and look after it. The account is in your name in every case, and the data stays in the United States.</p><p>Our hosting plans cover an encrypted connection, daily backups, a test site for trying changes, updates tested before they go live, two step sign in for staff, and a written plan for a bad day. Your proposal states the provider, the uptime target and every cost.</p>'''),
('training','Training and support','Can our staff really run it?',
 '''<p>Yes. That is the test of the whole project. We train the people who will do the work, with their own pages. You keep a recording and a short written guide for the next person.</p><p>After opening day, we fix any defect in our work at no charge during the warranty period. Support is written into your contract: the hours, how to reach us, how fast we answer and what is included.</p>'''),
('future','Updates','What happens in year 2 and year 5?',
 '''<p>Software updates are tested and applied on a schedule, so the site does not fall behind.</p><p>Your content and your design are kept apart. A new look later does not mean a new site. And because you own all of it, any qualified firm can do that work.</p>'''),
('results','Results','How will we know the new site works?',
 '''<p>Before opening day, we agree on a short list of tasks, such as “find the next meeting” or “pay a bill.” After that, you get a plain report: what people looked for, what they found and where they gave up.</p><p>We use analytics that respect privacy. No ad trackers.</p>'''),
('cost','Cost','Why is there no price on this site?',
 '''<p>Because two towns of the same size can need very different work, and a number without a scope is a guess. Send us your RFP or a few lines, and you get a written price in your format.</p><p>One time costs and yearly costs are always apart, so you can see year 1, year 2 and year 3. These things change the price most:</p><ul><li>How many pages and documents move</li><li>How many PDFs need repair</li><li>How many systems connect</li><li>Who hosts and maintains the site</li><li>How much training and support you want</li></ul><p>Our parent company also runs a studio that builds small sites for businesses at a flat price. A public website costs more, because it includes work those sites do not: accessibility testing, moving content, staff training, hosting terms and public paperwork.</p>'''),
('own','Ownership','What do we keep if we leave?',
 '''<p>Everything: the domain, the words, the photos, the design, the code, the hosting account and every login. There is no exit fee, and no license to keep paying us. If a tool from another company has its own yearly fee, we name it in the proposal.</p>'''),
('forms','Insurance and forms','Can you meet our purchasing rules?',
 '''<p>We follow your format, page limit, forms and deadlines. We provide proof of insurance at the level your contract asks for before work starts, and a Form W-9 on request.</p><p>We do not sign a form that is not true. If one does not fit a studio of our size, we ask you about it before the due date.</p>'''),
]
TEN=[
('Who owns the domain, the content, the code and the logins when the contract ends?','“You do,” with no conditions.'),
('Which version and level of WCAG will you meet, and how will you prove it?','A version, a level and a report you can read.'),
('Who tests with a keyboard and a screen reader, and when?','A person, by name, before launch and after big changes.'),
('What will we pay in year 1, year 2 and year 3, with every license?','Three totals, with each yearly fee listed.'),
('Who will do the work, and who is our one contact?','Names and roles, not only a company chart.'),
('What happens to our PDFs?','A plan for each kind, not “we will upload them.”'),
('How many pages will you move, and who checks them?','A count, and a person who checks them with you.'),
('How does our staff post an alert at 5 AM without calling you?','They show you, live, in a minute or two.'),
('What does support cover, and how fast do you answer?','Hours, response times and what costs extra, in writing.'),
('If we choose another vendor one day, how do we take the site with us?','Clear steps, a time frame and no exit fee.'),
]
CHECK=open(B+'check.txt').read()
css='''
.eh{position:relative;background:var(--sky);overflow:hidden}
.eh .g{max-width:calc(1240px + 10vw);margin-inline:auto;padding:clamp(18px,2.6vw,36px) max(5vw,20px) 0;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:24px;align-items:end}
.eh .say{position:relative;z-index:1;display:grid;gap:20px;justify-items:start;padding-bottom:clamp(40px,6vw,88px);align-self:center}
.eh .btn.line:not(:hover){background:var(--sky)}
.eh h1{color:var(--pine);font-size:clamp(2.4rem,4.4vw,4rem);max-width:13ch}
.eh svg.strip{width:100%;height:auto;overflow:visible}
.eh::after{content:"";position:absolute;left:0;right:0;bottom:0;height:10px;background:#1f6a50}
.toc{background:var(--pine);padding:22px max(5vw,20px)}.toc .in{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 28px}.toc h2{font-size:1.15rem;color:var(--gold);margin-bottom:4px}.toc a{display:inline-flex;align-items:center;min-height:36px;color:#fff;font:600 1.0625rem/1.25 var(--head)}
@media(max-width:900px){.toc .in{grid-template-columns:repeat(2,minmax(0,1fr))}}
.qa{padding-top:0;padding-bottom:0}
.qa section{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:14px clamp(24px,5vw,80px);padding-block:clamp(36px,4.5vw,60px);border-top:2px solid var(--line);scroll-margin-top:10px}
.qa section:first-child{border:0}
.qa .c{font-size:1.0625rem;color:var(--mute);font-weight:600;margin-bottom:10px}
.qa h2{font-size:clamp(1.6rem,2.6vw,2.2rem);line-height:1.12;max-width:16ch}
.qa .a{display:grid;gap:16px}
.qa .a ul{display:grid;gap:8px}.qa .a ul li,.st li{position:relative;padding-left:28px}.qa .a ul li::before,.st li::before{content:"";position:absolute;left:4px;top:.62em;width:9px;height:9px;border-radius:50%;background:var(--pine)}
.ph{display:grid;gap:12px;counter-reset:p}.ph li{counter-increment:p;position:relative;padding-left:50px}.ph li::before{content:counter(p);position:absolute;left:0;top:1px;width:34px;height:34px;border-radius:50%;background:var(--sand);font:800 1.1rem/34px var(--head);text-align:center}.ph b{font-family:var(--head);font-size:1.2rem;display:block;line-height:1.3}
#ten{background:var(--dawn)}
.tl{margin-top:36px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 clamp(24px,4vw,64px);counter-reset:t}
.tl li{counter-increment:t;position:relative;padding:20px 0 22px 62px;border-top:2px solid #0f3d3633}.tl li::before{content:counter(t);position:absolute;left:0;top:17px;font:800 2.1rem/1 var(--head);color:var(--brick)}
.tl h3{font-size:1.28rem}.tl p{margin-top:8px}
@media(max-width:820px){.tl,.qa section,.eh .g{grid-template-columns:minmax(0,1fr)}.eh .say{padding-bottom:0}}
.fx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:24px clamp(24px,5vw,80px)}@media(max-width:820px){.fx{grid-template-columns:minmax(0,1fr)}}
.fx dl{margin:0}.fx dl div{display:grid;grid-template-columns:minmax(0,11rem) minmax(0,1fr);gap:4px 20px;padding:14px 0;border-top:2px solid var(--line)}.fx dt{font:700 1.125rem/1.35 var(--head)}.fx dd{margin:0}@media(max-width:520px){.fx dl div{grid-template-columns:minmax(0,1fr)}}
.st{display:grid;gap:10px}
#this-site{background:var(--sky2)}
@media print{#c10{display:none}.eh .g,.qa section{display:block}.qa section{padding:16pt 0}.qa h2,.qa .c,.tl h3,h2{break-after:avoid}.qa .a{margin-top:8pt}.tl li,.fx dl div,.qa li{break-inside:avoid}.eh svg.strip{width:3.6in;margin-top:10pt}.qa .a ul li::before,.st li::before{border:3pt solid #000}}
'''
FACT=[('Name',BRAND),('Legal name',f'{LEGAL}. {BRAND} is its trade name for public web work.'),('Based in','Metro Atlanta, Georgia'),('We work with','Communities anywhere in the United States, online and by agreed visits'),('Services','Website design and development, accessibility testing and repair, content moves, staff training, hosting and support'),('Industry codes','NAICS 541511, 541512 and 541430'),('Form W-9','On request'),('Insurance','Certificate before work starts, at the level in your contract'),('One page summary','<a href="capability.html">Capability statement</a>'),('Contact',f'Jason, <a href="mailto:{MAIL}">{MAIL}</a>')]
D={i:(c,q,a) for i,c,q,a in QA}
toc=''.join(f'<div><h2>{g}</h2><ul>'+''.join(f'<li><a href="#{i}">{D[i][0]}</a></li>' for i in ids)+'</ul></div>' for g,ids in G)
order=[i for g,ids in G for i in ids]; assert sorted(order)==sorted(D), set(D)^set(order)
page=head(f'For evaluators | {BRAND}','Straight answers for committees that score website proposals: experience, team, platform, accessibility, schedule, hosting, cost and ownership.','A page for public committees that compare website vendors. It answers the usual scoring questions about experience, team, AI, platform, accessibility, schedule, scope, forms, search, hosting, support, cost and ownership, and it gives ten questions to ask any website vendor, with a button to copy them. It also lists vendor facts and an accessibility statement. It prints well for a committee packet.',css=css)+f'''{top('For evaluators')}<main id="main" tabindex="-1" style="outline:none"><div class="eh"><div class="g"><div class="say"><h1>For the people with the score sheet</h1><p class="lede" style="max-width:40ch">Straight answers to what committees ask, grouped like a score sheet. This page prints well, so add it to your packet.</p><div class="btns"><a class="btn" href="#ten">Ten questions for any vendor</a><a class="btn line" href="index.html#talk">Ask us something else</a></div></div><svg class="strip" viewBox="240 420 480 306" aria-hidden="true" focusable="false">{open(B+'strip.txt').read()}</svg></div></div>
<nav class="toc dark noprint" aria-label="Topics on this page"><div class="in">{toc}</div></nav>
<div class="band qa"><div class="in">{''.join(f'<section id="{i}" aria-labelledby="q-{i}"><div><p class="c">{D[i][0]}</p><h2 id="q-{i}">{D[i][1]}</h2></div><div class="a">{D[i][2]}</div></section>' for i in order)}</div></div>
<section class="band" id="ten" aria-labelledby="ten-h"><div class="in"><div style="display:grid;gap:18px;justify-items:start"><h2 id="ten-h">Ten questions to ask any website vendor</h2><p class="lede">Put these in your RFP or your interview. Ask us, and ask everyone else. Under each one is what a good answer sounds like.</p><button class="btn" type="button" id="c10">Copy all ten</button></div><ol class="tl" id="tl">{''.join(f'<li><h3>{q}</h3><p>{a}</p></li>' for q,a in TEN)}</ol></div></section>
<section class="band" id="file" aria-labelledby="file-h"><div class="in fx"><div><h2 id="file-h">Facts for your vendor file</h2></div><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in FACT)}</dl></div></section>
<section class="band" id="this-site" aria-labelledby="ts-h"><div class="in fx"><div><h2 id="ts-h">Accessibility of this site</h2></div><div style="display:grid;gap:18px"><p>We want everyone to be able to use this site. Our goal for it is WCAG 2.2 AA, which includes 2.1 AA. On <time datetime="2026-12-15">December 15, 2026</time>, we checked every page of this site and the demo town:</p><ul class="st">{CHECK}</ul><p>If something here gets in your way, please tell us at <a href="mailto:{MAIL}">{MAIL}</a>. Say which page and what happened. We will fix it, and we will send you the information another way in the meantime.</p></div></div></section>
</main>{foot()}
<script>{MENU}{{const b=document.getElementById('c10'),t=[...document.querySelectorAll('#tl h3')].map((h,i)=>(i+1)+'. '+h.textContent).join('\\n');b.onclick=()=>{{const d=m=>{{b.textContent=m;setTimeout(()=>b.textContent='Copy all ten',2400)}};(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>d('Copied'),()=>d('Select the text and copy it'))}}}}</script></body></html>'''
open(O+'evaluate.html','w').write(page); shutil.copy(B+'site.css',O+'site.css'); print('evaluate',len(page))
