# Saint of the Day — Plan

**Recipients:** set in the scheduled routine's prompt, not stored in this repository (sent with Outlook, through the Microsoft 365 connector)
**Schedule:** every day at about 5:00 AM Eastern (the routine starts at 4:50 AM so the email is ready by 5)
**Started:** 2026-11-01, Solemnity of All Saints

## How to choose the saint
1. **Today's saint first.** If a saint has a feast or memorial today (General Roman Calendar, U.S. proper), and is not already in `SAINTS_LOG.md`, choose them.
2. **Feasts with no single saint** (All Souls, Marian feasts, Sundays, Advent/Lent weekdays): choose a saint linked to that feast (e.g. All Souls → St. Odilo of Cluny), or a saint from the *Open-day pool*.
3. **Never repeat.** Every name in `SAINTS_LOG.md` is off limits.
4. **Variety.** Mix eras (Apostolic, Patristic, Medieval, Modern), regions, and states of life (martyrs, religious, clergy, laity, married, young).
5. Don't use a pool saint on an open day if their own feast is less than 30 days away. Save them for that day.

## The format: the saint's life, and the saint's own words (from 2026-12-08)
The Saint of the Day is for **learning the saint's life and hearing their writings**. Each day has two parts:
- **The entry** (`saints/entries/<date>-<slug>.html`): the life, told as a story. It is the "His Life" / "Her Life" tab on the web page, and the body of the email.
- **The writings** (`saints/writings/<date>-<slug>.html`): 5–8 minutes of the saint's own words. It is the "In His Own Words" / "In Her Own Words" tab. Rules below.

The worked example is St. Ambrose: `saints/entries/2026-12-07-ambrose.html` and `saints/writings/2026-12-07-ambrose.html`.

## Required sections in each entry (in this order, with these `<h3>` titles)
1. `<h2>` Name, then `<p><em>`titles and feast`</em></p>` (e.g. *Bishop of Milan, Doctor of the Church. Memorial: December 7*).
2. **Painting**: a Wikimedia Commons painting or icon, with artist and title. Outlook can't show images, so the email opens with a link to the day's web page, where the painting is shown.
3. **At a Glance**: `<ul class="glance">` of 4–6 lines: Born (date, or "c."; place), Died (date, place, how), the office or state of life that defines them (Bishop, Martyr, Foundress…), Doctor/Patron if any, and **"Read him for:" / "Read her for:"** naming what is worth reading by them.
4. **His Life** / **Her Life**: the biography as a story, not a list. 4–7 short chapters, each an `<h4>` with a vivid title (a phrase or a quotation from the life, e.g. *"Ambrose, Bishop!"*), each 1–2 paragraphs, about 600–900 words in all. Follow the life in order from birth to death: family and upbringing, conversion or call, the work they are known for, the crisis or trial that tested them, and the death. Quote the saint and those who knew them where the sources allow. Every fact still gets its note.
5. **Through …'s Eyes** (e.g. *Through Augustine's Eyes*): 2–3 short `<blockquote>`s from someone who knew the saint or wrote of them soon after (a disciple, biographer, the acts of their martyrdom, a canonization witness), each with a one-line lead-in. If no such witness exists, leave the section out.
6. **Read More of Him** / **Read More of Her**: `<ul class="works">` of 3–5 of their works (or the best early life of them), each with a one-line description. Every item links to a free online text through its note.
7. **Pray with Him** / **Pray with Her**: Use ONLY prayers from the Church's treasury, quoted exactly and with their source: the saint's Collect from the Roman Missal, Liturgy of the Hours texts, approved litanies or novenas, traditional prayers (Memorare, Anima Christi, etc.), or prayers or hymns the saint wrote. **Never write an original prayer.** If no approved prayer can be verified, suggest lectio divina on the saint's own words or a traditional prayer instead. End with a one-line **Practice** drawn from the life or the writings.
8. **Today's Takeaway**: one line, preferably the saint's own words, then `St. <Name>, pray for us.`
9. **Sources**: `<h3>Sources</h3><ol>…</ol>`, by the rules under "Sources (footnotes)" below.

Margin notes (`[[anchor words::note]]`) may be used in the life (about 4–8), for people, places, offices and terms a reader may not know (catechumen, Arian, the empress Justina). On the web page they sit under their paragraph; the email shows only the anchor words. Same rules as in `FATHERS_PLAN.md`. The old Catechesis / Apologetics / Theology sections and the single "Famous Excerpt" are retired: the story and the writings carry that teaching.

## In His Own Words / In Her Own Words tab
`saints/writings/<date>-<slug>.html`, in the same layout as a Church Fathers file (`FATHERS_PLAN.md`, "Format"):
- `<h2>In His Own Words</h2>` (or `In Her Own Words`; see below for saints who wrote nothing), then `<p><em>`a byline naming the kinds of writing (e.g. *St. Ambrose of Milan: a letter, a funeral sermon, a catechesis and a hymn*)`</em></p>`, then a footnoted headnote paragraph of 2–4 sentences on how the saint wrote and what follows.
- **3–5 passages, about 1,100–1,800 words in all** (5–8 minutes; the page shows the reading time). Choose them to **follow the life**: each passage should match a chapter of the story (the call, the work, the trial, a friendship or loss, the teaching they are remembered for). Prefer their best-known and most personal texts: letters, sermons, prayers, spiritual writings, hymns or poems.
- Each passage is an `<h3>` (`1 · <a title in plain words>`), then `<p class="lead-in">` one or two sentences giving the work, the date if known, who it was for and where it falls in the life, with a note; then the text, **verbatim**, in paragraphs, keeping the source's section numbers and putting Scripture references in square brackets (e.g. `[Matthew 26:26]`). Cut only at sentence boundaries; mark an internal cut with `…`.
- Verse (hymns, poems) goes in `<p class="verse">` with `<br>` between lines. If the only public-domain text is in Latin or another language, give it as it stands and put a literal rendering in a margin note on the first line, marked "A literal rendering:".
- **Margin notes**, about 5–8, by the rules in `FATHERS_PLAN.md`.
- Use public-domain or freely posted translations (New Advent, CCEL via EWTN, vatican.va, archive.org scans, the Office of Readings). Footnote each passage, and end with `<h3>Sources</h3><ol>…</ol>`, with text-fragment links landing on the passage. Run `check_sources.py` on this file too.
- **Saints who left no writings** (St. Anne, many martyrs, early popes): title the tab `<h2>Words About Him</h2>` or `<h2>Words About Her</h2>` and use the earliest texts about them instead: the acts or passion of their martyrdom, an early life, a Father's sermon on their feast, the Office of Readings for the day.
- Don't use a passage already listed in `FATHERS_LOG.md`.

## Sources (footnotes)
**One note per passage.** Every fact, date, quotation, prayer, and image gets a numbered note. In the email the marker is plain text `[n]`, since Outlook strips `<sup>`. Each note cites ONE specific passage, so a source used for three facts gets three notes. Reuse a number only for the identical passage. End the email with `<h3>Sources</h3><ol>…</ol>`, one `<li>` per note in order: author, *title*, location (chapter, no., or topic), and a link that **lands on the passage**:
   - **Web pages:** add a text fragment, `URL#:~:text=<exact phrase>`. Build it with `python3 saints/tools/check_sources.py --link URL "exact phrase"`. Copy the phrase from the page's own wording, 3–10 words, all inside one paragraph.
   - **PDFs:** `URL#page=N`.
   - **archive.org scans:** `https://archive.org/details/<id>/page/n<N>/mode/1up?q=%22<phrase>%22`.
   - **Sites where fragments don't work:** ccel.org (use ewtn.com/catholicism/library for the same texts) and archive.org `stream/…djvu.txt` pages.
   - Run `python3 saints/tools/renumber_notes.py <entry> <print notes>` so the notes run in reading order.
   - Run `python3 saints/tools/check_sources.py <entry>` before sending. Every line must say `ok`.
   - Prefer primary and Church sources (vatican.va, the Roman Missal, the Liturgy of the Hours, the saint's own writings, the Catholic Encyclopedia at newadvent.org).
   - Cut any claim you can't source. Where sources disagree, say so and cite each.
   - On the web page, the builder turns markers into superscript links and adds ↩ back-links.

## Church Fathers tab
Each day page also has a **Church Fathers** tab: a 5–10 minute reading from one or more Fathers, on the next topic in a fixed syllabus that is independent of the saint. The rules, the file format and the syllabus are in `FATHERS_PLAN.md`. The running history of topics and passages is in `FATHERS_LOG.md`, which is never shown on the page. Write `saints/fathers/<date>-<topic-slug>.html`, check it with `check_sources.py`, and pass it to `build_page.py --fathers`. If the file for today already exists (prepared in advance), use it.

Both tabs carry **margin notes** (glosses on names, terms and ideas in the old texts), with an on/off switch that remembers the reader's choice. Write them as you write each reading; the rules and syntax are in the "Margin notes" section of `FATHERS_PLAN.md` and `SUMMA_PLAN.md`.

## Summa tab
Each day page also has a **Summa** tab: the next article of the *Summa Theologiae*, in order from I, q.1, a.1 through the Supplement and Appendices, with a public-domain image that fits the topic. The rules are in `SUMMA_PLAN.md` and the history is in `SUMMA_LOG.md`. Generate the file with `saints/tools/summa_article.py` and pass it to `build_page.py --summa`.

## Website (GitHub Pages)
- **Hosting:** GitHub Pages publishes the folder `saints/site` whenever the `daily` branch is pushed. `.github/workflows/pages.yml` does this, and there is no build step. Every push to `daily` redeploys the site in about a minute.
- **Pages:**
  - `index.html`: today's saint, with an archive of all saints
  - `days/<slug>.html`: one page per day
  - `print/<slug>.pdf`: the pocket edition for each day
  - `404.html`: page not found
- **Site URL:** https://tquayledls.github.io/ama-et-doce/. Each email links to that day's own page, `https://tquayledls.github.io/ama-et-doce/days/<slug>.html`, which never changes. The home page always shows the newest saint.
- **Each day:**
  1. Build the day page with `python3 saints/tools/build_page.py … --life-tab "His Life" --writings saints/writings/<date>-<slug>.html --fathers saints/fathers/<file>.html --summa saints/summa/<file>.html` (to `saints/pages/`; use `"Her Life"` for a woman) and the PDF with `build_print.py` (to `saints/print/`). The tabs are, in order: His Life, In His Own Words, Church Fathers, Summa.
  2. Add the log row.
  3. Run `python3 saints/tools/build_site.py`. It rebuilds `saints/site/` (index, days, PDFs) and `saints/artifact/index.html`.
  4. Commit and push. That deploys the site.
- The claude.ai shared page is retired. Do not publish artifacts for new days.

## Pocket print edition (4 × 6 in PDF)
- Write `saints/print/YYYY-MM-DD-<slug>.notes.html`: an `<ol>` with one `<li>` per footnote number in the entry, in the same order. Each one is the WRITTEN citation only, with no web addresses, in Chicago note style: author, *title*, edition and publisher or date, then chapter, section, no., or page. After the full form add ` || ` and a short form to use on later citations, for example `Gildas, "St. Bernard of Clairvaux."`. The builder adds "Ibid." for back-to-back repeats.
- Cite the underlying written work, not the website. Examples: the Office of Readings and its Latin edition, not the site that posted it; the Roman Missal, not a parish page; Dante's *Paradiso*, not Wikipedia.
- Write `saints/print/YYYY-MM-DD-<slug>.writings-notes.html` the same way, one `<li>` per footnote in the writings file.
- Build with `python3 saints/tools/build_print.py` (same metadata flags as the page builder, plus `--notes`, `--writings saints/writings/<date>-<slug>.html --writings-notes saints/print/<date>-<slug>.writings-notes.html` and `--out saints/print/YYYY-MM-DD-<slug>.pdf`). It sets real footnotes at the foot of each page, with the painting on the title page and red rubrics. The writings print as one section before "Pray with Him"; margin notes are left out on paper.

## The email
- **Body:** the output of `python3 saints/tools/email_html.py saints/entries/<date>-<slug>.html` (the entry with margin-note markers reduced to their anchor words). Never send the raw entry.
- Open with the link to the day's page. Under it, add `<p>In His Own Words: <a href="https://tquayledls.github.io/ama-et-doce/days/<slug>.html#writings"><titles of the passages, e.g. a letter to Theodosius, a hymn></a> (about N min)</p>` (use "In Her Own Words" / "Words About Him" to match the tab).

Then, under the page link, add `<p>From the Church Fathers: <a href="https://tquayledls.github.io/ama-et-doce/days/<slug>.html#fathers"><Topic></a> (<Father(s)>, about N min)</p>`.

Then add `<p>Summa Theologiae: <a href="https://tquayledls.github.io/ama-et-doce/days/<slug>.html#summa"><Article title></a> (<I, q.1, a.1>)</p>`.

Subject line format: `Saint of the Day — <Month D>: <Saint Name>`

## Draft calendar (adjust as needed)
| Date | Planned saint | Note |
|------|---------------|------|
| Nov 1 | St. Bernard of Clairvaux | All Saints. Bernard's All Saints sermon ✅ |
| Nov 2 | St. Odilo of Cluny | All Souls. Odilo set up the commemoration (after 1030, per the Catholic Encyclopedia) ✅ |
| Nov 3 | St. Martin de Porres | Memorial ✅ |
| Nov 4 | St. Charles Borromeo | Memorial ✅ |
| Nov 5 | St. Irenaeus of Lyons | Open day ✅ |
| Nov 6 | St. Justin Martyr | Open day ✅ |
| Nov 7 | St. Willibrord | Traditional feast |
| Nov 8 | St. Elizabeth of the Trinity | Feast |
| Nov 9 | St. Athanasius | Lateran Basilica dedication. Open day ✅ |
| Nov 10 | St. Leo the Great | Memorial ✅ |
| Nov 11 | St. Martin of Tours | Memorial ✅ |
| Nov 12 | St. Josaphat | Memorial ✅ |
| Nov 13 | St. Frances Xavier Cabrini | Memorial (U.S.) ✅ |
| Nov 14 | St. John Henry Newman | Open day ✅ |
| Nov 15 | St. Albert the Great | Optional memorial ✅ |
| Nov 16 | St. Gertrude the Great | Optional memorial ✅ |
| Nov 17 | St. Elizabeth of Hungary | Memorial ✅ |
| Nov 18 | St. Rose Philippine Duchesne | Optional memorial (U.S.) ✅ |
| Nov 19 | St. Thomas Aquinas | Open day ✅ |
| Nov 20 | St. Robert Bellarmine | Open day ✅ |
| Nov 21 | St. Anne | Presentation of Mary ✅ |
| Nov 22 | St. Cecilia | Memorial ✅ |
| Nov 23 | St. Columban | Optional memorial |
| Nov 24 | St. Andrew Dung-Lac | Memorial ✅ |
| Nov 25 | St. Catherine of Alexandria | Optional memorial ✅ |
| Nov 26 | St. Augustine of Hippo | Thanksgiving (U.S.). Open day ✅ |
| Nov 27 | St. Thomas More | Open day ✅ |
| Nov 28 | St. Catherine of Siena | Open day ✅ |
| Nov 29 | St. John the Baptist | First Sunday of Advent | ✅
| Nov 30 | St. Andrew the Apostle | Feast ✅ |
| Dec 1 | St. Edmund Campion | Apologist and martyr ✅ |
| Dec 2 | St. Cyril of Jerusalem | Open day (catechetical lectures) ✅ |
| Dec 3 | St. Francis Xavier | Memorial ✅ |
| Dec 4 | St. John Damascene | Optional memorial ✅ |
| Dec 5 | St. Sabbas | Traditional feast ✅ |
| Dec 6 | St. Nicholas | Optional memorial ✅ |
| Dec 7 | St. Ambrose | Memorial ✅ |
| Dec 8 | St. Bernadette Soubirous | Immaculate Conception ("I am the Immaculate Conception") ✅ |
| Dec 9 | St. Juan Diego | Optional memorial ✅ |
| Dec 10 | St. Hilary of Poitiers | Open day ✅ |
| Dec 11 | St. Damasus I | Optional memorial ✅ |
| Dec 12 | St. Kateri Tekakwitha | Our Lady of Guadalupe (Patroness of the Americas) ✅ |
| Dec 13 | St. Lucy | Memorial ✅ |
| Dec 14 | St. John of the Cross | Memorial ✅ |
| Dec 15 | St. Ephrem the Syrian | Open day (Advent) ✅ |
| Dec 16 | St. Jerome | Open day (Advent; O Sapientia) ✅ |
| Dec 17 | St. Francis de Sales | Open day (Advent weekday) ✅ |
| Dec 18 | St. Anselm of Canterbury | Open day (Advent weekday; Proslogion, Cur Deus Homo) ✅ |
| Dec 19 | St. John Chrysostom | Open day (Advent weekday; feast Sep 13) ✅ |
| Dec 20 | St. Patrick | Open day (Advent Sunday; feast Mar 17). The Confession ✅ |
| Dec 21 | St. Peter Canisius | Optional memorial (Monday of the Fourth Week of Advent); Jesuit catechist and Doctor of the Church ✅ |
| Dec 22 | St. Thérèse of Lisieux | Open day (Advent weekday; feast Oct 1). Story of a Soul ✅ |
| Dec 23 | St. John of Kanty | Optional memorial; Kraków professor and patron of Poland ✅ |
| Dec 24 | St. Francis of Assisi | Open day (Christmas Eve); the crib at Greccio ✅ |
| Dec 25 | St. Gregory Nazianzen | Christmas Day; preacher of Oration 38 on the Birthday of Christ; Doctor of the Church ✅ |
| Dec 26 | St. Stephen | Feast; deacon and first martyr ✅ |
| Dec 27 | St. John the Apostle and Evangelist | Feast; the disciple whom Jesus loved, author of the Fourth Gospel ✅ |
| Dec 28 | The Holy Innocents | Feast; the children of Bethlehem killed by Herod ✅ |
| Dec 29 | St. Thomas Becket | Feast; Archbishop of Canterbury and martyr, killed in his cathedral ✅ |
| Dec 30 | St. Gregory the Great | Open day (Sixth Day in the Octave of Christmas); Pope and Doctor, the Pastoral Rule ✅ |
| Dec 31 | Pope St. Sylvester I | Optional memorial (Seventh Day in the Octave of Christmas); pope in the age of Constantine and Nicaea ✅ |
| Jan 1 | The Blessed Virgin Mary, Mother of God | Solemnity of Mary, the Holy Mother of God; Theotokos ✅ |
| Jan 2 | St. Basil the Great | Memorial (with St. Gregory Nazianzen); monk and Bishop of Caesarea, Doctor of the Church ✅ |
| After Jan 2 | Follow the rules above | Extend this table when it runs low |

## Open-day pool (use when the day has no unused saint)
Ignatius of Antioch, Polycarp, Clement of Rome, Cyprian, Hilary of Poitiers, Basil the Great, Gregory Nazianzen, Gregory of Nyssa*, John Chrysostom, Jerome, Ephrem, Benedict, Scholastica, Gregory the Great, Bede, Anselm, Dominic, Francis of Assisi, Clare, Anthony of Padua, Bonaventure, Teresa of Ávila, Ignatius of Loyola, Francis de Sales, Philip Neri, Vincent de Paul, Alphonsus Liguori, Louis de Montfort, Thérèse of Lisieux, Bernadette, Faustina, Maximilian Kolbe, Teresa Benedicta of the Cross (Edith Stein), Pio of Pietrelcina, Josemaría Escrivá, John Paul II, Gianna Beretta Molla, Pier Giorgio Frassati, Carlo Acutis, Louis & Zélie Martin, Elizabeth Ann Seton, John Neumann, Katharine Drexel, Damien of Molokai, Junípero Serra, Isaac Jogues, Paul Miki, Charles Lwanga, Josephine Bakhita, Rose of Lima, Kateri Tekakwitha, Thomas Becket, John Fisher, Joan of Arc, Monica, Patrick, Boniface, Cyril & Methodius.
(*Gregory of Nyssa is venerated as a saint, though he has no memorial on the Roman calendar.)
