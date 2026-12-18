"""Render the bilingual Q&A pages (unit1-qa.html, unit2-qa.html, unit3-qa.html, unit4-qa.html)."""
import os
from qa_u1 import UNIT1
from qa_u2 import UNIT2
from qa_u3 import UNIT3
from qa_u4 import UNIT4

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;600'
         '&family=Cairo:wght@400;700&display=swap" rel="stylesheet">')

UNITS = [
    dict(out='unit1-qa.html', data=UNIT1, colour='#b03a26', ink='light-dark(#b03a26,#ffa08f)',
         title='Unit 1 Q&amp;A: Information Technology and Society', h1='IT and Society: Questions &amp; Answers',
         ar='الوحدة الأولى: تكنولوجيا المعلومات والمجتمع · أسئلة وأجوبة', kicker='Unit 1 · Book pages 4–32',
         notes='unit1-it-and-society-notes.html'),
    dict(out='unit2-qa.html', data=UNIT2, colour='#0b6e6e', ink='light-dark(#0b6e6e,#5fd1c9)',
         title='Unit 2 Q&amp;A: Cybersecurity', h1='Cybersecurity: Questions &amp; Answers',
         ar='الوحدة الثانية: الأمن السيبراني · أسئلة وأجوبة', kicker='Unit 2 · Book pages 33–54',
         notes='unit2-cybersecurity-notes.html'),
    dict(out='unit3-qa.html', data=UNIT3, colour='#2443a8', ink='light-dark(#2443a8,#8fa8ff)',
         title='Unit 3 Q&amp;A: Web Applications', h1='Web Applications: Questions &amp; Answers',
         ar='الوحدة الثالثة: تطبيقات الويب · أسئلة وأجوبة', kicker='Unit 3 · Book pages 55–74',
         notes='unit3-web-applications-notes.html'),
    dict(out='unit4-qa.html', data=UNIT4, colour='#7b2d8e', ink='light-dark(#7b2d8e,#d9a3ea)',
         title='Unit 4 Q&amp;A: Web and Media Design', h1='Web and Media Design: Questions &amp; Answers',
         ar='الوحدة الرابعة: تصميم الويب والوسائط · أسئلة وأجوبة', kicker='Unit 4 · Book pages 75–101',
         notes='unit4-web-media-design-notes.html'),
]

SCRIPT = """<script>
{
  const body = document.body;
  const langBtns = [...document.querySelectorAll('[data-lang]')];
  const setLang = (l) => {
    body.classList.toggle('only-en', l === 'en');
    body.classList.toggle('only-ar', l === 'ar');
    langBtns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
    try { localStorage.setItem('qa-lang', l); } catch (e) {}
  };
  langBtns.forEach(b => b.addEventListener('click', () => setLang(b.dataset.lang)));
  let saved = 'both';
  try { saved = localStorage.getItem('qa-lang') || 'both'; } catch (e) {}
  setLang(saved);
  const all = () => [...document.querySelectorAll('.qa details')];
  document.getElementById('openAll').addEventListener('click', () => all().forEach(d => d.open = true));
  document.getElementById('closeAll').addEventListener('click', () => all().forEach(d => d.open = false));
  const vipBtn = document.getElementById('vipOnly');
  vipBtn.addEventListener('click', () => {
    const on = vipBtn.getAttribute('aria-pressed') !== 'true';
    vipBtn.setAttribute('aria-pressed', String(on));
    document.querySelectorAll('.qa:not(.isvip)').forEach(q => q.hidden = on);
  });
}
</script>"""


def render(u, css, nav):
    n = 0
    vip_count = 0
    parts = []
    toc = []
    for li, (lesson_en, lesson_ar, sections) in enumerate(u['data'], 1):
        lid = f"lesson{li}"
        toc.append(f'<a href="#{lid}"><small>{lesson_en.split(" · ")[0]}</small><b>{lesson_en.split(" · ")[1]}</b>'
                   f'<span>{sum(len(s[2]) for s in sections)} questions</span></a>')
        parts.append(f'<section class="lessonqa" id="{lid}"><h2>{lesson_en}</h2>'
                     f'<p class="arh" dir="rtl" lang="ar">{lesson_ar}</p>')
        for sec_en, sec_ar, items in sections:
            parts.append(f'<div class="secqa"><h3>{sec_en} <span dir="rtl" lang="ar">{sec_ar}</span></h3>')
            for vip, qe, ae, qa, aa in items:
                n += 1
                vip_count += vip
                flag = ' <span class="flag">VIP</span>' if vip else ''
                parts.append(
                    f'<div class="qa{" isvip" if vip else ""}" id="q{n}"><div class="qn">Question {n}{flag}</div>'
                    f'<details class="en" lang="en"><summary>{qe}</summary><div class="a">{ae}</div></details>'
                    f'<details class="ar" dir="rtl" lang="ar"><summary>{qa}</summary><div class="a">{aa}</div></details></div>')
            parts.append('</div>')
        parts.append('</section>')

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{u['title']}</title>
{FONTS}
<style>
{css}
:root{{--unit:{u['colour']};--unitInk:{u['ink']}}}
</style>
</head>
<body>
{nav(u['out'])}
<header class="band hero">
  <div class="in">
    <div class="kicker">{u['kicker']}</div>
    <h1>{u['h1']}</h1>
    <p class="lead" dir="rtl" lang="ar" style="font-family:Cairo,Tahoma,sans-serif;text-align:right;max-width:none">{u['ar']}</p>
    <p class="lead">{n} questions covering every point of the unit, each in English and Arabic. Read the question, answer it in your head, then tap it to check. Questions with a <b>VIP</b> flag are the most important for the exam ({vip_count} of them). Want to read the lesson first? <a href="{u['notes']}" style="color:#fff">Open the study notes</a>.</p>
    <nav class="route">{''.join(toc)}</nav>
  </div>
</header>
<div class="bar" role="toolbar" aria-label="Question tools">
  <button type="button" data-lang="both" aria-pressed="true">English + عربي</button>
  <button type="button" data-lang="en" aria-pressed="false">English</button>
  <button type="button" data-lang="ar" aria-pressed="false">عربي</button>
  <span class="sp"></span>
  <button type="button" id="vipOnly" aria-pressed="false">VIP only</button>
  <button type="button" id="openAll">Show answers</button>
  <button type="button" id="closeAll">Hide answers</button>
</div>
<main class="band">
{''.join(parts)}
<footer class="part">Questions made from <i>Programming and Artificial Intelligence, 2nd Year, Part One</i> (Ministry of Education and Technical Education, Egypt). Includes answers to the book's worked examples, Try and Exercise questions.</footer>
</main>
{SCRIPT}
</body>
</html>
""", n


def build_qa(D, OUT, css, nav):
    for u in UNITS:
        page, n = render(u, css, nav)
        open(os.path.join(OUT, u['out']), 'w', encoding='utf-8').write(page)
        print(u['out'], n, 'questions')
