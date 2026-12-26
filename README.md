# Munawar Ali · Academic website

An accessible, responsive academic website built with static HTML, CSS, and a small amount of JavaScript. GitHub Pages publishes the repository root from `main`.

- Website: <https://munawarali93.github.io/website/>
- Repository: <https://github.com/munawarali93/website>

## Pages

About, Publications, Teaching, Talks, Awards, Grants, Schools, a printable Curriculum Vitae, and the [Graduate Student Seminar](gss/index.html) with its [semester archive](gss/archive.html). All page content and navigation are available without JavaScript. JavaScript enhances the mobile menu, adds the CV print button, and enables seminar searches.

## Edit content

Repeated academic records are maintained in `content.json`. Page introductions and the shared layout are in `scripts/build_site.py`. After editing either source, regenerate the HTML:

```sh
python3 scripts/build_site.py
```

The generated HTML is committed, so hosting needs no Python runtime, package installation, or build step. Edit `styles.css` for visual changes and `site.js` for interactions. Local assets use relative paths so the site works under `/website/`.

### Graduate Student Seminar

Edit `gss/schedule.json` and run the same build command. The first semester appears at `/website/gss/`. The remaining semesters appear in the archive, newest first. To start another semester, insert it at the top. Set the meeting details and organizers there. Add verified organizer links in `PROFILES` in `scripts/build_gss.py`.

Each session has an ISO date. Add `speaker`, `title`, and `abstract` as they become available. Use `event` for a closure or a special meeting and `note` for a time or room change. A week can include an `end` date and a `preferred` weekday. Only entries with an abstract display the expandable control.

The [FSU Spring 2027 calendar](https://www.registrar.fsu.edu/spring-2027-academic-calendar) sets the term dates. The four schedules for Spring 2025 through Fall 2026 came from the organizers’ Word files. Earlier dates and abstracts came from the [Munawar Ali](https://www.math.fsu.edu/~mali/gss.html) and [Heba Bou KaedBey](https://math.fsu.edu/~hboukaed/gss.html) FSU archives. The latter has the complete [Fall 2024 talk details](https://math.fsu.edu/~hboukaed/gsstalks.html).

## Preview locally

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Visit <http://localhost:8000>. Stop the server with Ctrl+C.

## Publish

```sh
python3 scripts/build_site.py
git add content.json scripts/build_site.py scripts/build_gss.py *.html styles.css site.js favicon.svg assets gss README.md
git commit -m "Update academic website"
git push origin main
```

GitHub Pages automatically publishes the update after the deployment succeeds.

## Sources and editorial choices

- Biography, course history, talks, awards, grants, schools, profile links, and the original photograph: [previous Google Site](https://sites.google.com/view/munawarali/homepage), reviewed October 6, 2026.
- The local CV provided the original education, appointments, research interests, technical skills, and workshops. The December 2026 CV supplied the updated education dates, mentoring and service roles, JMM travel grant and presentation, and the [Volterra preprint](https://arxiv.org/abs/2611.31967).
- KCAMS is the institution name explicitly confirmed by the owner. The original CV uses an older/different name.
- Publication metadata was checked against arXiv and publisher records where available. The two 2024 articles list Javed Hussain before Munawar Ali, consistent with the Google Site and publication records.
- The 2026 SLMath school dates follow the [official event page](https://www.slmath.org/summer-schools/1136): June 22–July 2.
- The university email uses `ma22bm@fsu.edu`; this corrects the mismatched mail link on the previous site.
- The public CV is an HTML page with print styles. The original PDF remains ignored and is not deployed; home address, personal phone number, and referees' contact details are not included in the public pages.
- Dates and roles are a snapshot as of December 2026. Update `content.json` when appointments or teaching assignments change.
