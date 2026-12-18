import json, html, os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(D)  # repo root
css = open(os.path.join(D, 'style.css'), encoding='utf-8').read()
import sys
sys.path.insert(0, D)
UNITS_NAV = [
    (1, 'Information Technology and Society', 'تكنولوجيا المعلومات والمجتمع', '#b03a26',
     'unit1-it-and-society-notes.html', 'unit1-qa.html'),
    (2, 'Cybersecurity', 'الأمن السيبراني', '#0b6e6e',
     'unit2-cybersecurity-notes.html', 'unit2-qa.html'),
    (3, 'Web Applications', 'تطبيقات الويب', '#2443a8',
     'unit3-web-applications-notes.html', 'unit3-qa.html'),
    (4, 'Web and Media Design', 'تصميم الويب والوسائط', '#7b2d8e',
     'unit4-web-media-design-notes.html', 'unit4-qa.html'),
]

NAV_JS = """<script>
{
  const m = document.querySelector('.topnav .menu');
  if (m) {
    document.addEventListener('click', e => { if (m.open && !m.contains(e.target)) m.open = false; });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && m.open) { m.open = false; m.querySelector('summary').focus(); } });
  }
}
</script>"""


def nav(current):
    here = ''
    groups = []
    for n, en, ar, colour, notes, qa in UNITS_NAV:
        links = []
        for href, label, arl in ((notes, 'Study notes', 'الملخص'), (qa, 'Q&amp;A', 'أسئلة وأجوبة')):
            cur = href == current
            if cur:
                here = f'Unit {n} · ' + ('Notes' if href == notes else 'Q&amp;A')
            links.append(f'<a href="{href}"{' class="on" aria-current="page"' if cur else ''}>{label}<span lang="ar">{arl}</span></a>')
        groups.append(f'<div class="ugroup{' cur' if current in (notes, qa) else ''}" style="--u:{colour}">'
                      f'<div class="uhead"><small>Unit {n}</small><b>{en}</b><span dir="rtl" lang="ar">{ar}</span></div>'
                      f'<div class="ulinks">{"".join(links)}</div></div>')
    here_html = f'<span class="here">{here}</span>' if here else ''
    return (f'<nav class="topnav" aria-label="Site"><a class="home" href="index.html">Programming &amp; AI notes</a>{here_html}'
            f'<details class="menu"><summary>All units <span aria-hidden="true">▾</span></summary>'
            f'<div class="panel">{"".join(groups)}</div></details></nav>{NAV_JS}')

imgs = json.load(open(os.path.join(D, 'imgs.json')))

G1 = [
 ("Information technology (IT)", "Using computers and networks to handle information", "تكنولوجيا المعلومات"),
 ("ENIAC / vacuum tube", "An early computer / the part early computers used", "إنياك / الصمام المفرغ"),
 ("Cloud computing", "IT delivered as a service over the Internet", "الحوسبة السحابية"),
 ("Moore's Law", "Transistors per chip double about every two years", "قانون مور"),
 ("Transistor", "A tiny switch on a chip", "الترانزستور"),
 ("Quantum tunneling", "Electrons slipping through barriers in tiny circuits", "النفق الكمّي"),
 ("Leakage current", "Current escaping by accident", "تسرّب التيار"),
 ("Parallel processing", "Many processor cores working at once", "المعالجة المتوازية"),
 ("SNS", "Services to connect, post and share", "شبكات التواصل الاجتماعي"),
 ("E-commerce (EC)", "Buying and selling over the Internet", "التجارة الإلكترونية"),
 ("Remote work", "Working from home or elsewhere via the Internet", "العمل عن بُعد"),
 ("Online learning", "Classes and materials over the Internet", "التعلم عبر الإنترنت"),
 ("Cashless payment", "Paying with e-money, QR codes or cards", "الدفع غير النقدي"),
 ("Autonomous driving", "AI drives a vehicle without a human", "القيادة الذاتية"),
 ("Edge computing", "Processing data instantly on the device itself", "الحوسبة الطرفية"),
 ("AR (Augmented Reality)", "Digital information on top of the real world", "الواقع المعزز"),
 ("VR (Virtual Reality)", "Immersion in a computer-made virtual space", "الواقع الافتراضي"),
 ("Quantum computing", "Quantum mechanics to speed up very hard calculations", "الحوسبة الكمّية"),
 ("Artificial Intelligence (AI)", "Computers performing intelligent human behaviour", "الذكاء الاصطناعي"),
 ("Machine learning", "Learning patterns from data to predict and judge", "تعلم الآلة"),
 ("Deep learning", "Machine learning with neural networks and big data", "التعلم العميق"),
 ("Neural network", "A brain-like system of connected parts", "الشبكة العصبية"),
 ("Generative AI", "AI that creates new text, images, audio", "الذكاء الاصطناعي التوليدي"),
 ("Hallucination", "AI output that sounds right but is false", "الهلوسة"),
 ("Recommendation system", "Predicts what you like from past behaviour", "نظام الترشيح (التوصية)"),
 ("Voice assistant", "Understands spoken commands and does them", "المساعد الصوتي"),
 ("Machine translation", "Automatic translation by AI", "الترجمة الآلية"),
 ("Face recognition", "Detecting and identifying faces", "التعرف على الوجه"),
 ("Image-diagnosis AI", "Finds diseases in X-ray and CT images", "التشخيص بالصور بالذكاء الاصطناعي"),
 ("Predictive maintenance", "Predicting failures before they happen", "الصيانة التنبؤية"),
 ("Training data", "The data an AI learns from", "بيانات التدريب"),
 ("Black-box problem", "Unclear how the AI reached its judgment", "مشكلة الصندوق الأسود"),
 ("Algorithmic bias", "Unfair AI results caused by biased data", "التحيز الخوارزمي"),
 ("Proxy variable", "A variable that indirectly stands for another attribute", "المتغير البديل"),
 ("Privacy", "Control over your personal data", "الخصوصية"),
 ("Explainable AI (XAI)", "Lets humans understand why an AI decided", "الذكاء الاصطناعي القابل للتفسير"),
 ("Responsibility", "Who answers when AI is wrong", "المسؤولية"),
 ("Fairness", "No unjust discrimination", "العدالة / الإنصاف"),
 ("Transparency", "Showing clearly how the AI decides", "الشفافية"),
 ("Privacy protection", "Handling personal information properly", "حماية الخصوصية"),
 ("Accountability", "Being answerable for the AI's decisions", "المساءلة"),
]
G2 = [
 ("Cybersecurity", "Protecting computers, networks and data from attacks", "الأمن السيبراني"),
 ("Cryptography / Encryption", "Scrambling data so only the right person can read it", "التشفير"),
 ("Decryption", "Turning scrambled data back to readable form", "فك التشفير"),
 ("HTTPS", "HTTP + TLS encryption; the padlock in the browser", "بروتوكول نقل النص التشعبي الآمن"),
 ("TLS handshake", "The first steps that set up a secure connection", "مصافحة TLS (خطوات بدء الاتصال الآمن)"),
 ("Common-key (symmetric) cryptography", "One shared key locks and unlocks; fast", "التشفير بالمفتاح المشترك (المتماثل)"),
 ("Public-key (asymmetric) cryptography", "Public key locks, private key unlocks; safe for sharing keys", "التشفير بالمفتاح العام (غير المتماثل)"),
 ("Private key", "Secret key only the owner has", "المفتاح الخاص"),
 ("Digital certificate", "Electronic ID that proves a site is genuine", "الشهادة الرقمية"),
 ("Certificate Authority (CA)", "Trusted organization that issues certificates", "جهة إصدار الشهادات"),
 ("Digital signature", "Detects changes and proves who sent the data", "التوقيع الرقمي"),
 ("Non-repudiation", "The sender cannot deny sending the data", "عدم الإنكار"),
 ("Authentication", "Checking who the user really is", "المصادقة / التحقق من الهوية"),
 ("Multi-factor authentication (MFA)", "Using 2+ different factors to log in", "المصادقة متعددة العوامل"),
 ("Knowledge / Possession / Biometric", "Something you know / have / are", "المعرفة / الحيازة / القياسات الحيوية"),
 ("One-time password (OTP)", "A code that works only once", "كلمة مرور لمرة واحدة"),
 ("Eavesdropping", "Secretly listening to or reading communication", "التنصّت"),
 ("Tampering", "Changing data without permission", "التلاعب بالبيانات"),
 ("Impersonation", "Pretending to be someone else", "انتحال الشخصية"),
 ("Firewall", "Gate that allows or blocks traffic by rules", "جدار الحماية"),
 ("VPN", "Encrypted tunnel over the Internet", "الشبكة الافتراضية الخاصة"),
 ("DMZ", "Separate zone for public-facing servers", "المنطقة منزوعة السلاح"),
 ("Perimeter", "The old inside/outside border of a network", "المحيط / حدود الشبكة"),
 ("Defense in depth", "Many layers of protection", "الدفاع متعدد الطبقات (الدفاع في العمق)"),
 ("Zero trust", "Trust nobody, verify every access", "انعدام الثقة"),
 ("Endpoint", "A user device: PC, phone, laptop", "الجهاز الطرفي"),
 ("Malware / Ransomware", "Harmful software / software that locks files for money", "البرمجيات الخبيثة / برامج الفدية"),
 ("Security incident", "A security problem that causes real damage", "الحادث الأمني"),
 ("Containment", "Stopping the damage from spreading", "الاحتواء"),
 ("Eradication", "Removing the cause of the incident", "الاستئصال / إزالة السبب"),
 ("Recovery", "Returning systems to normal", "الاستعادة / التعافي"),
 ("Prevention of recurrence", "Making sure it does not happen again", "منع التكرار"),
 ("Risk", "Chance of a future problem and its damage", "الخطر / المخاطرة"),
 ("Impact", "How much damage if it happens", "التأثير"),
 ("Likelihood", "How probable it is to happen", "الاحتمالية / الأرجحية"),
]
G3 = [
 ("Web application", "An app you use in a browser, nothing to install", "تطبيق الويب"),
 ("Web browser", "Program to open websites (Chrome, Edge)", "متصفح الويب"),
 ("Frontend", "The part of the app the user sees", "الواجهة الأمامية"),
 ("Backend", "Hidden server-side processing", "الواجهة الخلفية"),
 ("Database", "System that stores and manages data", "قاعدة البيانات"),
 ("Three-tier architecture", "Frontend + backend + database working together", "البنية ثلاثية الطبقات"),
 ("Query", "A request to the database for data", "استعلام"),
 ("Client", "The side that asks for data (browser, app)", "العميل"),
 ("Server", "The side that processes requests and answers", "الخادم"),
 ("Protocol", "Shared rules for communication", "البروتوكول"),
 ("HTTP", "Rules for exchanging web data", "بروتوكول نقل النص التشعبي"),
 ("HTTPS", "HTTP with TLS encryption", "بروتوكول نقل النص التشعبي الآمن"),
 ("Request / Response", "The question sent / the answer returned", "الطلب / الاستجابة"),
 ("HTTP method", "Says what you want: GET or POST", "طريقة HTTP"),
 ("GET", "Retrieve data from the server", "جلب البيانات"),
 ("POST", "Send data to the server", "إرسال البيانات"),
 ("Status code", "Number showing the result: 200, 404, 500", "رمز الحالة"),
 ("API", "A way for different software to exchange data", "واجهة برمجة التطبيقات"),
 ("JSON", "Easy-to-read data format", "صيغة JSON لتبادل البيانات"),
 ("URL", "The address of a web page", "عنوان الموقع / الرابط"),
 ("HTML", "Language for the page structure", "لغة ترميز النص التشعبي (الهيكل)"),
 ("CSS", "Language for the page appearance", "أوراق الأنماط المتتالية (الشكل)"),
 ("JavaScript", "Language for the page behavior", "جافاسكريبت (السلوك والتفاعل)"),
 ("Tag / Element", "A label in HTML like &lt;nav&gt;", "الوسم / العنصر"),
 ("Semantic HTML", "Tags whose names show their meaning", "HTML الدلالي"),
 ("Accessibility", "Usable by people with disabilities", "إمكانية الوصول"),
 ("Screen reader", "Software that reads the screen aloud", "قارئ الشاشة"),
 ("SEO", "Helping search engines find and rank a page", "تحسين محركات البحث"),
 ("Responsive design", "Layout adapts to the screen size", "التصميم المتجاوب"),
 ("Mobile-first", "Design for phones first", "التصميم للهاتف أولاً"),
 ("Framework", "Ready-made parts to build apps faster", "إطار العمل"),
 ("Interactivity", "The page reacts to what you do", "التفاعلية"),
]

G4 = [
 ("Medium / Media", "A way of carrying information to people (TV, radio, website…)", "الوسيلة / وسائل الإعلام"),
 ("One-way", "Information goes from sender to receiver only", "اتجاه واحد"),
 ("Two-way", "Users can respond and share", "اتجاهين (تفاعلي)"),
 ("SNS", "Social networking services; spreads news fastest", "شبكات التواصل الاجتماعي"),
 ("Target audience", "The group of people you want to reach", "الجمهور المستهدف"),
 ("Word of mouth", "People passing information to each other", "النشر من شخص لشخص"),
 ("Cached page", "A saved copy of a page that can open without the Internet", "صفحة مخزّنة مؤقتاً"),
 ("Persona", "A typical user pictured as a concrete person", "الشخصية الافتراضية (البرسونا)"),
 ("Wireframe", "A layout blueprint with no colour or decoration", "المخطط الهيكلي للصفحة"),
 ("Stakeholders", "People who have a say in the project", "أصحاب المصلحة"),
 ("CRAP principles", "Contrast, Repetition, Alignment, Proximity", "مبادئ التصميم الأربعة"),
 ("Contrast", "Make the most important things stand out", "التباين"),
 ("Repetition", "Reuse the same style for consistency", "التكرار"),
 ("Alignment", "Line elements up on a common baseline", "المحاذاة"),
 ("Proximity", "Put related items close together", "التقارب"),
 ("User-Centered Design (UCD)", "Designing from the user's perspective", "التصميم المتمحور حول المستخدم"),
 ("Usability", "How easily users can use the site", "سهولة الاستخدام"),
 ("Accessibility", "Usable by a wide range of people", "إمكانية الوصول"),
 ("Qualitative evaluation", "The “why”, from users' voices and behaviour", "التقييم النوعي"),
 ("Quantitative evaluation", "The “how much”, from numbers", "التقييم الكمّي"),
 ("Usability testing", "Watching real users try the site", "اختبار سهولة الاستخدام"),
 ("Interview", "Asking users directly about needs and problems", "المقابلة"),
 ("Web analytics", "Numbers on how a site is accessed", "تحليلات الويب"),
 ("PV (Page View)", "Total number of times a page was viewed", "مرات مشاهدة الصفحة"),
 ("Bounce rate", "Share of visits that leave after the first page", "معدل الارتداد"),
 ("Conversion rate (CVR)", "Share of visits that reach the target action", "معدل التحويل"),
 ("Heuristic evaluation", "Experts check the UI by rules of thumb", "التقييم الاستدلالي (بخبرة الخبراء)"),
 ("UI (User Interface)", "The screens and controls the user works with", "واجهة المستخدم"),
 ("PDCA cycle", "Plan → Do → Check → Act, repeated", "دورة خطط، نفّذ، افحص، تصرّف"),
 ("Continuous improvement", "Getting better a little at a time", "التحسين المستمر"),
 ("Design thinking", "Solving problems from the user's view in five steps", "التفكير التصميمي"),
 ("Empathize / Define / Ideate", "Understand the user / state the problem / make many ideas", "التعاطف / تحديد المشكلة / توليد الأفكار"),
 ("Prototype", "A quick, testable draft", "النموذج الأولي"),
 ("A/B testing", "Compare two options with real data", "اختبار A/B (المقارنة بين نسختين)"),
 ("Iterate", "Repeat the loop to improve", "التكرار للتحسين"),
]

def rows(g):
    return '\n'.join(f'<tr><td><b>{t}</b></td><td>{m}</td><td class="arc" dir="rtl" lang="ar">{a}</td></tr>' for t, m, a in g)

for src, g, out in [('u1.body.html', G1, 'unit1-it-and-society-notes.html'), ('u2.body.html', G2, 'unit2-cybersecurity-notes.html'), ('u3.body.html', G3, 'unit3-web-applications-notes.html'),
                     ('u4.body.html', G4, 'unit4-web-media-design-notes.html')]:
    s = open(os.path.join(D, src), encoding='utf-8').read()
    s = s.replace('{{CSS}}', css).replace('{{GLOSS}}', rows(g))
    for k, v in imgs.items():
        s = s.replace('{{' + k + '}}', v)
    head, body = s.split('<header', 1)
    page = out
    s = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
         '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
         + head.strip() + '\n</head>\n<body>\n' + nav(page) + '\n<header' + body + '\n</body>\n</html>\n')
    assert '{{' not in s, [x for x in s.split('{{')[1:]][:1]
    open(os.path.join(OUT, out), 'w', encoding='utf-8').write(s)
    print(out, len(s) // 1024, 'KB')

from qa_render import build_qa
build_qa(D, OUT, css, nav)

idx = open(os.path.join(D, 'index.body.html'), encoding='utf-8').read().replace('{{CSS}}', css).replace('{{NAV}}', nav('index.html'))
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(idx)
print('index.html')
