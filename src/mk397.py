# Content of the MK 397 section: overview, process and offer configurator, per language.
# Rendered by build.py. Statements about what the regulation requires are in REG below so they are easy to review.
REG_URL = 'https://likumi.lv/ta/id/361481'
LAW_URL = 'https://likumi.lv/ta/id/353390-nacionalas-kiberdrosibas-likums'
AUDITORS = 'https://www.mod.gov.lv/sites/mod/files/document/Kiberdro%C5%A1%C4%ABbas%20auditoru%20saraksts_23_04_2026.pdf'
def ext(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

PATHS = {
 'mk397process': {'lv': '/mk-397-atbilstiba/norise/', 'en': '/en/cabinet-regulation-397-compliance/process/'},
 'mk397offer': {'lv': '/mk-397-atbilstiba/piedavajums/', 'en': '/en/cabinet-regulation-397-compliance/offer/'},
}

MK = {
 'lv': dict(
  tabs=('MK 397', 'Pārskats', 'Norise', 'Piedāvājums'),
  overview=dict(
   title='MK 397 atbilstība kā pakalpojums: platforma, skenēšana, auditi | Analytica',
   desc='Pilna MK 397 atbilstība vienā pakalpojumā: Wingman GRC platforma, FriendlyFlare tehniskā skenēšana, kiberdrošības pārvaldnieks, pašvērtējuma ziņojums, risku pārvērtēšana un regulāri auditi.',
   eyebrow='MK 397 subjektiem', h1='Pilna MK 397 atbilstība kā viens pakalpojums',
   lead='Būtisko un svarīgo pakalpojumu sniedzējiem un IKT kritiskās infrastruktūras īpašniekiem: pārvaldības platforma, tehniskā skenēšana, kiberdrošības pārvaldnieks un regulāras pārbaudes vienā līgumā ar vienu mēneša maksu.',
   cta1='Sastādīt piedāvājumu', cta2='Kā tas notiek',
   parts_h2='Kas ietilpst komplektā',
   parts_p='Katra daļa sedz konkrētu prasību grupu. Kopā tās veido sistēmu, kurā atbilstība tiek uzturēta visu gadu, nevis sagatavota pirms termiņa.',
   parts=[
    ('Wingman', 'GRC platforma, Peak Defence', 'MK 397 prasību reģistrs, riski, pasākumu plāni, uzdevumi un pierādījumi vienuviet. Vadība jebkurā brīdī redz, kas ir izpildīts un kas kavējas.'),
    ('FriendlyFlare', 'Tehniskā skenēšana', 'Nepārtraukta ārējās uzbrukuma virsmas atklāšana un skenēšana. Drošības analītiķis pārbauda konstatējumus, un apstiprinātie kļūst par uzdevumiem ar termiņu un atbildīgo.'),
    ('Kiberdrošības pārvaldnieks', 'Analytica speciālists', 'Ja jums nav sava pārvaldnieka, nodrošinām to ārpakalpojumā. Ja ir, strādājam kā viņa atbalsta komanda.'),
    ('Pašvērtējuma ziņojums', 'Automatizēta sagatavošana', 'Ziņojuma melnraksts top no platformā uzkrātajiem datiem un pierādījumiem. Mēs to pārbaudām, saskaņojam ar jums un sekojam iesniegšanas termiņam.'),
    ('Risku pārvērtēšana', 'Automatizēts cikls ar uzraudzību', 'Platforma noteiktā laikā izveido pārskatīšanas uzdevumus risku īpašniekiem. Mēs uzraugām izpildi un pārbaudām, vai vērtējums ir pamatots.'),
    ('Regulāri auditi', 'Iekšējie auditi un pārbaudes', 'Ikgadējs iekšējais audits pret MK 397 prasībām, pasākumu izpildes pārbaudes un sagatavošanās ārējam kiberdrošības auditam.'),
   ],
   req_h2='Kuru prasību sedz kura daļa',
   req_head=('Prasība', 'Kā to nodrošinām', 'Ar ko'),
   req=[],  # filled from REG below
   indep='Par neatkarību. Šajā pakalpojumā Analytica ir jūsu atbilstības uzturētājs. Tāpēc ārējo kiberdrošības auditu jums veic cits, neatkarīgs auditors; mēs sagatavojam organizāciju šim auditam un pavadām to audita laikā.',
   proof='Kiberdrošības pārvaldnieka pakalpojumu ar Wingman platformu sniedzam kopš 2023. gada, un valsts iestāžu informācijas sistēmu atbilstību esam auditējuši jau pirms MK 397, pēc iepriekšējām prasībām (MK noteikumi Nr. 442).',
  ),
  process=dict(
   title='Kā notiek MK 397 atbilstības nodrošināšana | Analytica',
   desc='MK 397 atbilstības pakalpojuma norise: ieviešanas soļi, mēneša, ceturkšņa un gada cikls, atbildību sadalījums un tas, kas ir automatizēts.',
   h1='Kā tas notiek',
   lead='Vispirms sakārtojam pamatus, pēc tam atbilstība tiek uzturēta pēc noteikta ritma. Zemāk ir abi posmi un tas, kurš par ko atbild.',
   onboard_h2='Ieviešana',
   onboard=[
    ('Statuss un tvērums', 'Noskaidrojam, kādā statusā uz jums attiecas Nacionālās kiberdrošības likums, kuri pakalpojumi, sistēmas un piegādātāji ietilpst tvērumā un kādi termiņi jums ir saistoši.'),
    ('Atbilstības novērtējums', 'Salīdzinām esošo situāciju ar katru MK 397 prasību. Rezultāts ir saraksts ar to, kas ir izpildīts, kas daļēji un kā trūkst, sakārtots pēc prioritātes.'),
    ('Wingman iekārtošana', 'Ielādējam platformā MK 397 prasības, jūsu aktīvus, sākotnējos riskus un atbildīgos. No šī brīža viss darbs notiek vienā vietā.'),
    ('FriendlyFlare pieslēgšana', 'Parakstāt autorizācijas vēstuli, un sākam ar ārējās uzbrukuma virsmas atklāšanu no publiskiem avotiem. Pēc tvēruma apstiprināšanas seko aktīvā skenēšana.'),
    ('Rīcības plāns un dokumenti', 'Kopā ar jums sastādām plānu trūkumu novēršanai un izstrādājam vai pilnveidojam prasītos dokumentus. Katram pasākumam ir termiņš un atbildīgais.'),
    ('Pirmais pašvērtējums', 'Sagatavojam pašvērtējuma ziņojumu no platformā uzkrātajiem datiem un saskaņojam to ar jūsu vadību.'),
   ],
   cycle_h2='Pastāvīgais cikls',
   cycle=[
    ('Nepārtraukti', ['FriendlyFlare atklāj un skenē ārējo perimetru.', 'Analītiķis pārbauda konstatējumus; apstiprinātie kļūst par uzdevumiem.', 'Platforma atgādina par termiņiem uzdevumu izpildītājiem.']),
    ('Katru mēnesi', ['Pārskatām atvērtos uzdevumus un kavējumus.', 'Atkārtoti pārbaudām novērstās ievainojamības.', 'Sniedzam atbalstu incidentu gadījumā.']),
    ('Katru ceturksni', ['Risku īpašnieki saņem pārskatīšanas uzdevumus; mēs pārbaudām rezultātu.', 'Izvērtējam būtiskos piegādātājus.', 'Vadība saņem pārskatu par paveikto un atlikušajiem riskiem.']),
    ('Katru gadu', ['Iekšējais audits pret MK 397 prasībām.', 'Plānu un politiku pārskatīšana.', 'Darbinieku apmācības.', 'Pašvērtējuma ziņojums atbilstoši jūsu termiņam.']),
   ],
   roles_h2='Kurš par ko atbild',
   roles_head=('Darbs', 'Jūsu organizācija', 'Analytica', 'Platformas'),
   roles=[
    ('Lēmumi par riskiem', 'Risku īpašnieki novērtē un vadība pieņem riskus', 'Sagatavo priekšlikumus un pārbauda pamatojumu', 'Wingman glabā vērtējumus un vēsturi'),
    ('Tehniskās ievainojamības', 'IT komanda novērš konstatēto', 'Analītiķis pārbauda, nosaka prioritāti un pārbauda atkārtoti', 'FriendlyFlare atklāj un skenē'),
    ('Dokumenti un plāni', 'Vadība apstiprina', 'Izstrādā un uztur aktuālus', 'Wingman glabā versijas un pierādījumus'),
    ('Pašvērtējuma ziņojums', 'Vadība apstiprina un iesniedz', 'Sagatavo, pārbauda un seko termiņam', 'Wingman sagatavo melnrakstu no datiem'),
    ('Iekšējais audits', 'Nodrošina piekļuvi un atbild uz jautājumiem', 'Veic auditu un seko trūkumu novēršanai', 'Wingman reģistrē konstatējumus un uzdevumus'),
   ],
   auto_h2='Kas ir automatizēts un kas nav',
   auto=[('Automatizēts', ['Ārējā perimetra atklāšana un skenēšana', 'Uzdevumu un termiņu atgādinājumi', 'Risku pārskatīšanas uzdevumu izveide noteiktā laikā', 'Pašvērtējuma ziņojuma melnraksts no uzkrātajiem datiem', 'Atbilstības stāvokļa pārskats vadībai']),
         ('Dara cilvēks', ['Konstatējumu pārbaude pirms tie nonāk pie jums', 'Risku vērtējuma pamatotības pārbaude', 'Ziņojumu un dokumentu saskaņošana', 'Iekšējais audits', 'Lēmumi: tos vienmēr pieņem jūsu vadība'])],
   next='Sastādīt piedāvājumu',
  ),
  offer=dict(
   title='MK 397 atbilstības piedāvājums: sastādiet savu komplektu | Analytica',
   desc='Atbildiet uz pieciem jautājumiem un uzreiz redziet, kāds MK 397 atbilstības pakalpojumu komplekts atbilst jūsu organizācijai. Piedāvājumu nosūtīsim uz jūsu e-pastu.',
   h1='Sastādiet savu piedāvājumu',
   lead='Atbildiet uz pieciem jautājumiem un uzreiz redzēsiet komplektu, ko piedāvājam jūsu organizācijai.',
   q=[
    ('status', 'Jūsu statuss', 'Ja neesat pārliecināti, izvēlieties “Vēl nezinām”. Noskaidrosim to pirmajā solī.', [('essential', 'Būtisko pakalpojumu sniedzējs'), ('important', 'Svarīgo pakalpojumu sniedzējs'), ('critical', 'IKT kritiskā infrastruktūra'), ('unknown', 'Vēl nezinām')]),
    ('employees', 'Darbinieku skaits', '', [('e1', 'Līdz 50'), ('e2', '50–249'), ('e3', '250–999'), ('e4', '1000 un vairāk')]),
    ('systems', 'Informācijas sistēmas tvērumā', 'Sistēmas, kas nodrošina jūsu būtisko vai svarīgo pakalpojumu.', [('s1', '1–5'), ('s2', '6–20'), ('s3', 'Vairāk nekā 20')]),
    ('domains', 'No interneta pieejamie domēni', 'Galvenie domēni, piemēram, uznemums.lv. Apakšdomēnus atradīsim paši.', [('d1', '1–3'), ('d2', '4–10'), ('d3', 'Vairāk nekā 10')]),
    ('manager', 'Kiberdrošības pārvaldnieks', '', [('own', 'Mums ir savs'), ('outsourced', 'Vajadzīgs ārpakalpojumā')]),
   ],
   extras=('Papildu', [('training', 'Darbinieku apmācības'), ('pentest', 'Ielaušanās tests reizi gadā')]),
   sum_h2='Jūsu komplekts',
   modules=[
    dict(key='wingman', title='Wingman GRC platforma', detail='MK 397 prasību reģistrs, riski, plāni, uzdevumi un pierādījumi'),
    dict(key='friendlyflare', title='FriendlyFlare skenēšana', by='domains', detail={'d1': 'Līdz 3 domēniem, nepārtraukta atklāšana un skenēšana', 'd2': '4–10 domēni, nepārtraukta atklāšana un skenēšana', 'd3': 'Vairāk nekā 10 domēni, nepārtraukta atklāšana un skenēšana'}),
    dict(key='manager', title='Kiberdrošības pārvaldnieks ārpakalpojumā', detail='Analytica speciālists ar komandu aiz viņa', **{'if': {'field': 'manager', 'eq': 'outsourced'}}),
    dict(key='support', title='Atbalsts jūsu kiberdrošības pārvaldniekam', detail='Metodika, pārbaude un otrs viedoklis', **{'if': {'field': 'manager', 'eq': 'own'}}),
    dict(key='selfassessment', title='Pašvērtējuma ziņojums', by='status', detail={}),  # filled from REG
    dict(key='risk', title='Risku pārvērtēšana', detail='Ceturkšņa cikls ar automātiskiem uzdevumiem un mūsu uzraudzību'),
    dict(key='audit', title='Iekšējais audits', by='systems', detail={'s1': 'Reizi gadā, līdz 5 sistēmām', 's2': 'Reizi gadā, 6–20 sistēmas', 's3': 'Reizi gadā, vairāk nekā 20 sistēmas'}),
    dict(key='training', title='Darbinieku apmācības', detail='Kiberdrošības apmācības visiem darbiniekiem', **{'if': {'extra': 'training'}}),
    dict(key='pentest', title='Ielaušanās tests', detail='Plānots kopā ar jums; A klases sistēmām vismaz reizi trijos gados', **{'if': {'extra': 'pentest'}}),
   ],
   price=dict(monthly='mēnesī, bez PVN', onboarding='Vienreizēja ieviešana', none='Mēneša maksu aprēķināsim pēc jūsu atbildēm un nosūtīsim kopā ar piedāvājumu.', sample='Parauga cenas', from_='no'),
   form_h2='Saņemt piedāvājumu',
   form_p='Nosūtīsim piedāvājumu ar šo komplektu, norises grafiku un cenu.',
   f=dict(org='Organizācija', name='Vārds', email='E-pasts', phone='Tālrunis (nav obligāti)', msg='Kas vēl mums jāzina (nav obligāti)', send='Saņemt piedāvājumu', trap='Neaizpildiet šo lauku',
          note='Jūsu datus izmantosim tikai piedāvājuma sagatavošanai.', privacy='Privātuma politika', preview='Šis ir priekšskatījums: forma pieprasījumus nosūta tikai publicētajā lapā.'),
  ),
 ),
 'en': dict(
  tabs=('Regulation 397', 'Overview', 'Process', 'Offer'),
  overview=dict(
   title='Cabinet Regulation 397 compliance as a service: platform, scanning, audits | Analytica',
   desc='Full compliance with Latvia\'s Cabinet Regulation 397 in one service: Wingman GRC platform, FriendlyFlare technical scanning, cybersecurity manager, self-assessment report, risk reassessment and regular audits.',
   eyebrow='For entities under Regulation 397', h1='Full Regulation 397 compliance as one service',
   lead='For essential and important service providers and owners of ICT critical infrastructure in Latvia: a management platform, technical scanning, a cybersecurity manager and regular checks in one contract with one monthly fee.',
   cta1='Build your offer', cta2='How it works',
   parts_h2='What the package contains',
   parts_p='Each part covers a specific group of requirements. Together they form a system in which compliance is maintained through the year, not assembled before a deadline.',
   parts=[
    ('Wingman', 'GRC platform by Peak Defence', 'The register of Regulation 397 requirements, risks, action plans, tasks and evidence in one place. Management can see at any time what is done and what is late.'),
    ('FriendlyFlare', 'Technical scanning', 'Continuous discovery and scanning of your external attack surface. A security analyst checks the findings, and the confirmed ones become tasks with a deadline and an owner.'),
    ('Cybersecurity manager', 'An Analytica specialist', 'If you have no manager of your own, we provide one as a service. If you do, we work as their support team.'),
    ('Self-assessment report', 'Automated preparation', 'The draft report is built from the data and evidence collected in the platform. We check it, agree it with you and track the submission deadline.'),
    ('Risk reassessment', 'An automated cycle, supervised', 'On schedule, the platform creates review tasks for risk owners. We track completion and check that each assessment is justified.'),
    ('Regular audits', 'Internal audits and checks', 'A yearly internal audit against the requirements of Regulation 397, checks that actions are completed, and preparation for the external cybersecurity audit.'),
   ],
   req_h2='Which part covers which requirement',
   req_head=('Requirement', 'How we cover it', 'With'),
   req=[],
   indep='On independence. In this service Analytica maintains your compliance. Your external cybersecurity audit is therefore carried out by a different, independent auditor; we prepare the organisation for that audit and support it while it runs.',
   proof='We have delivered the cybersecurity manager service with Wingman since 2023, and audited state information systems against the earlier requirements (Cabinet Regulation No. 442) before Regulation 397 existed.',
  ),
  process=dict(
   title='How Regulation 397 compliance is delivered | Analytica',
   desc='How the Regulation 397 compliance service runs: onboarding steps, the monthly, quarterly and yearly cycle, who is responsible for what, and what is automated.',
   h1='How it works',
   lead='First we put the foundations in order, then compliance is maintained on a fixed rhythm. Both stages are below, with who is responsible for what.',
   onboard_h2='Onboarding',
   onboard=[
    ('Status and scope', 'We establish in which status the National Cybersecurity Law applies to you, which services, systems and suppliers are in scope, and which deadlines bind you.'),
    ('Compliance assessment', 'We compare the current state with each requirement of Regulation 397. The result is a prioritised list of what is met, what is partly met and what is missing.'),
    ('Setting up Wingman', 'We load the requirements of Regulation 397, your assets, the initial risks and the owners into the platform. From here on, all work happens in one place.'),
    ('Connecting FriendlyFlare', 'You sign the authorisation letter and we start with discovery of your external attack surface from public sources. Active scanning follows once the scope is confirmed.'),
    ('Action plan and documents', 'Together we draw up the plan to close the gaps and write or improve the required documents. Every action has a deadline and an owner.'),
    ('First self-assessment', 'We prepare the self-assessment report from the data collected in the platform and agree it with your management.'),
   ],
   cycle_h2='The continuing cycle',
   cycle=[
    ('Continuously', ['FriendlyFlare discovers and scans the external perimeter.', 'An analyst checks the findings; confirmed ones become tasks.', 'The platform reminds task owners of deadlines.']),
    ('Every month', ['We review open tasks and delays.', 'We re-test vulnerabilities that have been fixed.', 'We support you if an incident occurs.']),
    ('Every quarter', ['Risk owners receive review tasks; we check the result.', 'We assess the significant suppliers.', 'Management receives a report on progress and remaining risks.']),
    ('Every year', ['Internal audit against the requirements of Regulation 397.', 'Review of plans and policies.', 'Staff training.', 'Self-assessment report according to your deadline.']),
   ],
   roles_h2='Who is responsible for what',
   roles_head=('Work', 'Your organisation', 'Analytica', 'Platforms'),
   roles=[
    ('Decisions on risks', 'Risk owners assess; management accepts risks', 'Prepares proposals and checks the reasoning', 'Wingman keeps the assessments and their history'),
    ('Technical vulnerabilities', 'The IT team fixes what is found', 'An analyst verifies, prioritises and re-tests', 'FriendlyFlare discovers and scans'),
    ('Documents and plans', 'Management approves', 'Writes them and keeps them current', 'Wingman keeps versions and evidence'),
    ('Self-assessment report', 'Management approves and submits', 'Prepares, checks and tracks the deadline', 'Wingman drafts it from the data'),
    ('Internal audit', 'Gives access and answers questions', 'Carries out the audit and follows up the findings', 'Wingman records findings and tasks'),
   ],
   auto_h2='What is automated and what is not',
   auto=[('Automated', ['Discovery and scanning of the external perimeter', 'Task and deadline reminders', 'Creating risk review tasks on schedule', 'The draft self-assessment report from collected data', 'The compliance status report for management']),
         ('Done by a person', ['Checking findings before they reach you', 'Checking that risk assessments are justified', 'Agreeing reports and documents', 'The internal audit', 'Decisions: these are always made by your management'])],
   next='Build your offer',
  ),
  offer=dict(
   title='Regulation 397 compliance offer: build your package | Analytica',
   desc='Answer five questions and see at once which Regulation 397 compliance package fits your organisation. We send the offer to your email.',
   h1='Build your offer',
   lead='Answer five questions and see at once the package we propose for your organisation.',
   q=[
    ('status', 'Your status', 'If you are not sure, choose "Not sure yet". We establish it in the first step.', [('essential', 'Essential service provider'), ('important', 'Important service provider'), ('critical', 'ICT critical infrastructure'), ('unknown', 'Not sure yet')]),
    ('employees', 'Number of employees', '', [('e1', 'Up to 50'), ('e2', '50–249'), ('e3', '250–999'), ('e4', '1000 or more')]),
    ('systems', 'Information systems in scope', 'The systems that deliver your essential or important service.', [('s1', '1–5'), ('s2', '6–20'), ('s3', 'More than 20')]),
    ('domains', 'Internet-facing domains', 'Main domains, such as company.lv. We find the subdomains ourselves.', [('d1', '1–3'), ('d2', '4–10'), ('d3', 'More than 10')]),
    ('manager', 'Cybersecurity manager', '', [('own', 'We have our own'), ('outsourced', 'Needed as a service')]),
   ],
   extras=('Extras', [('training', 'Staff training'), ('pentest', 'Penetration test once a year')]),
   sum_h2='Your package',
   modules=[
    dict(key='wingman', title='Wingman GRC platform', detail='Register of Regulation 397 requirements, risks, plans, tasks and evidence'),
    dict(key='friendlyflare', title='FriendlyFlare scanning', by='domains', detail={'d1': 'Up to 3 domains, continuous discovery and scanning', 'd2': '4–10 domains, continuous discovery and scanning', 'd3': 'More than 10 domains, continuous discovery and scanning'}),
    dict(key='manager', title='Cybersecurity manager as a service', detail='An Analytica specialist with a team behind them', **{'if': {'field': 'manager', 'eq': 'outsourced'}}),
    dict(key='support', title='Support for your cybersecurity manager', detail='Method, review and a second opinion', **{'if': {'field': 'manager', 'eq': 'own'}}),
    dict(key='selfassessment', title='Self-assessment report', by='status', detail={}),
    dict(key='risk', title='Risk reassessment', detail='A quarterly cycle with automatic tasks and our supervision'),
    dict(key='audit', title='Internal audit', by='systems', detail={'s1': 'Once a year, up to 5 systems', 's2': 'Once a year, 6–20 systems', 's3': 'Once a year, more than 20 systems'}),
    dict(key='training', title='Staff training', detail='Cybersecurity training for all staff', **{'if': {'extra': 'training'}}),
    dict(key='pentest', title='Penetration test', detail='Planned with you; at least every three years for Class A systems', **{'if': {'extra': 'pentest'}}),
   ],
   price=dict(monthly='per month, excluding VAT', onboarding='One-time onboarding', none='We will calculate the monthly fee from your answers and send it with the offer.', sample='Sample prices', from_='from'),
   form_h2='Get the offer',
   form_p='We will send an offer with this package, the schedule and the price.',
   f=dict(org='Organisation', name='Name', email='Email', phone='Phone (optional)', msg='Anything else we should know (optional)', send='Get the offer', trap='Leave this field empty',
          note='We use your details only to prepare the offer.', privacy='Privacy policy', preview='This is a preview: the form sends requests only on the live site.'),
  ),
 ),
}

# --- What the regulation requires, with references. Review these when the regulation or the law changes. ---
def _reg(t): return ext(REG_URL, t)
def _law(t): return ext(LAW_URL, t)
REQ = {
 'lv': [
  ('Kiberdrošības pārvaldnieks<br><span class="hint">' + _law('Likuma 25. pants') + ', ' + _reg('MK 397 10.–20. punkts') + '</span>', 'Nodrošinām pārvaldnieku ārpakalpojumā vai atbalstām jūsējo. Pirms līguma pārbaudām kvalifikācijas prasības un ierobežojumus, cik subjektos viena persona drīkst būt pārvaldnieks.', 'Analytica'),
  ('Kiberrisku pārvaldības un IKT darbības nepārtrauktības plāns<br><span class="hint">' + _reg('MK 397 39.–41. punkts') + '</span>', 'Izstrādājam plānu un uzturam to aktuālu. Noteikumi prasa to pārskatīt vismaz reizi gadā, divos vai trijos gados atkarībā no statusa un sistēmu klases; mēs riskus pārskatām katru ceturksni.', 'Wingman, Analytica'),
  ('Sistēmu drošības klases A, B, C<br><span class="hint">' + _reg('MK 397 32.–34. punkts') + '</span>', 'Kopā ar jums klasificējam sistēmas un platformā katrai piesaistām tai piemērojamās prasības.', 'Wingman'),
  ('Ikgadējā IT drošības pārbaude<br><span class="hint">' + _law('Likuma 25. panta piektā daļa') + '</span>', 'Nepārtraukta ārējā perimetra skenēšana un ikgadējs iekšējais audits dod pārvaldniekam pārbaudes rezultātus un pierādījumus.', 'FriendlyFlare, Analytica'),
  ('Ielaušanās testi A klases sistēmām<br><span class="hint">' + _reg('MK 397 131. punkts') + '</span>', 'Pirms nodošanas ekspluatācijā un vismaz reizi trijos gados. Plānojam un veicam testus un sekojam trūkumu novēršanai.', 'Analytica'),
  ('Darbinieku apmācības<br><span class="hint">' + _reg('MK 397 76. punkts') + '</span>', 'Mēneša laikā pēc konta izveides un vismaz reizi kalendāra gadā. Vadām apmācības un uzskaitām, kurš tās ir izgājis.', 'Analytica, Wingman'),
  ('Incidentu ziņošana<br><span class="hint">' + _law('Likuma 34. pants') + '</span>', 'Agrīnais brīdinājums 24 stundu laikā, sākotnējais ziņojums 72 stundu laikā, galaziņojums mēneša laikā. Izstrādājam procedūru un palīdzam incidenta laikā.', 'Analytica'),
  ('Pašvērtējuma ziņojums<br><span class="hint">' + _reg('MK 397') + '</span>', 'IKT kritiskajai infrastruktūrai un subjektiem ar A klases sistēmu reizi gadā, pārējiem reizi trijos gados, līdz 1. oktobrim. Ziņojumu sagatavojam no platformā uzkrātajiem datiem.', 'Wingman, Analytica'),
 ],
 'en': [
  ('Cybersecurity manager<br><span class="hint">' + _law('Law, Article 25') + ', ' + _reg('Regulation 397, points 10–20') + '</span>', 'We provide the manager as a service or support yours. Before signing we check the qualification requirements and the limits on how many entities one person may serve.', 'Analytica'),
  ('Cyber risk management and ICT continuity plan<br><span class="hint">' + _reg('Regulation 397, points 39–41') + '</span>', 'We write the plan and keep it current. The regulation requires a review at least every one, two or three years depending on status and system class; we review risks every quarter.', 'Wingman, Analytica'),
  ('System security classes A, B, C<br><span class="hint">' + _reg('Regulation 397, points 32–34') + '</span>', 'We classify the systems with you and link each one in the platform to the requirements that apply to it.', 'Wingman'),
  ('Yearly IT security check<br><span class="hint">' + _law('Law, Article 25(5)') + '</span>', 'Continuous scanning of the external perimeter and a yearly internal audit give the manager the results and evidence of the check.', 'FriendlyFlare, Analytica'),
  ('Penetration tests of Class A systems<br><span class="hint">' + _reg('Regulation 397, point 131') + '</span>', 'Before going live and at least every three years. We plan and run the tests and follow up the fixes.', 'Analytica'),
  ('Staff training<br><span class="hint">' + _reg('Regulation 397, point 76') + '</span>', 'Within a month of account creation and at least once a calendar year. We deliver the training and record who has completed it.', 'Analytica, Wingman'),
  ('Incident reporting<br><span class="hint">' + _law('Law, Article 34') + '</span>', 'Early warning within 24 hours, initial report within 72 hours, final report within a month. We write the procedure and help during an incident.', 'Analytica'),
  ('Self-assessment report<br><span class="hint">' + _reg('Regulation 397') + '</span>', 'Yearly for ICT critical infrastructure and entities with a Class A system, every three years for others, by 1 October. We prepare the report from the data collected in the platform.', 'Wingman, Analytica'),
 ],
}
SELF = {
 'lv': {'critical': 'Reizi gadā, līdz 1. oktobrim', 'essential': 'Reizi trijos gados; reizi gadā, ja ir A klases sistēma', 'important': 'Reizi trijos gados; reizi gadā, ja ir A klases sistēma', 'unknown': 'Biežumu noteiksim, kad būs noskaidrots statuss'},
 'en': {'critical': 'Yearly, by 1 October', 'essential': 'Every three years; yearly if you have a Class A system', 'important': 'Every three years; yearly if you have a Class A system', 'unknown': 'We set the frequency once your status is established'},
}
for _l in ('lv', 'en'):
    MK[_l]['overview']['req'] = REQ[_l]
    for _m in MK[_l]['offer']['modules']:
        if _m['key'] == 'selfassessment': _m['detail'] = SELF[_l]
MK['lv']['offer']['extras'] = ('Papildu', [('training', 'Darbinieku apmācības (prasītas vismaz reizi gadā)'), ('pentest', 'Ielaušanās tests (A klases sistēmām prasīts reizi trijos gados)')])
MK['en']['offer']['extras'] = ('Extras', [('training', 'Staff training (required at least yearly)'), ('pentest', 'Penetration test (required every three years for Class A systems)')])
