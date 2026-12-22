#!/usr/bin/env python3
"""tools/build.py - the site of Squirrel! mobile (GitHub Pages): index.html (English) and pl/index.html (Polish) from
the one structure below, so the two say the same.  The privacy policy (privacy-policy.html) comes from the app's
repository (store/privacy-policy.md -> tools/policy_html.py) and is copied here as it is.

    python3 tools/build.py
"""
import html
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
CARDPUTER = "https://aparatowo.github.io/Squirrel/"
CARDPUTER_REPO = "https://github.com/aparatowo/Squirrel"
MAIL = "tarantogatichypirx@gmail.com"

T = {
 "en": dict(
  lang="en", title="Squirrel! mobile - a calm ADHD assistant", other=("Polski", "pl/"), up="",
  tagline="A calm To-Do, routine and focus helper for people with ADHD, time blindness and executive dysfunction.",
  sub="No account. No cloud. No ads. No tracking. No red streaks to lose. Your notes and To-Dos stay on your phone.",
  play="On Google Play soon - testers wanted", nav=[("features", "What it does"), ("companion", "Companion"), ("nuts", "Nuts"),
                                     ("test", "Test it"), ("privacy", "Privacy"), ("cardputer", "Cardputer"), ("contact", "Contact")],
  h_features="What it does",
  groups=[
   ("Memory", [
    ("To-Dos and checklists", "lines starting with > are items to tick; done To-Dos go into the day's success journal by themselves; a new one from a list filtered by a colour gets that colour"),
    ("Mind dump", "the thought that keeps circling, out of your head in seconds - 200 characters, Enter, back"),
    ("Notes", "text, voice and photo notes, with colour labels; lists in order - newest, oldest, by colour, longest, shortest"),
    ("Success journal", "a list a day of what went well - the small things count; the day's routines to tick right there, any day's page by its date"),
    ("Delete, and take it back", "the bin on any list: tap what should go (it turns red, a tap on a checkbox does not tick it), confirm; Undo in the corner brings it back until you return to the home screen"),
   ]),
   ("Time and focus", [
    ("A clock with bars", "battery, today's focus, the hour and the quarter at a glance"),
    ("Full-screen clock", "for the desk or the bedside: the screen stays on, it can show over the lock screen, dims at night, the app can be pinned"),
    ("Routines", "Done / Skip and a gentle snooze - missing one changes nothing; a quiet warning before them; a tap on the notification brings Done / Skip to the home screen"),
    ("Alarms", "wake-up alarms over the lock screen, once or on chosen days"),
    ("Cuckoo clock", "a soft signal every hour against time blindness, a tick every quarter"),
    ("Timers", "Pomodoro with templates, Flowtime, training, a countdown, an hourglass that turns itself over, a metronome - all in the background, with a visual timer"),
    ("Just 5 minutes", "to get a task started; intentions - \"if this, then that\""),
    ("Body doubling", "a squirrel that works beside you; a gentle \"still working?\" after hours of focus"),
    ("Breathing", "twelve calm exercises to pick from a list, each with a word on what it is for, and a circle to follow - Box, 4-7-8, Calm, the Sigh, 7-11, Resonance, Alternate nostril, the Bee..."),
    ("Statistics with acorns", "something to gather, nothing to lose"),
   ]),
   ("Home screen and widgets", [
    ("The running timer", "pause, next and stop right on the home screen - the timer goes on without its screen"),
    ("Today under the clock", "only today's routines still to do, and the next alarm - as a list, a symbol only, or hidden"),
    ("Sync and Print in one tap", "the Cardputer's and the printer's buttons over the menu, once each is set up"),
    ("Widgets", "a clock with acorns, quick notes, focus and time, timers, a \"+\" quick menu, the Nuts hourglass - and with Companion your To-Dos, the calendar and today's tasks"),
    ("A lock-screen card", "what comes next, today's focus, three buttons"),
    ("A short tour", "a few pages on the first start - and any time in Settings → How it works"),
    ("From the author", "why Squirrel! exists - at the very bottom of the home screen"),
   ]),
   ("Alerts", [
    ("Every alert its own", "sound and volume, vibration, a flash of the screen or the torch, a voice, your own sounds"),
    ("Silent hours", "for sound and vibration separately"),
    ("Smartbands and watches", "every alert is an ordinary notification, so your band or watch gets it; Wear OS shows Done / Skip"),
   ]),
   ("Sync, backup and print", [
    ("Squirrel! on the Cardputer", "routines, To-Dos, notes and thoughts both ways over Bluetooth, directly - no server"),
    ("Export and import", "pick what goes into the file; importing merges, restoring replaces only what the file holds; statistics as CSV"),
    ("Automatic backup", "every day or week into a folder you pick - a cloud folder too"),
    ("Thermal printer", "experimental: a To-Do, a shopping list, a note or a day's plan on a small Bluetooth \"cat printer\" (57 mm paper) - no maker's app, no internet"),
   ]),
   ("Looks and privacy", [
    ("Settings where the tool is", "the gear at the top of a tool opens its own settings - its sounds and vibration too"),
    ("Themes", "dark, light, warm, like the phone - and forest, pastel, high contrast, night ocean"),
    ("Walnut Vault", "chosen parts open only with your fingerprint, face or PIN; writing new things never asks"),
    ("A permissions guide", "what the phone still blocks, and a button to the right settings page"),
    ("Four languages", "English, Polski, Français, Deutsch"),
   ]),
  ],
  h_companion="Squirrel! Companion",
  companion_intro="A one-time purchase - no subscription, nothing to renew. Everything else in the app is free, for good; importing a file is always free.",
  companion=[("Calendar", "a date and a reminder for any To-Do, note, voice or photo note; the month at a glance; the lists by date"),
             ("My sounds", "your own audio files for any alert"), ("Export to a file", "by parts, and the statistics as CSV"),
             ("Cardputer sync", "over Bluetooth, by hand or by itself"), ("Breathing", "nine more exercises beside the three free ones"),
             ("Your own menu", "the tools you use on the home screen, in your order"), ("Copy and save", "a To-Do, a note, a thought, a photo, a voice note"),
             ("Automatic backup", "every day or week, into a folder you pick"), ("Templates", "your own Pomodoro and training templates"),
             ("Four more themes", "forest, pastel, high contrast, night ocean"), ("Longer statistics", "30, 90 or 365 days"),
             ("Widgets", "your To-Dos (by colour or date), the calendar, today's tasks"), ("Routines in steps", "a visual plan, one step at a time"),
             ("Walnut Vault", "chosen parts open only with the phone's own lock"),
             ("Thermal printer", "experimental: a To-Do, a note, the To-Do list or a calendar day on a small Bluetooth printer")],
  h_nuts="Nuts",
  nuts="Something for the hands while the head rests. Pour acorns and squirrels around the screen by tilting the phone, or feed a squirrel - it runs as fast as you tilt and chases the acorns before they roll away. Or turn it into an hourglass of 15 minutes to 2 hours: acorns fall one by one from a tree's crown and pile up on the grass, squirrels climb the trunk and settle in the branches.",
  h_test="Become a tester",
  test="Before Squirrel! goes out to everyone, Google Play wants it tested for two weeks. If you have an Android phone, write - from the Gmail address of your Google account, the one the Play Store uses. You get a link to join the test and install Squirrel! from Google Play, like any app, and the updates come by themselves. Anything that surprised you, broke or was missing - a line back is the best help.",
  test_button="Write: Squirrel! tester",
  test_note="Android 8 or newer. Your address is used only to add you to the test.",
  h_privacy="Privacy",
  privacy="Everything you write, record or photograph stays on your phone. Nothing reaches the developer: there is no server, no account, no analytics. Only what you choose leaves the phone - a file you export, a backup folder you pick, a Bluetooth sync with your own Cardputer, a printout on your own printer. The one purchase is handled by Google Play.",
  privacy_link="The full privacy policy",
  h_cardputer="Squirrel! on the Cardputer",
  cardputer="Squirrel! began on the M5Stack Cardputer ADV - a pocket computer with a keyboard. The phone syncs with it over Bluetooth, and the Cardputer version has its own site:",
  cardputer_link="Squirrel! for the M5Stack Cardputer",
  cardputer_repo="Its firmware and documentation:",
  h_contact="Contact",
  contact="Questions, ideas, a bug to report:",
  medical="Squirrel! is a productivity tool, not a medical device: it does not diagnose or treat anything.",
  footer="Squirrel! mobile · Rafał Nitychoruk (Ijon Tichy)",
  shots_alt=["The home screen", "The clock, a timer and what comes next", "A checklist", "The full-screen clock", "Pomodoro",
             "Statistics", "Alerts", "Breathing"],
  nuts_alt="Nuts: the tree hourglass",
 ),
 "pl": dict(
  lang="pl", title="Squirrel! mobile - spokojny asystent dla ADHD", other=("English", "../"), up="../",
  tagline="Spokojny asystent zadań, rutyn i skupienia dla osób z ADHD, ślepotą czasową i trudnościami w funkcjach wykonawczych.",
  sub="Bez konta. Bez chmury. Bez reklam. Bez śledzenia. Bez czerwonych serii do stracenia. Twoje notatki i zadania zostają na Twoim telefonie.",
  play="Wkrótce w Google Play - szukamy testerów", nav=[("features", "Co robi"), ("companion", "Companion"), ("nuts", "Nuts"),
                                      ("test", "Testuj"), ("privacy", "Prywatność"), ("cardputer", "Cardputer"), ("contact", "Kontakt")],
  h_features="Co robi",
  groups=[
   ("Pamięć", [
    ("To-Do i listy kontrolne", "linie zaczynające się od > to punkty do odhaczenia; zrobione To-Do same trafiają do dziennika sukcesów; nowe z listy filtrowanej kolorem dostaje ten kolor"),
    ("Mind dump", "myśl, która krąży w kółko, wyrzucona z głowy w kilka sekund - 200 znaków, Enter, z powrotem"),
    ("Notatki", "tekstowe, głosowe i ze zdjęciem, z kolorowymi etykietami; kolejność - najnowsze, najstarsze, kolorami, najdłuższe, najkrótsze"),
    ("Dziennik sukcesów", "lista na każdy dzień tego, co się udało - małe rzeczy też się liczą; rutyny dnia do odhaczenia na miejscu, strona dowolnego dnia po dacie"),
    ("Usuwanie z cofaniem", "kosz na każdej liście: dotknij tego, co ma zniknąć (zmieni kolor na czerwony, dotknięcie pola wyboru go nie odhacza), potwierdź; Cofnij w rogu przywraca je do powrotu na ekran główny"),
   ]),
   ("Czas i skupienie", [
    ("Zegar z paskami", "bateria, dzisiejszy fokus, godzina i kwadrans jednym spojrzeniem"),
    ("Zegar pełnoekranowy", "na biurko albo przy łóżku: ekran nie gaśnie, może zostać na ekranie blokady, nocą przyciemnia się, aplikację można przypiąć"),
    ("Rutyny", "Zrobione / Pomiń i łagodna drzemka - pominięcie niczego nie psuje; ciche uprzedzenie przed nimi; dotknięcie powiadomienia przynosi Zrobione / Pomiń na ekran główny"),
    ("Budziki", "na ekranie blokady, raz albo w wybrane dni"),
    ("Kukułka", "cichy sygnał co godzinę na ślepotę czasową, tik co kwadrans"),
    ("Timery", "Pomodoro z szablonami, Flowtime, trening, minutnik, klepsydra, która sama się odwraca, metronom - wszystko w tle, z wizualnym timerem"),
    ("Tylko 5 minut", "żeby ruszyć z zadaniem; intencje - „jeśli X, to Y”"),
    ("Body doubling", "wiewiórka, która pracuje obok; łagodne „nadal pracujesz?” po godzinach skupienia"),
    ("Oddech", "dwanaście spokojnych ćwiczeń do wyboru z listy, każde z opisem, do czego służy, i koło, za którym się oddycha - Kwadrat, 4-7-8, Spokój, Westchnienie, 7-11, Rezonans, naprzemiennie nosem, Pszczoła..."),
    ("Statystyki z żołędziami", "coś do zebrania, nic do stracenia"),
   ]),
   ("Ekran główny i widgety", [
    ("Działający timer", "pauza, dalej i stop prosto z ekranu głównego - timer liczy dalej bez swojego ekranu"),
    ("Dziś pod zegarem", "tylko dzisiejsze rutyny jeszcze do zrobienia i najbliższy budzik - jako lista, sam symbol albo ukryte"),
    ("Synchro i Druk jednym dotknięciem", "przyciski Cardputera i drukarki nad menu, gdy dane urządzenie jest skonfigurowane"),
    ("Widgety", "zegar z żołędziami, szybkie notatki, skupienie i czas, timery, szybkie menu „+”, klepsydra Nuts - a z Companion lista To-Do, kalendarz i zadania na dziś"),
    ("Karta na ekranie blokady", "co dalej, dzisiejszy fokus, trzy przyciski"),
    ("Krótki samouczek", "kilka stron przy pierwszym uruchomieniu - i zawsze w Ustawienia → Jak to działa"),
    ("Od autora", "dlaczego powstał Squirrel! - na samym dole ekranu głównego"),
   ]),
   ("Alerty", [
    ("Każdy alert po swojemu", "dźwięk i głośność, wibracja, błysk ekranu lub latarki, głos, własne dźwięki"),
    ("Godziny ciszy", "osobno dla dźwięku i wibracji"),
    ("Opaski i zegarki", "każdy alert to zwykłe powiadomienie, więc opaska czy zegarek je dostaje; Wear OS pokazuje Zrobione / Pomiń"),
   ]),
   ("Synchronizacja, kopie i druk", [
    ("Squirrel! na Cardputerze", "rutyny, To-Do, notatki i myśli w obie strony przez Bluetooth, bezpośrednio - bez serwera"),
    ("Eksport i import", "wybierasz, co trafia do pliku; import scala, przywracanie zastępuje tylko to, co jest w pliku; statystyki do CSV"),
    ("Automatyczna kopia", "codziennie albo co tydzień do wybranego folderu - także w chmurze"),
    ("Drukarka termiczna", "eksperymentalnie: To-Do, lista zakupów, notatka czy plan dnia na małej „kociej drukarce” Bluetooth (papier 57 mm) - bez aplikacji producenta, bez internetu"),
   ]),
   ("Wygląd i prywatność", [
    ("Ustawienia przy narzędziu", "zębatka na górze narzędzia otwiera jego własne ustawienia - także dźwięki i wibracje"),
    ("Motywy", "ciemny, jasny, ciepły, jak w telefonie - oraz las, pastelowy, wysoki kontrast, nocny ocean"),
    ("Dziupla", "wybrane części otwierają się tylko odciskiem palca, twarzą albo PIN-em; zapisywanie nowych rzeczy nigdy nie pyta"),
    ("Przewodnik uprawnień", "co telefon jeszcze blokuje i przycisk do właściwej strony ustawień"),
    ("Cztery języki", "English, Polski, Français, Deutsch"),
   ]),
  ],
  h_companion="Squirrel! Companion",
  companion_intro="Jednorazowy zakup - bez abonamentu, nic się nie odnawia. Cała reszta aplikacji jest darmowa, na zawsze; import pliku zawsze jest darmowy.",
  companion=[("Kalendarz", "data i przypomnienie dla każdego To-Do, notatki, nagrania czy zdjęcia; miesiąc jednym rzutem oka; listy po dacie"),
             ("Własne dźwięki", "własne pliki dźwiękowe do każdego alertu"), ("Eksport do pliku", "częściami, a statystyki do CSV"),
             ("Synchronizacja z Cardputerem", "przez Bluetooth, ręcznie albo samoczynnie"), ("Oddech", "dziewięć ćwiczeń więcej obok trzech darmowych"),
             ("Własne menu", "narzędzia, których używasz, na ekranie głównym, w Twojej kolejności"), ("Kopiowanie i zapis", "To-Do, notatka, myśl, zdjęcie, nagranie"),
             ("Automatyczna kopia", "codziennie albo co tydzień, do wybranego folderu"), ("Szablony", "własne szablony Pomodoro i treningów"),
             ("Cztery motywy więcej", "las, pastelowy, wysoki kontrast, nocny ocean"), ("Dłuższe statystyki", "30, 90 albo 365 dni"),
             ("Widgety", "lista To-Do (po kolorze albo dacie), kalendarz, zadania na dziś"), ("Rutyny w krokach", "plan wizualny, krok po kroku"),
             ("Dziupla", "wybrane części otwierają się tylko blokadą telefonu"),
             ("Drukarka termiczna", "eksperymentalnie: To-Do, notatka, lista To-Do albo dzień z kalendarza na małej drukarce Bluetooth")],
  h_nuts="Nuts",
  nuts="Coś dla rąk, gdy głowa odpoczywa. Przelewaj żołędzie i wiewiórki po ekranie, przechylając telefon, albo nakarm wiewiórkę - biegnie tak szybko, jak mocno przechylisz, i goni żołędzie, zanim się wytoczą. Albo zrób z tego klepsydrę na 15 minut do 2 godzin: żołędzie spadają kolejno z korony drzewa i usypują kopczyk na trawie, wiewiórki wspinają się po pniu i sadowią w gałęziach.",
  h_test="Zostań testerem",
  test="Zanim Squirrel! trafi do wszystkich, Google Play chce, żeby był testowany przez dwa tygodnie. Jeśli masz telefon z Androidem, napisz - z adresu Gmail swojego konta Google, tego, którego używa Sklep Play. Dostaniesz link, przez który dołączysz do testów i zainstalujesz Squirrel! z Google Play jak każdą aplikację, a aktualizacje przyjdą same. Co zaskoczyło, zepsuło się albo czego brakowało - kilka słów odpowiedzi to najlepsza pomoc.",
  test_button="Napisz: Squirrel! tester",
  test_note="Android 8 lub nowszy. Twój adres posłuży tylko do dodania Cię do testów.",
  h_privacy="Prywatność",
  privacy="Wszystko, co zapiszesz, nagrasz albo sfotografujesz, zostaje na Twoim telefonie. Nic nie trafia do autora: nie ma serwera, konta ani analityki. Telefon opuszcza tylko to, co sam wybierzesz - plik, który eksportujesz, folder kopii, który wskażesz, synchronizacja Bluetooth z Twoim Cardputerem, wydruk na Twojej drukarce. Jedyny zakup obsługuje Google Play.",
  privacy_link="Pełna polityka prywatności",
  h_cardputer="Squirrel! na Cardputerze",
  cardputer="Squirrel! zaczął się na M5Stack Cardputer ADV - kieszonkowym komputerze z klawiaturą. Telefon synchronizuje się z nim przez Bluetooth, a wersja na Cardputera ma własną stronę:",
  cardputer_link="Squirrel! na M5Stack Cardputer",
  cardputer_repo="Oprogramowanie i dokumentacja:",
  h_contact="Kontakt",
  contact="Pytania, pomysły, błąd do zgłoszenia:",
  medical="Squirrel! to narzędzie do organizacji, nie wyrób medyczny: niczego nie diagnozuje ani nie leczy.",
  footer="Squirrel! mobile · Rafał Nitychoruk (Ijon Tichy)",
  shots_alt=["Ekran główny", "Zegar, timer i to, co dalej", "Lista kontrolna", "Zegar pełnoekranowy", "Pomodoro",
             "Statystyki", "Alerty", "Oddech"],
  nuts_alt="Nuts: klepsydra-drzewo",
 ),
}

# the store's screenshots (Squirrel_mobile/store/screenshots); the tree hourglass is the website's only (store/web)
SHOTS = ["01-home", "02-clock", "03-checklist", "04-full-screen-clock", "05-pomodoro", "06-statistics", "07-alerts", "08-breathing"]

STYLE = """
  :root { --orange: #e8701a; --orange-dark: #b9520c; --brown: #5a2a0c; --text: #2b2420; --muted: #6d625a;
          --line: #ece4dc; --soft: #fbf6f1; }
  * { box-sizing: border-box; }
  html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
  body { margin: 0; background: #fff; color: var(--text); font: 16px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
  main { max-width: 900px; margin: 0 auto; padding: 24px 16px 64px; }
  a { color: var(--orange-dark); }
  a:hover { color: var(--brown); }
  .lang { text-align: right; font-size: 0.9rem; }
  header { text-align: center; }
  header .logo { display: flex; justify-content: center; align-items: center; gap: 18px; flex-wrap: wrap; }
  header .emblem { width: 96px; height: auto; }
  header .wordmark { width: 300px; max-width: 70%; height: auto; }
  .tagline { font-size: 1.2rem; margin: 16px auto 8px; max-width: 34em; }
  .sub { color: var(--muted); margin: 0 auto; max-width: 38em; }
  .play { display: inline-block; margin-top: 16px; padding: 8px 18px; border-radius: 999px; background: var(--soft);
          border: 1px solid var(--line); color: var(--brown); font-weight: 600; }
  nav { margin: 22px 0 8px; display: flex; flex-wrap: wrap; justify-content: center; gap: 8px 20px; }
  nav a { text-decoration: none; font-weight: 600; }
  .shots { display: flex; gap: 14px; overflow-x: auto; padding: 18px 2px 10px; scroll-snap-type: x mandatory; }
  .shots img { width: 180px; height: auto; border-radius: 10px; box-shadow: 0 2px 10px rgba(90,42,12,.18); scroll-snap-align: start; flex: none; }
  h2 { margin: 48px 0 12px; padding-bottom: 6px; border-bottom: 2px solid var(--orange); color: var(--brown); font-size: 1.4rem; }
  h3 { margin: 26px 0 6px; color: var(--brown); font-size: 1.08rem; }
  .features { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 8px 26px; }
  .features li { padding: 4px 0; }
  .features b { color: var(--brown); }
  .table-wrap { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; margin: 8px 0; font-size: 0.95rem; }
  td { text-align: left; vertical-align: top; padding: 7px 10px; border-bottom: 1px solid var(--line); }
  td:first-child { font-weight: 600; color: var(--brown); white-space: nowrap; }
  .side { display: flex; gap: 20px; align-items: center; flex-wrap: wrap; }
  .side img { width: 180px; height: auto; border-radius: 10px; box-shadow: 0 2px 10px rgba(90,42,12,.18); }
  .side p { flex: 1 1 280px; margin: 0; }
  .card { display: flex; gap: 14px; align-items: center; padding: 14px 16px; background: var(--soft); border: 1px solid var(--line); border-radius: 10px; }
  .card img { width: 56px; height: auto; }
  .note { color: var(--muted); font-size: 0.93rem; }
  .play { text-decoration: none; }
  .button { display: inline-block; padding: 12px 24px; border-radius: 999px; background: var(--orange); color: #fff;
            font-weight: 700; text-decoration: none; }
  .button:hover { background: var(--orange-dark); color: #fff; }
  footer { margin-top: 56px; padding-top: 16px; border-top: 1px solid var(--line); color: var(--muted); font-size: 0.9rem; text-align: center; }
  @media (max-width: 520px) { td:first-child { white-space: normal; } .shots img { width: 150px; } }
"""


def e(t):
    return html.escape(t, quote=True)


def page(t):
    up = t["up"]
    privacy = up + "privacy-policy.html" + ("#polski" if t["lang"] == "pl" else "#english")
    shots = "\n".join(f'    <img src="{up}img/{t["lang"]}/{s}.jpg" alt="{e(a)}" loading="lazy" width="360" height="720">'
                      for s, a in zip(SHOTS, t["shots_alt"]))
    groups = "\n".join(f'  <h3>{e(g)}</h3>\n  <ul class="features">\n' + "\n".join(f"    <li><b>{e(b)}</b> - {e(x)}</li>" for b, x in items)
                       + "\n  </ul>" for g, items in t["groups"])
    companion = "\n".join(f"      <tr><td>★ {e(a)}</td><td>{e(b)}</td></tr>" for a, b in t["companion"])
    nav = " ".join(f'<a href="#{a}">{e(b)}</a>' for a, b in t["nav"])
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['tagline'])}">
<link rel="icon" href="{up}img/head.png">
<meta property="og:title" content="Squirrel! mobile">
<meta property="og:description" content="{e(t['tagline'])}">
<meta property="og:image" content="https://aparatowo.github.io/Squirrel_Companion/img/feature.jpg">
<style>{STYLE}</style>
</head>
<body>
<main>
  <div class="lang"><a href="{t['other'][1]}" hreflang="{'pl' if t['lang'] == 'en' else 'en'}">{t['other'][0]}</a></div>
  <header>
    <div class="logo"><img class="emblem" src="{up}img/emblem.png" alt=""><img class="wordmark" src="{up}img/wordmark.png" alt="Squirrel!"></div>
    <p class="tagline">{e(t['tagline'])}</p>
    <p class="sub">{e(t['sub'])}</p>
    <a class="play" href="#test">{e(t['play'])}</a>
    <nav>{nav}</nav>
  </header>
  <div class="shots">
{shots}
  </div>

  <h2 id="features">{e(t['h_features'])}</h2>
{groups}

  <h2 id="companion">{e(t['h_companion'])}</h2>
  <p>{e(t['companion_intro'])}</p>
  <div class="table-wrap">
    <table>
{companion}
    </table>
  </div>

  <h2 id="nuts">{e(t['h_nuts'])}</h2>
  <div class="side"><img src="{up}img/{t['lang']}/nuts-hourglass.jpg" alt="{e(t['nuts_alt'])}" loading="lazy"><p>{e(t['nuts'])}</p></div>

  <h2 id="test">{e(t['h_test'])}</h2>
  <p>{e(t['test'])}</p>
  <p><a class="button" href="mailto:{MAIL}?subject=Squirrel!%20tester">{e(t['test_button'])}</a></p>
  <p class="note">{e(t['test_note'])} {MAIL}</p>

  <h2 id="privacy">{e(t['h_privacy'])}</h2>
  <p>{e(t['privacy'])}</p>
  <p><a href="{privacy}">{e(t['privacy_link'])}</a></p>

  <h2 id="cardputer">{e(t['h_cardputer'])}</h2>
  <p>{e(t['cardputer'])}</p>
  <a class="card" href="{CARDPUTER}"><img src="{up}img/head.png" alt=""><span><b>{e(t['cardputer_link'])}</b><br>{CARDPUTER}</span></a>
  <p class="note">{e(t['cardputer_repo'])} <a href="{CARDPUTER_REPO}">{CARDPUTER_REPO}</a></p>

  <h2 id="contact">{e(t['h_contact'])}</h2>
  <p>{e(t['contact'])} <a href="mailto:{MAIL}">{MAIL}</a></p>
  <p class="note">{e(t['medical'])}</p>

  <footer>{e(t['footer'])}</footer>
</main>
</body>
</html>
"""


for lang, t in T.items():
    out = os.path.join(ROOT, "index.html" if lang == "en" else os.path.join(lang, "index.html"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page(t))
print("ok")
