"""Case study: Garden Park Publishing. Writes work/garden-park/index.html"""
exec(open('/home/claude/build/house.py').read())
ROOMS={'pos':{"vessel":[39.683,16.827,16.931,28.846],"originals":[7.143,27.885,20.37,22.596],"poppop":[4.762,51.442,23.545,27.885],"bll":[69.048,27.885,20.106,22.596],"wseries":[53.175,18.75,17.46,25.0],"prompt":[68.254,51.442,23.28,27.885],"door":[41.005,47.115,14.286,29.808],"upperl":[25.661,18.75,17.46,25.0],"fan":[41.534,8.173,13.069,19.712]},
'hit':{"vessel":[43.39,23.56,9.52,15.38],"originals":[10.85,34.62,12.96,9.13],"poppop":[8.47,58.17,16.14,14.42],"bll":[72.75,34.62,12.7,9.13],"wseries":[56.88,25.48,10.05,11.54],"prompt":[71.96,58.17,15.87,14.42],"door":[44.71,53.85,6.88,16.35]},
'rooms':[
['poppop','The front room','Somebody small is winning, and somebody big is letting them.','<b>Pop Pop!</b> makes puzzles and activity books to share with the grandkids.'],
['vessel','The big window','Somebody is having a quiet hour with Scripture.','<b>Vessel Books</b> makes devotionals, journals and word searches for families of faith.'],
['originals','Up in the attic','Somebody said “one more chapter” an hour ago.','<b>Garden Park Originals</b> makes chapter books, novels and practical books.'],
['prompt','The study','Somebody is learning to use a brand new tool.','<b>Prompt Academy</b> makes plain guides to working with AI.'],
['bll','The other attic','There is a light on up here, too.','<b>Big Little Life</b> is part of the Garden Park family of books.'],
['wseries','Upstairs, on the right','And one more at the end of the hall.','<b>W Series</b> is part of the Garden Park family of books.'],
['door','The front door','The porch light stays on.','Every room leads to the same bookshop, and every book is behind that one door.']]}
first=ROOMS['rooms'][0]
css=face('Fraunces','fraunces.woff','500 900')+face('Fraunces','fraunces-italic.woff','500','italic')+open(B+'gp.css').read()
GOS=[('matthew','Matthew','Red and pink roses','#dcb1bc'),('mark','Mark','White roses and eucalyptus','#9cc6ae'),('luke','Luke','Blue hydrangeas and bluebells','#b4c3de'),('john','John','Yellow roses and a butterfly','#f6e09e')]
body=f'''<div class="eve"><div class="t"><h1>A light on in every window</h1><p class="lede">Garden Park makes books for the whole family. So we gave it a house, and we gave every reader a room.</p></div>
<div class="hs" aria-hidden="true"><img src="img/house-dusk.webp" width="1890" height="1040" alt="" fetchpriority="high"></div>
<div class="who"><div class="rc" role="status"><p class="w">{first[1]}</p><p class="q">{first[2]}</p><p>{first[3]}</p></div><div class="rl" role="group" aria-label="Rooms in the house. Press one to see who is still up.">{''.join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}">{r[1]}</button>' for i,r in enumerate(ROOMS['rooms']))}</div></div>
{facts(('Who it is for','Garden Park Publishing, a family publisher and one of our own companies.'),('What we made','The plan, seven logos, the website and the first four books.'),('Where it stands','Live now. The four books have been on Amazon since 2025.'))}</div>

<section class="band tbl" aria-labelledby="h1"><div class="in pair"><div><h2 id="h1">Somebody at the table needs bigger print</h2><p class="lede">You know the moment. One person holds the page a little farther away. Another leans toward the lamp. Nobody says anything.</p><p>So the first four books are large print, all the way through. Nobody has to ask for a special copy. There is one copy, and it works for the whole table.</p></div><div class="pic"><img src="img/table.webp" width="1100" height="972" alt="A word search book on warm linen. A pair of reading glasses rests on the cover, right over the words Large Print." loading="lazy"></div></div>
<div class="in trio"><div><h3>For the one with the glasses</h3><p>Big letters and room around them, on pages as large as a sheet of paper.</p></div><div><h3>For the one with the pencil</h3><p>Fifty puzzles in every book, and nothing to charge.</p></div><div><h3>For the one who brings the gift</h3><p>Start with Matthew, or give all four.</p></div></div></section>

<section class="band opn" id="open" aria-labelledby="h2"><div class="in"><h2 id="h2">Go ahead, open it</h2><p class="lede">Most websites greet you with a photo and a button. This one hands you a book. Open it, and a house stands up, the trees fill in and the flowers find the light.</p><p>This is how the real website opens. We drew it in code, so it is sharp on any screen. If your device asks for less motion, you go straight to the garden.</p>
<div class="stage"><iframe id="pop" title="The opening of the Garden Park Publishing website: a book opens, and a house and a garden rise from its pages" data-src="pop/index.html#hold" tabindex="-1" inert></iframe></div>
<div class="pull"><label for="rib">Pull the ribbon</label><input class="rib" type="range" id="rib" min="950" max="5600" value="950" step="10"><output id="ribo" for="rib">The book is closed</output><button class="btn line" type="button" id="again">Open it for me</button></div>
<div class="btns" style="margin-top:26px"><a class="btn" href="https://gardenparkpublishing.com">Visit Garden Park Publishing</a></div></div></section>

<section class="band gos" aria-labelledby="h3"><div class="in"><h2 id="h3">Four Gospels, four gardens</h2><p class="lede">Each book has its own flowers and its own color. Put the four side by side and you can tell that they belong together. That is how a family should look.</p>
<ul class="gos4">{''.join(f'<li><div class="c" style="--c:{c}"><img src="img/{k}.webp" width="960" height="1242" alt="Cover of Holy Bible Word Search, The Gospel Series, {n}, large print" loading="lazy"></div><h3>{n}</h3><p>{f}</p></li>' for k,n,f,c in GOS)}</ul></div></section>

<section class="band" id="film" aria-labelledby="h4"><div class="in"><h2 id="h4">Twenty seconds in the garden</h2><p class="lede">The book opens, the house stands up and every reader gets a shelf. There is no sound, so you can watch it next to somebody who is asleep.</p>
{film('Short film without sound. A closed book falls open, and a brick house and a garden rise from its pages. A page turns to six kinds of books. Another page turns, and four word search books slide into a bookcase. The last page shows the Garden Park logo, a house on an open book.')}</div></section>

<section class="band puz" id="yours" aria-labelledby="h5"><div class="in"><h2 id="h5">Hide your family in a puzzle</h2><p class="lede">Type the names of the people you love. We hide them in a large print word search, in the style of the books. Print it, and put it on the table tonight.</p>
<div class="pz"><form id="mk"><div><label for="ptt">What should it say at the top?</label><input id="ptt" value="The people at our table" maxlength="40" autocomplete="off"></div><div><label for="names">Names, one on each line, up to ten</label><textarea id="names" spellcheck="false" autocomplete="off" aria-describedby="nn">Grandma
Grandpa
Mama
Daddy
Auntie
Cousin
Neighbor</textarea></div><div><button class="btn" type="submit">Make our puzzle</button></div><p class="note" id="nn">The names stay in your browser. Nothing is sent or saved.</p></form>
<div><div class="sheet"><h3 id="pzh">The people at our table</h3><p class="sub2">Find everybody.</p><div class="grid" id="grid" role="group" aria-label="Word search, 12 rows of 12 letters. Use the arrow keys to move. Press Enter on the first letter of a name, then on the last letter."></div><ul class="wl" id="wl" aria-label="Names to find"></ul></div>
<p class="pzs" id="pzs" role="status"></p><div class="pzb"><button class="btn" type="button" id="prt">Print it</button><button class="btn line" type="button" id="one">Show me one</button></div></div></div></div></section>

<section class="band brg" aria-labelledby="h6"><div class="in"><h2 id="h6">What this could mean for your library</h2><p class="lede">A library, a school and a town hall are houses with many rooms, too. The same care works there.</p>
<div class="trio"><div><h3>One front door</h3><p>Seven logos could feel like a maze. Here, every button leads to one bookshop. Your departments can stay separate and still share one clear way in.</p></div><div><h3>Big print is the plan</h3><p>We chose the large type on the first day. We would plan a <a href="{PRE}libraries.html">library website</a> the same way, so nobody has to go looking for a setting.</p></div><div><h3>A place, not only a page</h3><p>People stay where they feel welcome. A <a href="{PRE}schools.html">school website</a> can feel like that, even on a phone in a parking lot.</p></div></div></div></section>

<section class="band small" style="--sm:#efe2c4" aria-labelledby="h7"><div class="in"><h2 id="h7">The small print</h2><p>Garden Park Publishing is one of our own companies, not an outside client. The book facts come from its Amazon listings: The Gospel Series by Vessel Books, four large print paperbacks, 8.5 by 11 inches, with 50 puzzles in each. They came out between June and October 2025.</p><p>The house at evening, the film and the table picture are new work that shows the brand. The bookmarks and the pencil in it are not for sale. The rooms are our way to show who the books are for, not a floor plan. The puzzle on this page is a sample in the style of the books.</p></div></section>
{last('garden-park','Who still has the light on in your town?','Tell us who your website is for. We will help you build them a front door.')}'''
js=open(B+'gp.js').read().replace('ROOMS_JSON',json.dumps(ROOMS,ensure_ascii=False))
write('garden-park','Garden Park Publishing, a design case study | Townsfolk','How we gave a family publisher a house with a light on in every window: seven logos, a website that opens like a book and four large print books.','Case study of the brand, website and first books for Garden Park Publishing. Visitors light the windows of a house at dusk to meet each reader, pull a ribbon to open the pop up book from the website, see the four Gospel word search books, watch a short film, and type family names to make a large print word search that they can solve on the page or print.',css,body,js,'#26385a',f'<link rel="preload" href="{PRE}fonts/fraunces.woff" as="font" type="font/woff" crossorigin>\n')
