exec(open('/home/claude/build/build.py').read())
S={
'towns':dict(h1='Websites for towns, cities and counties',q='When is the next council meeting, and what is on the agenda?',
 lede='People come to your site to get something done: find the meeting, pay the bill, get the permit. Then they want to get on with their day.',
 asks=[('Agendas, minutes, ordinances and public notices','Every meeting gets its own page. The agenda is a web page first, and the signed PDF stays for the record. People can search all of it.'),
  ('Forms, permits, licenses and payments','Your most used PDFs become web forms. Payments connect to the service you already use, so nothing is built twice.'),
  ('Emergency announcements','An alert bar that staff can post from a phone in about a minute, with an end time so it does not go stale.'),
  ('A system that staff can update without technical skill','Editing without code, with roles. An editor drafts and the clerk approves.'),
  ('Hosting, security, backups and support for years','A plain plan that names the provider, the costs, the backup schedule and who to reach. The accounts are in the town’s name.'),
  ('Accessibility that meets the law','WCAG 2.1 AA from the first page, tested by hand, with a report your board can read.'),
  ('The town keeps its domain, content and brand','Always. If we ever part ways, you lose nothing.')],
 first=[('The top tasks, two clicks away','We find the 8 to 10 things people do most. They go on the first screen, under one search box.'),('Meetings people can follow','The next meeting, how to join, how to speak, and what was decided last time.'),('One page for each service','What you need, what it costs and how long it takes. The same three answers on every page.')],
 fit='Our best fit is a town, a small city or a county office. For a large city, we join a bigger team as the accessibility and design partner.',demo=True),
'schools':dict(h1='Websites for schools and districts',q='Is there school tomorrow?',
 lede='A parent at 6 AM has one question. So does a new family, a job seeker and a student who lost the lunch menu.',
 asks=[('Closings, delays and alerts','At the top of every page within a minute, in the languages your families read.'),
  ('Calendars','One calendar that also feeds the phone calendars families already use.'),
  ('A staff directory that stays current','It updates from the system you already keep, so nobody types a name twice.'),
  ('Sign in with school accounts','Staff use the Google or Microsoft accounts they have, with two step sign in.'),
  ('Search and quick answers','One search box. If you want AI answers, they come only from your own pages, and they show the source.'),
  ('Accessibility, with the federal dates in view','WCAG 2.1 AA, tested by hand. Board documents and handbooks are part of the plan.'),
  ('Hosting and security','A clear plan with the accounts in the district’s name. Student records stay in your student system, never on the public website.')],
 first=[('The morning check','Closings, buses and lunch on the first screen, because that is what families look for first.'),('Enrollment in plain steps','What to bring, where to go and who to ask, in more than one language.'),('A page for each school','Each school keeps its own news and contacts, in one shared design that staff can update.')],
 fit='Our best fit is a single school or a small or mid size district. For a large district, we join a bigger team as the accessibility and design partner.',demo=False),
'libraries':dict(h1='Websites for libraries',q='Is the book in, and is there a story time on Saturday?',
 lede='Is the book in? Is there a story time on Saturday? Is the branch open late? Three questions carry most of the visits.',
 asks=[('One search for the site, the catalog and events','One box, with a clear switch between the three.'),
  ('Catalog and events calendar connections','We connect the systems you run and style them to match, so people never feel that they left the library.'),
  ('A light site for older phones and slow connections','Small pages and very little script. We set a size limit and keep to it.'),
  ('Editing without code','Blocks that staff can move and fill, with checks that keep each page accessible.'),
  ('Hosting on the library’s own servers','We build on a development site. Then we move it to your servers and write down every step.'),
  ('Secure sign in and licensed add ons','Two step sign in for every admin. Any paid add on is licensed in the library’s name, for the term you ask.'),
  ('Hours and branches that are always right','Staff edit hours in one place, and every page shows the change, holidays included.')],
 first=[('Today at the library','Hours, events and room times for today, on the first screen.'),('New and popular shelves','Book lists that come from your catalog, so nobody builds them by hand.'),('Get a library card','One plain form that works on a phone, in the languages your patrons read.')],
 fit='Our best fit is a single library or a regional system. We have not built a library site yet, and we say so in every proposal.',demo=False),
'museums':dict(h1='Websites for museums, archives and heritage groups',q='My great grandmother may be in one of these photographs. Can I see it?',
 lede='Some visitors plan a trip. Some look for a grandmother’s name. Both need to find the story, and to trust how it is told.',
 asks=[('History, stories, galleries and archives','Photos, video and documents with captions and descriptions, so everyone can take part.'),
  ('Collections search','Search across your records, with filters that make sense to people who are not curators.'),
  ('The community’s own words','We use AI to build. We do not use it to write your history. The words are yours, and nothing goes live until you approve it.'),
  ('Events, gifts and a newsletter','Simple forms that work on a phone, connected to the tools you already use.'),
  ('Training and documentation','Your team learns on your own pages and keeps a written guide.'),
  ('Room to grow','A plan to add records each year without a rebuild.'),
  ('Ownership and yearly costs','You own everything. Every yearly cost is listed before you sign.')],
 first=[('One story, told well','A page with photos, a recording and a transcript, so the story reaches everyone.'),('A record page people can cite','Each photograph or object gets its own address, its facts and its credit.'),('Do you know a name?','A short form for people who can add to the record. Your staff review each note.')],
 fit='Our best fit is a museum, a historical society, an archive or a membership group. For a large collections system, we work beside your current developer.',demo=False),
'visitors':dict(h1='Websites for tourism offices, chambers and main streets',q='What should we do on Saturday?',
 lede='A visitor decides in a few minutes, on a phone. The site has one question to answer: what should we do on Saturday?',
 asks=[('Places to stay, eat and explore, plus events','The site is built around a trip, not around an office chart.'),
  ('Partner listings and referrals','Each listing sends people to a local door, and you can count the referrals.'),
  ('Event submissions from partners','A form that partners fill in, and a list that staff approve.'),
  ('Stories and day plans each month','Page layouts that staff can fill in an afternoon.'),
  ('Search visibility','Clean structure, fast pages and plain words, aimed at the trips people search for near you.'),
  ('Maps','Every map has a written version beside it.'),
  ('Old addresses that still work','We keep or redirect every old address, so your place in search results holds.')],
 first=[('A Saturday, planned','Day plans by interest and season, each one a single page to save or share.'),('What is on this weekend','Events that update themselves from partner submissions.'),('Rooms and tables','Listing pages that send people straight to your partners.')],
 fit='Our best fit is a town, a county or a regional tourism office, a chamber or a main street program. For a state tourism site, we join a bigger team.',demo=False),
'agencies':dict(h1='Websites for community agencies',q='Can I get help with my heating bill?',
 lede='People often come to your site on a hard day. They need three answers fast: can I get help, what do I bring, and where do I go.',
 asks=[('Programs and services','Listed by what people need, not by department or funding source.'),
  ('Who can get help','Plain steps: who qualifies, what to bring and where to go.'),
  ('Forms and applications','Forms that work on a phone and reach the right desk. Private details stay in your case system.'),
  ('Many counties and offices','Each office has its hours, phone and services, kept in one place.'),
  ('More than one language','A person translates the pages that matter most.'),
  ('Accessibility and reporting','WCAG 2.1 AA, tested by hand, with a report for your board and your funders.'),
  ('Support after opening day','Training, a written guide and the support period in your contract.')],
 first=[('A “get help” finder','Three plain questions that lead to the right program and the right office.'),('“Bring this” lists','One short list for each program, ready to print or save on a phone.'),('Board and public documents','Meetings, budgets and notices in one place, as pages people can read.')],
 fit='Our best fit is a housing, human services or workforce agency, a public authority or a nonprofit with a public duty.',demo=False),
}
css='''
.sh{position:relative;background:var(--sky);overflow:hidden}
.sh .g{max-width:calc(1240px + 10vw);margin-inline:auto;padding:clamp(18px,2.6vw,36px) max(5vw,20px) 0;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:24px;align-items:end}
.sh .say{position:relative;z-index:1;display:grid;gap:18px;justify-items:start;padding-bottom:clamp(40px,6vw,88px);align-self:center}
.sh h1{color:var(--pine);font-size:clamp(2.3rem,4.2vw,3.8rem);max-width:15ch}
.sh .q{font:700 clamp(1.25rem,1.9vw,1.6rem)/1.25 var(--head);max-width:26ch}
.sh .btn.line:not(:hover){background:var(--sky)}
.sh svg.strip{width:100%;height:auto;overflow:visible}
.sh::after{content:"";position:absolute;left:0;right:0;bottom:0;height:10px;background:#1f6a50}
.crumbs{font-size:1.0625rem}.crumbs a{display:inline-flex;min-height:36px;align-items:center;font-weight:700}
.asks{margin-top:40px}
.asks>div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.45fr);gap:8px clamp(20px,4vw,64px);padding:22px 0;border-top:2px solid var(--line)}
.asks dt{font:800 1.3rem/1.25 var(--head)}.asks dd{margin:0}
.asks .k{display:block;font:600 1rem/1.3 var(--body);color:var(--mute);margin-bottom:4px}
.first{background:var(--dawn)}
.first ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px clamp(24px,4vw,56px);margin-top:40px;counter-reset:f}
.first li{counter-increment:f;border-top:4px solid var(--pine);padding-top:16px}
.first li::before{content:counter(f);font:800 2.2rem/1 var(--head);color:var(--brick);display:block;margin-bottom:8px}
.first h3{margin-bottom:8px}
.fit .in{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:28px clamp(24px,5vw,72px);align-items:center}
.fit ul{display:grid;gap:4px}.fit li a{display:inline-flex;min-height:44px;align-items:center;font:700 1.2rem/1.2 var(--head);color:#fff}
@media(max-width:820px){.sh .g,.asks>div,.first ol,.fit .in{grid-template-columns:minmax(0,1fr)}.sh .say{padding-bottom:0}.sh svg.strip{margin-top:var(--up,0)}}
'''
NAMES=dict(SECTORS)
UP={'towns':' style="--up:24%"','museums':' style="--up:3%"'}
for k,d in S.items():
    others=''.join(f'<li><a href="{o}.html">{t}</a></li>' for o,t in SECTORS if o!=k)
    asks=''.join(f'<div><dt><span class="k">You ask for</span>{a}</dt><dd><span class="k">What we do</span>{b}</dd></div>' for a,b in d['asks'])
    first=''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in d['first'])
    demo='<a class="btn" href="demo/index.html">Visit the demo town</a>' if d['demo'] else '<a class="btn" href="index.html#talk">Talk with us</a>'
    page=head(f'{NAMES[k]} | {BRAND}',d['lede'],f'A page from {BRAND}, a public web studio, about websites for {NAMES[k].lower()}. It lists what requests for proposals in this field usually ask for and what the studio does about each one, then three things the studio would build first. A small illustrated scene of the building sits beside the headline.',css=css)+f'''{top()}<main id="main" tabindex="-1" style="outline:none"><div class="sh"><div class="g"><div class="say"><p class="crumbs"><a href="index.html#who">Who we serve</a></p><h1>{d['h1']}</h1><p class="lede" style="max-width:40ch">{d['lede']}</p><div class="btns">{demo}<a class="btn line" href="evaluate.html">Answers for evaluators</a></div></div><svg class="strip" viewBox="240 420 480 306"{UP.get(k,"")} aria-hidden="true" focusable="false">{open(B+f'strip_{k}.txt').read()}</svg></div></div>
<section class="band" aria-labelledby="a-h"><div class="in"><h2 id="a-h" style="max-width:20ch">What RFPs like yours ask for, and what we do</h2><p class="lede" style="margin-top:18px">We read public website RFPs from across the country. These requests come up again and again.</p><dl class="asks">{asks}</dl></div></section>
<section class="band first" aria-labelledby="f-h"><div class="in"><h2 id="f-h">Three things we would build first</h2><ol>{first}</ol></div></section>
<section class="band dark fit" aria-labelledby="t-h"><div class="in"><div style="display:grid;gap:18px;justify-items:start"><h2 id="t-h">Is this your kind of project?</h2><p class="lede">{d['fit']}</p><div class="btns"><a class="btn" href="index.html#talk">Talk with us</a><a class="btn line" href="evaluate.html#ten">Ten questions for any vendor</a></div></div><nav aria-label="Other kinds of organizations"><h3 style="margin-bottom:8px">We also build for</h3><ul>{others}</ul></nav></div></section>
</main>{foot()}<script>{MENU}</script></body></html>'''
    open(O+f'{k}.html','w').write(page)
print('sectors ok')
