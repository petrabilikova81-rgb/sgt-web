import os, shutil, jinja2, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from privacy import P

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "docs")

CO = dict(  # company data
    legal="LuxDesign, s.r.o.",  # e-mail, phone and web3forms_key are still placeholders
    email="info@sgtransport.sk", phone="+421 900 000 000", phone_raw="+421900000000",
    ico="36 675 636", icdph="SK2022263089", web3forms_key="YOUR_WEB3FORMS_ACCESS_KEY",
)

CITIES = [
    dict(key="prg", x=226, y=157, tx=0, ty=-26, anchor="middle", delay=0),
    dict(key="vie", x=506, y=404, tx=-20, ty=48, anchor="end", delay=0.6),
    dict(key="bts", x=604, y=410, tx=10, ty=-26, anchor="start", delay=1.2, home=True),
    dict(key="bud", x=870, y=495, tx=0, ty=48, anchor="middle", delay=1.8),
    dict(key="krk", x=996, y=157, tx=0, ty=-26, anchor="middle", delay=2.4),
]

SERVICES = [
    dict(key="s1", img="bus", value="Coach & Bus Hire"),
    dict(key="s2", img="van", value="Minibus & Van Hire"),
    dict(key="s3", img="car", value="VIP Car Transport"),
    dict(key="s4", img="air", value="Airport Transfer"),
]

# (code, label, output path)
LANGS = [("en", "EN", "index.html"), ("sk", "SK", "sk/index.html"),
         ("de", "DE", "de/index.html"), ("es", "ES", "es/index.html"), ("zh", "中文", "zh/index.html")]

T = {}
T["en"] = dict(
    cta_short="Get a quote",
    operated_by="Operated by",
    st150="vehicles in our partner network",
    fs_trip="Trip details", fs_contact="Your contact details",
    contact_p="Send us an e-mail or give us a call – or request a quote online and we will get back to you, usually within one business day.",
    company_link="Company details",
    dest_ams="Amsterdam",
    dest_par="Paris",
    dest_muc="Munich",
    dest_ven="Venice",
    dest_spl="Split",
    dest_beg="Belgrade",
    dest_buc="Bucharest",
    dest_vil="Vilnius",
    dest_gda="Gdańsk",
    dest_ber="Berlin",
    chip_dirs="Trips in every direction",
    map_fleet="Partner network across Slovakia",
    chip_fleet="150+ vehicles across Slovakia",
    about_fleet="Thanks to our partner network of carriers across the whole of Slovakia, your trip can start close to where your group is.",
    f0_d="150+ partner vehicles throughout Slovakia, close to your pick-up point.",
    f0_t="Nationwide Partner Network",
    chip_cities="cities", chip_countries="countries", chip_hq="HQ Bratislava",
    net_eyebrow="Our network", net_h2="From Slovakia to all of Europe.", net_p="With our partner network of carriers across the whole of Slovakia, we take groups in every direction – north, south, east and west – across Europe.", city_prg="Prague", city_vie="Vienna", city_bts="Bratislava", city_bud="Budapest", city_krk="Kraków",
    meta_title="SGT – Slovakia Group Transport | Group Transport Across Central Europe",
    meta_desc="Coach, bus, minibus, van, VIP car and limousine hire, airport transfers and multi-day tours for travel agencies, DMCs and corporate clients across Central Europe.",
    nav_services="Services", nav_about="About Us", nav_contact="Contact", cta_quote="Request a Quote",
    hero_eyebrow="Partner network across all of Slovakia · Operating across Europe", h1a="Reliable Group Transport Across Central", h1b="Europe",
    hero_p="Coach, bus, minibus, van, VIP car and limousine hire, airport transfers and multi-day tours for travel agencies, DMCs and corporate clients.",
    btn_services="Our Services", alt_hero="Coach, van and executive car",
    f2_t="Group Transport", f2_d="Flexible solutions for any group size.",
    f3_t="Across Europe", f3_d="Reliable transport throughout the region.",
    f4_t="Trusted & Organized", f4_d="One partner, full coordination and support.",
    svc_eyebrow="Our services", svc_h2="Transport, made simple.",
    s1_t="Coach & Bus Hire", s1_d="Comfortable and flexible transport for large groups.",
    s2_t="Minibus & Van Hire", s2_d="Ideal for smaller groups and flexible itineraries.",
    s3_t="VIP Cars & Limousines", s3_d="Executive cars and limousines for VIPs, delegations and special guests.",
    s4_t="Airport Transfers", s4_d="Reliable transfers to and from all major airports in the region.",
    about_eyebrow="About us", about_h2="One partner for every journey.",
    about_p1="Slovakia Group Transport arranges group transport across Central Europe for travel agencies, destination management companies and corporate clients.",
    about_p2="Whether it is a single airport transfer or a multi-day tour across several countries, you have one point of contact from the first enquiry to the last kilometre.",
    about_cta="Plan your trip",
    st1="passengers per vehicle, from VIP cars to full-size coaches", st2="coordination during your transport",
    st3="from Slovakia to any destination in Europe", st4="point of contact for your whole trip",
    q_eyebrow="Request a quote", q_h2="Tell us about your trip.",
    q_p="Fill in the details and we will get back to you with a tailored offer, usually within one business day.",
    step1_t="Send your request", step1_d="Route, dates and group size.",
    step2_t="Receive an offer", step2_d="Vehicle options and a clear price.",
    step3_t="Confirm & travel", step3_d="We handle the rest.",
    trip_type="Trip type", one_way="One way", ret="Return", multi="Multi-day",
    service="Service", select_service="Select a service", not_sure="Not sure yet – please advise",
    pickup="Pick-up location", pickup_ph="e.g. Vienna Airport", dest="Destination", dest_ph="e.g. Bratislava, Hotel …",
    dep_date="Departure date", pick_time="Pick-up time", ret_date="Return / end date",
    pax="Passengers", pax_ph="e.g. 45", notes="Itinerary & notes", notes_ph="Stops, luggage, special requirements, budget…",
    name="Full name", company="Company", email="E-mail", phone="Phone",
    gdpr_a="I acknowledge that my personal data will be processed to prepare a quote, as described in the", gdpr_b=".",
    required="required", send="Send request", contact_eyebrow="Contact", contact_h2="Get in touch.", office="Office",
    address="Čerešňová 1677/13, 900 41 Rovinka, Slovakia",
    register="",
    terms="General Terms & Conditions", privacy="Privacy Policy", cookies="Cookie Policy",
    rights="All rights reserved.", close="Close",
)
T["en"]["js"] = dict(
    sending="Sending…", send="Send request",
    err_fill="Please fill in all required fields correctly.",
    err_cfg="The form is not connected yet: add your Web3Forms access key in FORM_CONFIG.",
    err_send="Sorry, the request could not be sent. Please try again in a moment.",
    thanks="Thank you, %s!", sent="Your request has been sent. We will reply to %s shortly.",
    legal=dict(
        company=["Company details", f"<table class='cotable'><tr><td>Company name</td><td>{CO['legal']}</td></tr><tr><td>Registered office</td><td>{T['en']['address']}</td></tr><tr><td>Company ID (IČO)</td><td>{CO['ico']}</td></tr><tr><td>VAT ID (IČ DPH)</td><td>{CO['icdph']}</td></tr><tr><td>Commercial register</td><td>{T['en']['register']}</td></tr><tr><td>E-mail</td><td>{CO['email']}</td></tr><tr><td>Phone</td><td>{CO['phone']}</td></tr></table>"],
        terms=["General Terms & Conditions", "<p>Please insert your General Terms & Conditions here, or link to a PDF document.</p>"],
        privacy=["Privacy Policy", P["en"].format(email=CO["email"], legal=CO["legal"], address=T["en"]["address"], ico=CO["ico"])],

        cookies=["Cookie Policy", "<p>This website uses no tracking or marketing cookies. Only technically necessary data may be stored by your browser.</p>"],
    ))

T["sk"] = dict(
    cta_short="Dopyt",
    operated_by="Prevádzkovateľ:",
    st150="vozidiel v našej partnerskej sieti",
    fs_trip="Údaje o ceste", fs_contact="Vaše kontaktné údaje",
    contact_p="Napíšte nám e-mail alebo zavolajte – prípadne pošlite nezáväzný dopyt online a ozveme sa vám, zvyčajne do jedného pracovného dňa.",
    company_link="Údaje o spoločnosti",
    dest_ams="Amsterdam",
    dest_par="Paríž",
    dest_muc="Mníchov",
    dest_ven="Benátky",
    dest_spl="Split",
    dest_beg="Belehrad",
    dest_buc="Bukurešť",
    dest_vil="Vilnius",
    dest_gda="Gdansk",
    dest_ber="Berlín",
    chip_dirs="Jazdy na všetky svetové strany",
    map_fleet="Partnerská sieť po celom Slovensku",
    chip_fleet="150+ vozidiel po celom Slovensku",
    about_fleet="Vďaka partnerskej sieti dopravcov po celom území Slovenska môže cesta začať blízko miesta, kde je vaša skupina.",
    f0_d="150+ vozidiel partnerských dopravcov po celom Slovensku, blízko miesta vyzdvihnutia.",
    f0_t="Partnerská sieť po celom Slovensku",
    chip_cities="miest", chip_countries="krajiny", chip_hq="Centrála Bratislava",
    net_eyebrow="Naša sieť", net_h2="Zo Slovenska do celej Európy.", net_p="Vďaka partnerskej sieti dopravcov po celom Slovensku vozíme skupiny na všetky svetové strany – na sever, juh, východ aj západ Európy.", city_prg="Praha", city_vie="Viedeň", city_bts="Bratislava", city_bud="Budapešť", city_krk="Krakov",
    meta_title="SGT – Slovakia Group Transport | Skupinová preprava po strednej Európe",
    meta_desc="Prenájom autobusov, minibusov, dodávok a VIP áut a limuzín s vodičom, letiskové transfery a viacdňové zájazdy pre cestovné kancelárie, DMC a firemných klientov v strednej Európe.",
    nav_services="Služby", nav_about="O nás", nav_contact="Kontakt", cta_quote="Nezáväzný dopyt",
    hero_eyebrow="Partnerská sieť po celom Slovensku · Jazdíme po celej Európe", h1a="Spoľahlivá skupinová preprava po strednej", h1b="Európe",
    hero_p="Prenájom autobusov, minibusov, dodávok a VIP áut a limuzín s vodičom, letiskové transfery a viacdňové zájazdy pre cestovné kancelárie, DMC a firemných klientov.",
    btn_services="Naše služby", alt_hero="Autobus, dodávka a reprezentačné auto",
    f2_t="Skupinová preprava", f2_d="Flexibilné riešenia pre skupiny každej veľkosti.",
    f3_t="Po celej Európe", f3_d="Spoľahlivá preprava v celom regióne.",
    f4_t="Dôveryhodne a organizovane", f4_d="Jeden partner, kompletná koordinácia a podpora.",
    svc_eyebrow="Naše služby", svc_h2="Preprava jednoducho.",
    s1_t="Prenájom autobusov", s1_d="Pohodlná a flexibilná preprava pre veľké skupiny.",
    s2_t="Minibusy a dodávky", s2_d="Ideálne pre menšie skupiny a flexibilné trasy.",
    s3_t="VIP autá a limuzíny", s3_d="Reprezentačné autá a limuzíny pre VIP klientov, delegácie a významných hostí.",
    s4_t="Letiskové transfery", s4_d="Spoľahlivé transfery na všetky hlavné letiská v regióne a z nich.",
    about_eyebrow="O nás", about_h2="Jeden partner pre každú cestu.",
    about_p1="Slovakia Group Transport zabezpečuje skupinovú prepravu po strednej Európe pre cestovné kancelárie, incomingové agentúry (DMC) a firemných klientov.",
    about_p2="Či ide o jeden letiskový transfer alebo viacdňový zájazd naprieč niekoľkými krajinami, máte jednu kontaktnú osobu od prvého dopytu až po posledný kilometer.",
    about_cta="Naplánujte cestu",
    st1="cestujúcich na vozidlo, od VIP áut po veľké autobusy", st2="koordinácia počas celej prepravy",
    st3="zo Slovenska do akejkoľvek destinácie v Európe", st4="kontaktná osoba pre celú cestu",
    q_eyebrow="Nezáväzný dopyt", q_h2="Povedzte nám o vašej ceste.",
    q_p="Vyplňte údaje a ozveme sa vám s ponukou na mieru, zvyčajne do jedného pracovného dňa.",
    step1_t="Pošlite dopyt", step1_d="Trasa, termín a veľkosť skupiny.",
    step2_t="Získajte ponuku", step2_d="Možnosti vozidiel a jasná cena.",
    step3_t="Potvrďte a cestujte", step3_d="O ostatné sa postaráme my.",
    trip_type="Typ cesty", one_way="Jednosmerná", ret="Spiatočná", multi="Viacdňová",
    service="Služba", select_service="Vyberte službu", not_sure="Neviem – poraďte mi",
    pickup="Miesto vyzdvihnutia", pickup_ph="napr. Letisko Viedeň", dest="Cieľ cesty", dest_ph="napr. Bratislava, hotel …",
    dep_date="Dátum odchodu", pick_time="Čas vyzdvihnutia", ret_date="Dátum návratu / konca",
    pax="Počet osôb", pax_ph="napr. 45", notes="Program a poznámky", notes_ph="Zastávky, batožina, špeciálne požiadavky, rozpočet…",
    name="Meno a priezvisko", company="Spoločnosť", email="E-mail", phone="Telefón",
    gdpr_a="Beriem na vedomie, že moje osobné údaje budú spracované na účely prípravy ponuky podľa zásad", gdpr_b=".",
    required="povinné", send="Odoslať dopyt", contact_eyebrow="Kontakt", contact_h2="Ozvite sa nám.", office="Kancelária",
    address="Čerešňová 1677/13, 900 41 Rovinka, Slovensko",
    register="",
    terms="Všeobecné obchodné podmienky", privacy="Ochrana osobných údajov", cookies="Zásady cookies",
    rights="Všetky práva vyhradené.", close="Zavrieť",
)
T["sk"]["js"] = dict(
    sending="Odosielam…", send="Odoslať dopyt",
    err_fill="Vyplňte prosím správne všetky povinné polia.",
    err_cfg="Formulár ešte nie je pripojený: doplňte prístupový kľúč Web3Forms vo FORM_CONFIG.",
    err_send="Ľutujeme, dopyt sa nepodarilo odoslať. Skúste to prosím o chvíľu znova.",
    thanks="Ďakujeme, %s!", sent="Váš dopyt bol odoslaný. Čoskoro vám odpovieme na %s.",
    legal=dict(
        company=["Údaje o spoločnosti", f"<table class='cotable'><tr><td>Obchodné meno</td><td>{CO['legal']}</td></tr><tr><td>Sídlo</td><td>{T['sk']['address']}</td></tr><tr><td>IČO</td><td>{CO['ico']}</td></tr><tr><td>IČ DPH</td><td>{CO['icdph']}</td></tr><tr><td>Obchodný register</td><td>{T['sk']['register']}</td></tr><tr><td>E-mail</td><td>{CO['email']}</td></tr><tr><td>Telefón</td><td>{CO['phone']}</td></tr></table>"],
        terms=["Všeobecné obchodné podmienky", "<p>Sem vložte znenie vašich všeobecných obchodných podmienok alebo odkaz na PDF dokument.</p>"],
        privacy=["Ochrana osobných údajov", P["sk"].format(email=CO["email"], legal=CO["legal"], address=T["sk"]["address"], ico=CO["ico"])],

        cookies=["Zásady cookies", "<p>Táto stránka nepoužíva sledovacie ani marketingové cookies. Váš prehliadač môže ukladať len technicky nevyhnutné údaje.</p>"],
    ))

T["de"] = dict(
    cta_short="Angebot",
    operated_by="Betrieben von",
    st150="Fahrzeuge in unserem Partnernetzwerk",
    fs_trip="Reisedaten", fs_contact="Ihre Kontaktdaten",
    contact_p="Schreiben Sie uns eine E-Mail oder rufen Sie an – oder fordern Sie online ein Angebot an. Wir melden uns in der Regel innerhalb eines Werktages.",
    company_link="Impressum",
    dest_ams="Amsterdam",
    dest_par="Paris",
    dest_muc="München",
    dest_ven="Venedig",
    dest_spl="Split",
    dest_beg="Belgrad",
    dest_buc="Bukarest",
    dest_vil="Vilnius",
    dest_gda="Danzig",
    dest_ber="Berlin",
    chip_dirs="Fahrten in alle Himmelsrichtungen",
    map_fleet="Partnernetzwerk in der ganzen Slowakei",
    chip_fleet="150+ Fahrzeuge in der ganzen Slowakei",
    about_fleet="Dank unseres Netzwerks von Partner-Busunternehmen in der gesamten Slowakei kann Ihre Reise nah bei Ihrer Gruppe beginnen.",
    f0_d="150+ Fahrzeuge unserer Partnerunternehmen in der ganzen Slowakei, nah an Ihrem Abholort.",
    f0_t="Landesweites Partnernetzwerk",
    chip_cities="Städte", chip_countries="Länder", chip_hq="Sitz Bratislava",
    net_eyebrow="Unser Netz", net_h2="Von der Slowakei in ganz Europa.", net_p="Mit unserem Netzwerk von Partner-Busunternehmen in der ganzen Slowakei fahren wir Gruppen in alle Himmelsrichtungen – nach Norden, Süden, Osten und Westen Europas.", city_prg="Prag", city_vie="Wien", city_bts="Bratislava", city_bud="Budapest", city_krk="Krakau",
    meta_title="SGT – Slovakia Group Transport | Gruppentransporte in Mitteleuropa",
    meta_desc="Reisebus-, Bus-, Minibus-, Van-, VIP- und Limousinenvermietung mit Fahrer, Flughafentransfers und mehrtägige Touren für Reiseveranstalter, DMCs und Firmenkunden in Mitteleuropa.",
    nav_services="Leistungen", nav_about="Über uns", nav_contact="Kontakt", cta_quote="Angebot anfordern",
    hero_eyebrow="Partnernetzwerk in der ganzen Slowakei · Unterwegs in ganz Europa", h1a="Zuverlässiger Gruppentransport in ganz", h1b="Mitteleuropa",
    hero_p="Reisebus-, Bus-, Minibus-, Van-, VIP- und Limousinenvermietung mit Fahrer, Flughafentransfers und mehrtägige Touren für Reiseveranstalter, DMCs und Firmenkunden.",
    btn_services="Unsere Leistungen", alt_hero="Reisebus, Van und Limousine",
    f2_t="Gruppentransport", f2_d="Flexible Lösungen für jede Gruppengröße.",
    f3_t="In ganz Europa", f3_d="Zuverlässiger Transport in der gesamten Region.",
    f4_t="Zuverlässig & organisiert", f4_d="Ein Partner, volle Koordination und Betreuung.",
    svc_eyebrow="Unsere Leistungen", svc_h2="Transport, ganz einfach.",
    s1_t="Reisebus & Busvermietung", s1_d="Komfortabler und flexibler Transport für große Gruppen.",
    s2_t="Minibus & Van", s2_d="Ideal für kleinere Gruppen und flexible Routen.",
    s3_t="VIP-Fahrzeuge & Limousinen", s3_d="Business-Fahrzeuge und Limousinen für VIPs, Delegationen und besondere Gäste.",
    s4_t="Flughafentransfers", s4_d="Zuverlässige Transfers zu und von allen großen Flughäfen der Region.",
    about_eyebrow="Über uns", about_h2="Ein Partner für jede Reise.",
    about_p1="Slovakia Group Transport organisiert Gruppentransporte in Mitteleuropa für Reiseveranstalter, Destination-Management-Unternehmen und Firmenkunden.",
    about_p2="Ob einzelner Flughafentransfer oder mehrtägige Tour durch mehrere Länder – Sie haben einen Ansprechpartner von der ersten Anfrage bis zum letzten Kilometer.",
    about_cta="Reise planen",
    st1="Fahrgäste pro Fahrzeug, von VIP-Limousinen bis zum Reisebus", st2="Koordination während Ihres Transports",
    st3="aus der Slowakei zu jedem Ziel in Europa", st4="Ansprechpartner für die ganze Reise",
    q_eyebrow="Angebot anfordern", q_h2="Erzählen Sie uns von Ihrer Reise.",
    q_p="Füllen Sie die Angaben aus – Sie erhalten in der Regel innerhalb eines Werktages ein individuelles Angebot.",
    step1_t="Anfrage senden", step1_d="Route, Termine und Gruppengröße.",
    step2_t="Angebot erhalten", step2_d="Fahrzeugoptionen und ein klarer Preis.",
    step3_t="Bestätigen & reisen", step3_d="Um den Rest kümmern wir uns.",
    trip_type="Fahrtart", one_way="Einfache Fahrt", ret="Hin & zurück", multi="Mehrtägig",
    service="Leistung", select_service="Leistung auswählen", not_sure="Noch unsicher – bitte beraten",
    pickup="Abholort", pickup_ph="z. B. Flughafen Wien", dest="Zielort", dest_ph="z. B. Bratislava, Hotel …",
    dep_date="Abfahrtsdatum", pick_time="Abholzeit", ret_date="Rückreise- / Enddatum",
    pax="Personen", pax_ph="z. B. 45", notes="Reiseverlauf & Hinweise", notes_ph="Zwischenstopps, Gepäck, besondere Wünsche, Budget…",
    name="Vor- und Nachname", company="Firma", email="E-Mail", phone="Telefon",
    gdpr_a="Ich nehme zur Kenntnis, dass meine personenbezogenen Daten zur Erstellung eines Angebots gemäß der", gdpr_b=" verarbeitet werden.",
    required="Pflichtfeld", send="Anfrage senden", contact_eyebrow="Kontakt", contact_h2="Nehmen Sie Kontakt auf.", office="Büro",
    address="Čerešňová 1677/13, 900 41 Rovinka, Slowakei",
    register="",
    terms="Allgemeine Geschäftsbedingungen", privacy="Datenschutzerklärung", cookies="Cookie-Richtlinie",
    rights="Alle Rechte vorbehalten.", close="Schließen",
)
T["de"]["js"] = dict(
    sending="Wird gesendet…", send="Anfrage senden",
    err_fill="Bitte füllen Sie alle Pflichtfelder korrekt aus.",
    err_cfg="Das Formular ist noch nicht verbunden: Web3Forms-Zugangsschlüssel in FORM_CONFIG eintragen.",
    err_send="Die Anfrage konnte leider nicht gesendet werden. Bitte versuchen Sie es in Kürze erneut.",
    thanks="Vielen Dank, %s!", sent="Ihre Anfrage wurde gesendet. Wir antworten Ihnen in Kürze an %s.",
    legal=dict(
        company=["Impressum", f"<table class='cotable'><tr><td>Firmenname</td><td>{CO['legal']}</td></tr><tr><td>Sitz</td><td>{T['de']['address']}</td></tr><tr><td>Firmen-ID (IČO)</td><td>{CO['ico']}</td></tr><tr><td>USt-IdNr. (IČ DPH)</td><td>{CO['icdph']}</td></tr><tr><td>Handelsregister</td><td>{T['de']['register']}</td></tr><tr><td>E-Mail</td><td>{CO['email']}</td></tr><tr><td>Telefon</td><td>{CO['phone']}</td></tr></table>"],
        terms=["Allgemeine Geschäftsbedingungen", "<p>Fügen Sie hier Ihre Allgemeinen Geschäftsbedingungen ein oder verlinken Sie ein PDF-Dokument.</p>"],
        privacy=["Datenschutzerklärung", P["de"].format(email=CO["email"], legal=CO["legal"], address=T["de"]["address"], ico=CO["ico"])],

        cookies=["Cookie-Richtlinie", "<p>Diese Website verwendet keine Tracking- oder Marketing-Cookies. Ihr Browser speichert gegebenenfalls nur technisch notwendige Daten.</p>"],
    ))

T["zh"] = dict(
    cta_short="询价",
    operated_by="运营方：",
    st150="辆合作伙伴车辆",
    fs_trip="行程信息", fs_contact="您的联系方式",
    contact_p="欢迎发送电子邮件或致电我们，也可在线提交询价，我们通常会在一个工作日内回复。",
    company_link="公司信息",
    dest_ams="阿姆斯特丹",
    dest_par="巴黎",
    dest_muc="慕尼黑",
    dest_ven="威尼斯",
    dest_spl="斯普利特",
    dest_beg="贝尔格莱德",
    dest_buc="布加勒斯特",
    dest_vil="维尔纽斯",
    dest_gda="格但斯克",
    dest_ber="柏林",
    chip_dirs="通达各个方向",
    map_fleet="合作网络遍布斯洛伐克",
    chip_fleet="150+辆车遍布斯洛伐克",
    about_fleet="依托遍布斯洛伐克全境的合作承运商网络，行程可从离您团队最近的地点出发。",
    f0_d="合作承运商150余辆车遍布斯洛伐克各地，就近接送。",
    f0_t="全国合作伙伴网络",
    chip_cities="座城市", chip_countries="个国家", chip_hq="总部：布拉迪斯拉发",
    net_eyebrow="我们的网络", net_h2="从斯洛伐克通往全欧洲。", net_p="依托遍布斯洛伐克全境的合作承运商网络，我们载送团队前往欧洲东南西北各个方向。", city_prg="布拉格", city_vie="维也纳", city_bts="布拉迪斯拉发", city_bud="布达佩斯", city_krk="克拉科夫",
    meta_title="SGT – Slovakia Group Transport | 中欧团体交通服务",
    meta_desc="为旅行社、地接社（DMC）及企业客户提供中欧地区大巴、中巴、商务车及VIP专车及豪华轿车包车、机场接送和多日行程用车服务。",
    nav_services="服务", nav_about="关于我们", nav_contact="联系我们", cta_quote="获取报价",
    hero_eyebrow="合作网络遍布斯洛伐克全境 · 服务覆盖全欧洲", h1a="可靠的中欧", h1b="团体交通服务",
    hero_p="为旅行社、地接社（DMC）及企业客户提供大巴、中巴、商务车及VIP专车及豪华轿车包车、机场接送和多日行程用车服务。",
    btn_services="我们的服务", alt_hero="大巴、商务车和轿车",
    f2_t="团体交通", f2_d="灵活方案，适合各种规模的团队。",
    f3_t="覆盖欧洲", f3_d="整个地区内可靠的交通服务。",
    f4_t="值得信赖，组织有序", f4_d="一个合作伙伴，全程协调与支持。",
    svc_eyebrow="我们的服务", svc_h2="出行，从此简单。",
    s1_t="大巴包车", s1_d="为大型团队提供舒适灵活的交通服务。",
    s2_t="中巴及商务车", s2_d="适合小型团队和灵活行程。",
    s3_t="VIP专车与豪华轿车", s3_d="为贵宾、代表团及特别嘉宾提供行政用车和豪华轿车服务。",
    s4_t="机场接送", s4_d="往返本地区各大机场的可靠接送服务。",
    about_eyebrow="关于我们", about_h2="每一段旅程，一个可靠伙伴。",
    about_p1="Slovakia Group Transport为旅行社、地接社（DMC）及企业客户安排中欧地区的团体交通。",
    about_p2="无论是单次机场接送，还是跨越多国的多日行程，从首次询价到最后一公里，您都只需对接一位联系人。",
    about_cta="规划您的行程",
    st1="每车载客人数，从VIP轿车到大型巴士", st2="运输期间全天候协调",
    st3="从斯洛伐克出发，通达欧洲任何目的地", st4="位联系人，负责整个行程",
    q_eyebrow="获取报价", q_h2="告诉我们您的行程。",
    q_p="请填写详细信息，我们通常会在一个工作日内为您提供定制报价。",
    step1_t="提交询价", step1_d="路线、日期和团队人数。",
    step2_t="获取报价", step2_d="车型选择和清晰价格。",
    step3_t="确认出行", step3_d="其余一切交给我们。",
    trip_type="行程类型", one_way="单程", ret="往返", multi="多日",
    service="服务", select_service="请选择服务", not_sure="尚未确定 – 请提供建议",
    pickup="上车地点", pickup_ph="例如：维也纳机场", dest="目的地", dest_ph="例如：布拉迪斯拉发，酒店…",
    dep_date="出发日期", pick_time="接车时间", ret_date="返程 / 结束日期",
    pax="人数", pax_ph="例如：45", notes="行程及备注", notes_ph="途经站点、行李、特殊要求、预算…",
    name="姓名", company="公司", email="电子邮箱", phone="电话",
    gdpr_a="我知悉我的个人数据将按照", gdpr_b="被处理，用于准备报价。",
    required="必填", send="提交询价", contact_eyebrow="联系我们", contact_h2="欢迎联系。", office="办公地址",
    address="Čerešňová 1677/13, 900 41 Rovinka, 斯洛伐克",
    register="",
    terms="一般条款与条件", privacy="隐私政策", cookies="Cookie政策",
    rights="版权所有。", close="关闭",
)
T["zh"]["js"] = dict(
    sending="正在发送…", send="提交询价",
    err_fill="请正确填写所有必填项。",
    err_cfg="表单尚未连接：请在 FORM_CONFIG 中填写 Web3Forms 访问密钥。",
    err_send="抱歉，询价未能发送。请稍后重试。",
    thanks="谢谢您，%s！", sent="您的询价已发送。我们将尽快回复至 %s。",
    legal=dict(
        company=["公司信息", f"<table class='cotable'><tr><td>公司名称</td><td>{CO['legal']}</td></tr><tr><td>注册地址</td><td>{T['zh']['address']}</td></tr><tr><td>公司识别号 (IČO)</td><td>{CO['ico']}</td></tr><tr><td>增值税号 (IČ DPH)</td><td>{CO['icdph']}</td></tr><tr><td>商业登记</td><td>{T['zh']['register']}</td></tr><tr><td>电子邮箱</td><td>{CO['email']}</td></tr><tr><td>电话</td><td>{CO['phone']}</td></tr></table>"],
        terms=["一般条款与条件", "<p>请在此处插入您的一般条款与条件，或链接至PDF文件。</p>"],
        privacy=["隐私政策", P["zh"].format(email=CO["email"], legal=CO["legal"], address=T["zh"]["address"], ico=CO["ico"])],

        cookies=["Cookie政策", "<p>本网站不使用任何跟踪或营销Cookie。您的浏览器可能仅存储技术上必要的数据。</p>"],
    ))

from lang_es import make as _make_es, PRIVACY_ES
T["es"] = _make_es(CO)
T["es"]["js"]["legal"]["privacy"][1] = PRIVACY_ES.format(email=CO["email"], legal=CO["legal"], address=T["es"]["address"], ico=CO["ico"])

env = jinja2.Environment(loader=jinja2.FileSystemLoader(HERE), autoescape=True)
tpl = env.get_template("tpl.html")
shutil.copy(os.path.join(HERE, "style.css"), f"{OUT}/style.css")
import json as _json
from dmc_texts import D as _D
BASE = "https://petrabilikova81-rgb.github.io/sgt-web/"   # change to https://www.sgtransport.sk/ once the domain is live
OG_LOCALE = {"en": "en_GB", "sk": "sk_SK", "de": "de_DE", "es": "es_ES", "zh": "zh_CN"}
for _c in T:
    T[_c].update(_D[_c])
PAGES = [("home", "index.html"), ("dmc", "dmc.html"), ("contact", "contact.html")]
for _c in T: T[_c]["js"]["legal"].pop("company", None)

def abs_url(lang_path, fname):
    d = os.path.dirname(lang_path)
    p = (d + "/" if d else "") + ("" if fname == "index.html" else fname)
    return BASE + p

def jsonld(code, t, page, url):
    org = {"@type": "Organization", "@id": BASE + "#org", "name": "SGT – Slovakia Group Transport",
           "alternateName": "SGT", "url": BASE, "logo": BASE + "favicon.png",
           "areaServed": [{"@type": "Country", "name": "Slovakia"}, {"@type": "Place", "name": "Europe"}]}
    services = [{"@type": "Service", "name": t[k + "_t"], "description": t[k + "_d"], "provider": {"@id": BASE + "#org"},
                 "areaServed": ["Slovakia", "Europe"], "serviceType": t[k + "_t"]} for k in ("s1", "s2", "s3", "s4")]
    graph = [org, {"@type": "WebPage", "@id": url, "url": url, "name": t["dmc_title"] if page == "dmc" else (t["contact_title"] if page == "contact" else t["meta_title"]),
                   "inLanguage": code, "isPartOf": {"@type": "WebSite", "name": "SGT – Slovakia Group Transport", "url": BASE}}] + services
    if page == "dmc":
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]})
    return _json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")

sitemap = []
for code, label, path in LANGS:
    depth = path.count("/")
    root = "../" * depth
    base = os.path.dirname(path)
    t = {k: v for k, v in T[code].items() if k != "js"}
    assert set(t) == {k for k in T["en"] if k != "js"}, (code, set(T["en"]) ^ set(T[code]))
    for page, fname in PAGES:
        langs = [dict(code=c, label=l, href=root + (os.path.dirname(p) + "/" if os.path.dirname(p) else "") + fname, abs=abs_url(p, fname)) for c, l, p in LANGS]
        url = abs_url(path, fname)
        html = tpl.render(code=code, t=t, js=T[code]["js"], co=CO, services=SERVICES, cities=CITIES, langs=langs, root=root,
                          page=page, H="" if page == "home" else "index.html", company_html="",
                          canonical=url, xdefault=abs_url("index.html", fname), base=BASE, og_locale=OG_LOCALE[code],
                          jsonld=jsonld(code, t, page, url))
        out = f"{OUT}/{base + '/' if base else ''}{fname}"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w").write(html)
        sitemap.append((url, [(c, abs_url(p, fname)) for c, l, p in LANGS], page))
        print("built", out)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for url, alts, page in sitemap:
    sm.append(f"  <url><loc>{url}</loc><priority>{'1.0' if page == 'home' else ('0.9' if page == 'dmc' else '0.6')}</priority>")
    for c, u in alts:
        sm.append(f'    <xhtml:link rel="alternate" hreflang="{c if c != "zh" else "zh-Hans"}" href="{u}"/>')
    sm.append("  </url>")
sm.append("</urlset>")
open(f"{OUT}/sitemap.xml", "w").write("\n".join(sm) + "\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
