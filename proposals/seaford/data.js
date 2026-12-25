/* Facts below come from the City of Seaford's public website, read on December 25, 2026. */
const FACT = { hall: '302-629-9173', after: '302-629-4550', electric: '302-629-9841', police: '302-855-2970', deposit: '$300', hours: 'Monday to Friday, 7 AM to 4 PM', addr: '414 High Street, Seaford, DE 19973' };

const PARKS = [
  { id: 'riverwalk', n: 'Riverwalk', x: 686, y: 449, a: '204 S. Pine Street', t: ['fish', 'walk'], d: 'A boardwalk and floating dock beside the bridge, with benches that face the Nanticoke.' },
  { id: 'oyster', n: 'Oyster House Park', x: 638, y: 486, a: 'Next to the Riverwalk', t: ['fish', 'paddle', 'walk'], d: 'Boardwalk with fishing nooks, a canoe and kayak launch, a performance dock and boat docking.' },
  { id: 'gateway', n: 'Gateway Park', x: 722, y: 411, a: '120 Front Street', t: ['walk'], d: 'A brick walk, a fountain and benches downtown. Home of Light It Up Blue and Caroling in the Park.' },
  { id: 'launch', n: 'Canoe and kayak launch', x: 752, y: 447, a: '722 Water Street', t: ['fish', 'paddle'], d: 'A small floating dock and a bench by the river. One boat at a time.' },
  { id: 'riverview', n: 'Riverview Park and boat ramp', x: 517, y: 648, a: '403 Nanticoke Avenue', t: ['fish', 'paddle', 'picnic'], d: 'Boat ramp with room for four boats at a time, a lookout pier, a public fishing pier and a pavilion.', w: 'The separate Seaford Fishing Pier here has been closed by the State (DNREC) since August 10, 2026. The boat ramp, the parking lot and the pier at Riverview Park are open.' },
  { id: 'soroptimist', n: 'Soroptimist Park', x: 905, y: 360, a: '994 Middleford Road', t: ['play', 'picnic', 'walk'], d: 'Two pavilions on Williams Pond, for 75 and 50 people, with swings, a playground and a stone dust trail. Rent a pavilion from April 1 to October 31.' },
  { id: 'williams', n: 'Williams Pond Park', x: 955, y: 172, a: '101 Little League Drive', t: ['play', 'walk'], d: 'Nine ball fields, from tee ball to major league size. Home of the Nanticoke Little League.' },
  { id: 'nutter', n: 'Nutter Park', x: 795, y: 238, a: '712 Collins Avenue', t: ['play', 'picnic'], d: 'Two basketball courts, swings and an open lawn for picnics.' },
  { id: 'jays', n: "Jay's Nest and Sports Complex", x: 555, y: 60, a: '450 N. Market Street Ext.', t: ['play', 'picnic', 'walk'], d: 'Softball, football and soccer fields with lights, a quarter mile path and picnic tables.', w: 'The playground is closed. Council voted to close it on March 10, 2026, and a new one is planned.' },
  { id: 'kiwanis', n: 'Kiwanis Park', x: 262, y: 322, a: '877 W. Stein Highway', t: ['walk'], d: "The Seaford Veterans' Memorial, the fire department monument, a fountain, gardens and benches." },
  { id: 'golf', n: "Hooper's Landing Golf Course", x: 285, y: 505, a: 'City golf course', t: ['play'], d: 'The City golf course, open to the public.' }
];
const PTAG = { all: 'Everything', fish: 'Fish', paddle: 'Paddle', walk: 'Walk', play: 'Play', picnic: 'Picnic' };

const SWEEP = ['High Street', "Mearfield, Federal Street, Fallon Avenue, Jet Avenue, Norman Eskridge and Stein Highways, Middleford Road and Governor's Grant", 'Westview to Shipley Street, with Martin Farms', 'Shipley Street to the railroad tracks, Woodside Manor, Parsons Village and Crossgate Village', 'The railroad tracks to Front Street, Market Street Extended and Hurley Heights', 'East Seaford, School Lane, Wil-Mar Village, Virginia Avenue and Virginia Commons', null];

const WATER = [
  ['Nitrate', 'as nitrogen', 'ppm', 8, 10, '2.99 to 8.13', 2025, 'Fertilizer runoff, septic tanks and sewage, natural deposits'],
  ['Chlorine', 'as Cl2', 'ppm', 1.35, 4, '1 to 1.35', 2025, 'Added to control microbes'],
  ['Fluoride', '', 'ppm', 1, 4, '0.5 to 1', 2025, 'Natural deposits, added for strong teeth, factory discharge'],
  ['Radium', 'combined 226 and 228', 'pCi/L', 1.24, 5, '0.37 to 1.24', 2023, 'Natural deposits'],
  ['Copper', 'at the tap', 'ppm', .32, 1.3, 'Not listed', 2023, 'Household plumbing, natural deposits'],
  ['TTHMs', 'total trihalomethanes', 'ppb', 5, 80, 'Not listed', 2025, 'By-product of disinfection'],
  ['Lead', 'at the tap', 'ppb', 0, 15, 'Not listed', 2023, 'Household plumbing, natural deposits']
];

const NEWS = [
  ['2026-12-21', 'Holiday Home Decorating Contest winners', 'The City announces the winners of the 2026 contest.'],
  ['2026-12-10', 'Seaford celebrates Mike Vincent Day', 'Tuesday, December 8 was proclaimed Mike Vincent Day in thanks for his service to the community.'],
  ['2026-08-20', 'New flagpole honors freedom and service', 'It overlooks Oyster House Park and the Nanticoke River.'],
  ['2026-08-13', 'Seaford Fishing Pier closed to the public', 'The State closed the pier after an engineering review. The boat ramp and parking lot are open.']
];

const COUNCIL = [2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019].map((y, i) => [y, [22, 25, 23, 25, 23, 24, 23, 23][i], [58, 57, 54, 54, 58, 50, 41, 46][i]]);

/* Search: title, address, short answer, everyday words. Words in Spanish and Haitian Creole are included. */
const INDEX = [
  ['Pay your utility bill', 'pay', 'One bill for electric, water and sewer. Pay online, by bank draft, by mail, at the drive-thru or in the drop box.', 'pay bill electric water sewer payment light money late fee penalty due date bank draft online factura pagar luz agua peye bodwo kouran dlo'],
  ['Report a power outage', 'outage', 'Call 302-629-9841 on work days, or 302-629-4550 after hours. Stay away from downed lines.', 'power outage lights out no power electricity down wire lines blackout storm apagon sin luz pan kouran blakawout'],
  ['Start electric, water and sewer service', 'start-service', 'Moving in? See the papers to bring, for renters, owners and businesses.', 'start service new resident moving move turn on hook up connect utilities deposit lease meter renter nuevo residente mudanza servicio demenaje sevis nouvo rezidan'],
  ['Report a problem', 'report', 'Street lights, potholes, high grass, a sign down. It goes to the right department.', 'report problem pothole street light out lamp sign road complaint high grass junk car weeds issue bache problema reportar pwoblem rapote'],
  ['Permits: do I need one?', 'permits', 'Decks, sheds, fences, pools, siding, sidewalks and paving need a permit. Check your project here.', 'building permit fence deck shed pool siding roof sidewalk driveway construction code inspection zoning permiso construir pemi konstwi'],
  ['Council meetings and agendas', 'meetings', 'City Council meets on the second and fourth Tuesday at 7 PM in City Hall. Watch live or read the minutes.', 'council meeting agenda minutes mayor vote live stream watch public comment board planning zoning commission reunion concejo reyinyon konsey'],
  ['Leaves, limbs and yard waste', 'yard', 'Leaf machines run October 1 to December 31, with no bags needed. The rest of the year, use 15 gallon bags.', 'trash garbage yard waste leaf leaves pickup limbs branches grass brush clean up week bulk furniture basura hojas ramas fatra fey branch'],
  ['Street sweeping by day', 'yard', 'See the day the sweeper is on your street.', 'street sweeper sweeping parking move car day barredora bale lari'],
  ['Parks, trails and the river', 'river', 'Eleven places on one map. Filter by fish, paddle, walk, play and picnic.', 'park parks river riverwalk nanticoke fish kayak canoe boat ramp launch playground trail walk pavilion picnic rent pool swim basketball soccer baseball parque rio pescar pak rivye peche'],
  ['Is the fishing pier open?', 'river?q=riverview', 'No. The State closed the Seaford Fishing Pier on August 10, 2026. The boat ramp and the pier at Riverview Park are open.', 'fishing pier closed open fish muelle pesca'],
  ["Hooper's Landing Golf Course", 'river?q=golf', 'The City golf course, open to the public.', 'golf course hoopers landing tee time'],
  ['Dog problems', 'contact', 'Call Delaware Animal Care and Control at 302-698-3006. If someone is bitten, call 911.', 'dog dogs animal bite stray barking perro chen'],
  ['Start or grow a business', 'business', 'Licenses, incentives, business parks and one person to call.', 'business license open shop incentive grant downtown district industrial park land property economic development negocio licencia biznis lisans'],
  ['Work for the City', 'jobs', 'Open jobs, benefits and how to apply, for City and police positions.', 'job jobs work career hiring employment apply application police officer lineman empleo trabajo travay djob anplwa'],
  ['Request public records (FOIA)', 'records', 'Ask for a record. The City answers within 15 business days.', 'public records foia request freedom information document copy registros dokiman piblik'],
  ['Your 2025 water report', 'water', 'What is in the water, against the limit. In plain words, with a table that every reader can use.', 'water quality report ccr nitrate lead safe drink tap testing agua calidad plomo dlo kalite'],
  ['City Hall, hours and phone numbers', 'contact', '414 High Street. Monday to Friday, 7 AM to 4 PM. 302-629-9173.', 'city hall hours open phone number address contact staff directory department holiday closed email mayor telefono horario direccion telefon le adres dog animal police non emergency'],
  ['News from the City', 'news', 'The latest notices, with the date on each one.', 'news notice announcement closed road closure holiday contest noticias nouvel'],
  ['Get alerts', 'contact', 'Get City news by email or text.', 'alert alerts sign up subscribe email text notification newsletter alerta alet']
];

const T = {
  en: { lang: 'en', concept: 'Concept by Townsfolk for the City of Seaford. This is not the official City website.', tour: 'Take the tour', nav: ['Services', 'Meetings', 'River and parks', 'Business', 'News'], pay: 'Pay your bill', h1: 'Start here.', lab: 'What do you need today?', ph: 'Try: power outage, permit, leaf pickup', go: 'Search', tasks: 'Most people come for these', task: ['Pay your bill', 'Report an outage', 'Report a problem', 'Check a permit', 'Meetings', 'Start service', 'Parks and river', 'City jobs'], meet: 'Next City Council meeting', bill: 'Utility bills', billv: 'Due around the 25th', bills: 'No penalty until 5 PM on the 5th of the next month', sweep: "Today's street sweeping", nosweep: 'No sweeping on Saturday', skip: 'Skip to the main content',
    storm: 'Power out?', stormlab: 'Sample storm alert for this concept', s1: 'Call to report it', s1n: 'Work days', s1a: 'Nights and weekends', s2: 'Downed line? Stay away.', s2t: 'Treat every line as live, even if it does not spark. Stay in your house or car, and call.', s3: 'In danger, call 911.', off: 'End storm view' },
  es: { lang: 'es', concept: 'Propuesta de diseño de Townsfolk para la Ciudad de Seaford. Este no es el sitio oficial.', tour: 'Ver el recorrido', nav: ['Servicios', 'Reuniones', 'Río y parques', 'Negocios', 'Noticias'], pay: 'Pague su factura', h1: 'Empiece aquí.', lab: '¿Qué necesita hoy?', ph: 'Ejemplo: apagón, permiso, basura', go: 'Buscar', tasks: 'Lo que más busca la gente', task: ['Pague su factura', 'Reporte un apagón', 'Reporte un problema', 'Consulte un permiso', 'Reuniones', 'Inicie su servicio', 'Parques y río', 'Empleos'], meet: 'Próxima reunión del Concejo', bill: 'Facturas de servicios', billv: 'Vencen cerca del día 25', bills: 'Sin recargo hasta las 5 PM del día 5 del mes siguiente', sweep: 'Barrido de calles hoy', nosweep: 'Los sábados no hay barrido', skip: 'Ir al contenido principal',
    storm: '¿Sin luz?', stormlab: 'Alerta de ejemplo para esta propuesta', s1: 'Llame para avisar', s1n: 'Días laborables', s1a: 'Noches y fines de semana', s2: '¿Un cable caído? Aléjese.', s2t: 'Trate todo cable como si tuviera corriente, aunque no eche chispas. Quédese en su casa o en su auto y llame.', s3: 'Si hay peligro, llame al 911.', off: 'Salir de la alerta' },
  ht: { lang: 'ht', concept: 'Pwopozisyon Townsfolk pou Vil Seaford. Sa a se pa sit ofisyèl Vil la.', tour: 'Fè vizit la', nav: ['Sèvis', 'Reyinyon', 'Rivyè ak pak', 'Biznis', 'Nouvèl'], pay: 'Peye bòdwo ou', h1: 'Kòmanse isit.', lab: 'Kisa ou bezwen jodi a?', ph: 'Egzanp: kouran, pèmi, fatra', go: 'Chèche', tasks: 'Sa moun chèche pi souvan', task: ['Peye bòdwo ou', 'Rapòte yon pàn kouran', 'Rapòte yon pwoblèm', 'Tcheke yon pèmi', 'Reyinyon', 'Kòmanse sèvis', 'Pak ak rivyè', 'Travay'], meet: 'Pwochen reyinyon Konsèy la', bill: 'Bòdwo sèvis yo', billv: 'Pou peye alantou 25 nan mwa a', bills: 'Pa gen penalite jiska 5 PM, jou 5 pwochen mwa a', sweep: 'Bale lari jodi a', nosweep: 'Pa gen bale lari nan samdi', skip: 'Ale nan kontni prensipal la',
    storm: 'Pa gen kouran?', stormlab: 'Egzanp alèt pou pwopozisyon sa a', s1: 'Rele pou rapòte li', s1n: 'Jou travay', s1a: 'Lannwit ak wikenn', s2: 'Fil atè? Rete lwen.', s2t: 'Konsidere tout fil gen kouran, menm si li pa fè etensèl. Rete nan kay ou oswa machin ou, epi rele.', s3: 'Si gen danje, rele 911.', off: 'Soti nan alèt la' }
};

const STARTS = [
  ['a day on the river', 'river', 'pond', 'Autumn trees reflected in the water at Craigs Pond in Seaford'],
  ['your power, water and sewer', 'start-service', 'pole', 'A power pole of the Seaford Electric Department against a blue sky'],
  ['a building project', 'permits', 'ross', 'The Governor Ross Mansion in Seaford, a white brick house with red arched windows'],
  ['a business downtown', 'business', 'high', 'High Street in downtown Seaford, with street lamps, trees and a church steeple'],
  ['a talk with your Council', 'meetings', 'cityhall', 'Seaford City Hall, a brick building with white columns and holiday garlands'],
  ['a job with the City', 'jobs', 'ferry', 'The Woodland Ferry, the Tina Fallon, at its dock on the Nanticoke River']
];

const CREDITS = [
  ['Nanticoke River and Craigs Pond (front page, three photos), dusk over the river, Ross Mansion, snow geese', 'Michele Dorsey Walfred', 'CC BY 2.0', 'https://www.flickr.com/photos/dorseymw/'],
  ['Woodland Ferry', 'Lee Cannon', 'CC BY-SA 2.0', 'https://www.flickr.com/photos/leecannon/6974459573/'],
  ['Seaford Electric Department power pole', 'Tonyglen14', 'CC BY 2.0', 'https://www.flickr.com/photos/powerline64/40229731002/'],
  ['High Street, Seaford (2006)', 'Levelhead, English Wikipedia', 'CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:High_Street,_Seaford,_Delaware_(2006).jpg'],
  ['Seaford City Hall', 'Nyttend', 'Public domain', 'https://commons.wikimedia.org/wiki/File:Seaford_city_hall.jpg'],
  ['Aerial picture of Seaford', 'U.S. Geological Survey, The National Map', 'Public domain', 'https://www.usgs.gov/programs/national-geospatial-program/national-map']
];
