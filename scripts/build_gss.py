"""Render the seminar schedule and archive as standalone GitHub Pages files."""
import json
from datetime import date
from html import escape as e
from itertools import groupby

PROFILES = {
    'Munawar Ali': '../',
    'Heba Bou KaedBey': 'https://math.fsu.edu/~hboukaed/',
}


def organizer(name):
    if name in PROFILES:
        return f'<a href="{e(PROFILES[name])}">{e(name)}</a>'
    return e(name)


def dates(session):
    start = date.fromisoformat(session['date'])
    end = date.fromisoformat(session['end']) if 'end' in session else None
    month = start.strftime('%b' if end else '%B')
    result = f'<time datetime="{start}">{month} {start.day}</time>'
    if end:
        prefix = end.strftime('%b ') if end.month != start.month else ''
        result += f'–<time datetime="{end}">{prefix}{end.day}</time>'
    return result


def row(session, current):
    if session.get('event'):
        detail = f'<span class="event">{e(session["event"])}</span>'
    elif session.get('speaker'):
        detail = f'<strong>{e(session["speaker"])}</strong>'
    else:
        detail = 'To be announced' if current else 'No speaker listed'
    if session.get('preferred'):
        detail += f'<span class="session-note">Preferred day · {e(session["preferred"])}</span>'
    if session.get('note'):
        detail += f'<span class="session-note">{e(session["note"])}</span>'
    if session.get('title'):
        detail += f'<p class="talk-title">{e(session["title"])}</p>'
    if session.get('abstract'):
        label = 'Abstract for ' + session.get('title', session.get('speaker', session['date']))
        detail += (f'<details class="abstract"><summary aria-label="{e(label)}">Abstract</summary>'
                   f'<p>{e(session["abstract"])}</p></details>')
    return f'<tr><th scope="row">{dates(session)}</th><td>{detail}</td></tr>'


def schedule(term, current=False):
    sessions = term['sessions']
    days = [date.fromisoformat(s['date']) for s in sessions]
    if days != sorted(set(days)):
        raise ValueError(f'Dates must be unique and in order in {term["semester"]}')
    first = 'Week' if any('end' in s for s in sessions) else 'Date'
    meeting = f'<p class="meeting">{e(term["meeting"])}</p>' if term.get('meeting') else ''
    rows = '\n'.join(row(s, current) for s in sessions)
    return f'''{meeting}
    <table class="sessions">
      <caption>{e(term["semester"])} Graduate Student Seminar schedule</caption>
      <thead><tr><th scope="col">{first}</th><th scope="col">Speaker or event</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>'''


def current_page(term, email):
    names = ''.join(f'<li>{organizer(name)}</li>' for name in term['organizers'])
    return f'''
    <header class="seminar-intro">
      <div>
        <p class="eyebrow">{e(term["semester"])}</p>
        <h1>Graduate Student Seminar<span class="name-period">.</span></h1>
        <p class="lead">Graduate students in FSU’s Department of Mathematics present their research and give introductory talks in a low-pressure setting.</p>
        <a class="archive-link" href="archive.html">Previous semesters <span aria-hidden="true">→</span></a>
      </div>
      <img src="surface.svg" width="360" height="220" alt="">
    </header>
    <div class="seminar-columns">
      <section id="schedule">
        <h2>{e(term["semester"])} schedule</h2>
        {schedule(term, current=True)}
      </section>
      <aside>
        <section id="organizers">
          <h2>Organizers</h2>
          <ul class="organizers">{names}</ul>
        </section>
        <section>
          <h2>Give a talk</h2>
          <p>Interested in presenting? Email Munawar with your topic and preferred dates.</p>
          <a href="mailto:{e(email)}?subject=Graduate%20Student%20Seminar">{e(email)}</a>
        </section>
      </aside>
    </div>'''


def past_term(term):
    title = term['semester']
    slug = title.lower().replace(' ', '-')
    count = sum(bool(s.get('abstract')) for s in term['sessions'])
    note = f'<span>{count} abstract{"s" if count != 1 else ""}</span>' if count else ''
    return f'''
      <details class="term" id="{e(slug)}">
        <summary>{e(title)}{note}</summary>
        {schedule(term)}
      </details>'''


def archive_page(past):
    history = []
    for names, group in groupby(past, lambda t: t['organizers']):
        terms = list(group)
        period = terms[-1]['semester']
        if terms[-1] is past[-1]:
            period = 'Through ' + terms[0]['semester']
        elif len(terms) > 1:
            period += ' – ' + terms[0]['semester']
        history.append(f'<dt>{e(period)}</dt><dd>{" and ".join(organizer(n) for n in names)}</dd>')
    return f'''
    <header class="seminar-intro">
      <div>
        <p class="eyebrow">Graduate Student Seminar</p>
        <h1>Previous semesters<span class="name-period">.</span></h1>
        <p class="lead">Choose a semester to see its schedule. Open a talk’s abstract to read more.</p>
      </div>
    </header>
    <div class="seminar-columns">
      <section aria-label="Past seminar schedules">
        <div id="archive-search" hidden>
          <label for="query">Search speakers, titles and abstracts</label>
          <input id="query" type="search" autocomplete="off" placeholder="Name or topic">
          <p id="matches" role="status"></p>
        </div>
        {''.join(past_term(t) for t in past)}
      </section>
      <aside>
        <section id="organizers">
          <h2>Past organizers</h2>
          <dl>{''.join(history)}</dl>
        </section>
        <section>
          <h2>FSU records</h2>
          <p>Earlier schedules and talk abstracts are also available in the original FSU archives.</p>
          <ul class="organizers">
            <li><a href="https://math.fsu.edu/~hboukaed/gss.html">Seminar schedules</a></li>
            <li><a href="https://math.fsu.edu/~hboukaed/gsstalks.html">Titles and abstracts</a></li>
          </ul>
        </section>
      </aside>
    </div>'''


def build_seminar(folder, base, email):
    current, *past = json.loads((folder / 'schedule.json').read_text())
    pages = [
        ('index.html', current['semester'], current_page(current, email)),
        ('archive.html', 'Previous semesters', archive_page(past)),
    ]
    for filename, label, body in pages:
        nav = ''.join(
            f'<a href="{path}"' + (' aria-current="page"' if path == filename else '') + f'>{e(name)}</a>'
            for path, name, _ in pages
        )
        canonical = base if filename == 'index.html' else base + filename
        archive_js = '<script src="archive.js" defer></script>' if filename == 'archive.html' else ''
        html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(label)} | Graduate Student Seminar | FSU Mathematics</title>
  <meta name="description" content="{e(label)} · Graduate Student Seminar schedules and speakers at Florida State University’s Department of Mathematics.">
  <meta name="theme-color" content="#193780">
  <link rel="canonical" href="{e(canonical)}">
  <link rel="icon" type="image/svg+xml" href="../favicon.svg">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="seminar.css">
  <script src="../site.js" defer></script>
  {archive_js}
</head>
<body class="seminar">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="./" aria-label="Graduate Student Seminar home">GSS<span>MATHEMATICS · FLORIDA STATE UNIVERSITY</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-navigation" hidden>Menu <span aria-hidden="true">☰</span></button>
      <nav class="main-navigation" id="main-navigation" aria-label="Seminar navigation">
        {nav}<a href="#organizers">Organizers</a><a href="../">Munawar Ali <span aria-hidden="true">↗</span></a>
      </nav>
    </div>
  </header>
  <main class="container" id="main">{body}</main>
  <footer class="site-footer">
    <div class="container seminar-footer">
      <div><a class="footer-name" href="./">Graduate Student Seminar</a><p>Department of Mathematics · Florida State University</p></div>
      <a href="mailto:{e(email)}">{e(email)}</a>
    </div>
  </footer>
</body>
</html>
'''
        (folder / filename).write_text('\n'.join(line.rstrip() for line in html.split('\n')))
