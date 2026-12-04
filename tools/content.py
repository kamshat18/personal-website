# Single source of the site text in three languages.
# Run build.py to write lang/*.json and the HTML pages.
T = {}
def t(key, en, ru, kk):
    T[key] = {"en": en, "ru": ru, "kk": kk}

# ---------- common ----------
t("skip", "Skip to main content", "Перейти к основному содержанию", "Негізгі мазмұнға өту")
t("brand", "Kamshat Baktygerey", "Камшат Бактыгерей", "Қамшат Бақтыгерей")
t("nav.home", "Home", "Главная", "Басты бет")
t("nav.education", "Education", "Образование", "Білім")
t("nav.projects", "Projects", "Проекты", "Жобалар")
t("nav.hobbies", "Hobbies & clubs", "Хобби и клубы", "Хобби мен клубтар")
t("nav.contact", "Contact", "Контакты", "Байланыс")
t("nav.menu", "Menu", "Меню", "Мәзір")
t("nav.label", "Main navigation", "Основная навигация", "Негізгі навигация")
t("lang.label", "Choose language", "Выбор языка", "Тілді таңдау")
t("footer.text", "© 2026 Kamshat Baktygerey · Made with care, pastel colours and a little help from AI.",
  "© 2026 Камшат Бактыгерей · Сделано с любовью, пастельными цветами и небольшой помощью AI.",
  "© 2026 Қамшат Бақтыгерей · Ықыласпен, пастель түстермен және AI-дың аздаған көмегімен жасалды.")
t("footer.privacy", "Privacy statement", "Заявление о конфиденциальности", "Құпиялылық туралы мәлімдеме")

# ---------- home ----------
t("home.title", "Kamshat Baktygerey — Information Systems student at KBTU",
  "Камшат Бактыгерей — студентка информационных систем КБТУ",
  "Қамшат Бақтыгерей — ҚБТУ ақпараттық жүйелер студенті")
t("home.desc", "Personal website of Kamshat Baktygerey, 3rd-year Information Systems student at KBTU: education, projects, art, music and plans.",
  "Личный сайт Камшат Бактыгерей, студентки 3 курса «Информационные системы» КБТУ: образование, проекты, рисунки, музыка и планы.",
  "Қамшат Бақтыгерейдің жеке сайты, ҚБТУ «Ақпараттық жүйелер» 3-курс студенті: білім, жобалар, сурет, музыка және жоспарлар.")
t("home.hello", "Hi, I'm Kamshat 👋", "Привет, я Камшат 👋", "Сәлем, мен Қамшатпын 👋")
t("home.lead", "I am a 3rd-year Information Systems student at KBTU in Almaty. I like to test how systems really work, turn data into clear decisions — and draw, play music and run in my free time.",
  "Я студентка 3 курса специальности «Информационные системы» в КБТУ, Алматы. Мне нравится проверять, как на самом деле работают системы, превращать данные в понятные решения, а в свободное время — рисовать, играть музыку и бегать.",
  "Мен Алматыдағы ҚБТУ-дың «Ақпараттық жүйелер» мамандығының 3-курс студентімін. Жүйелердің шын мәнінде қалай жұмыс істейтінін тексеруді, деректерді түсінікті шешімдерге айналдыруды ұнатамын, ал бос уақытымда сурет саламын, музыка ойнаймын және жүгіремін.")
t("home.cta1", "See my projects", "Мои проекты", "Жобаларым")
t("home.cta2", "Say hello", "Написать мне", "Маған жазу")
t("home.portrait", "Drawing by Kamshat: a girl holding a fox mask", "Рисунок Камшат: девушка с маской лисы", "Қамшаттың суреті: түлкі бетперде ұстаған қыз")
t("home.quick", "In short", "Коротко обо мне", "Қысқаша")
t("home.q1t", "Study", "Учёба", "Оқу")
t("home.q1", "Information Systems, KBTU, 3rd year", "Информационные системы, КБТУ, 3 курс", "Ақпараттық жүйелер, ҚБТУ, 3-курс")
t("home.q2t", "Focus", "Фокус", "Бағыт")
t("home.q2", "Testing, data analysis, machine learning", "Тестирование, анализ данных, машинное обучение", "Тестілеу, деректерді талдау, машиналық оқыту")
t("home.q3t", "Creativity", "Творчество", "Шығармашылық")
t("home.q3", "Drawing, piano, guitar, dombra", "Рисование, фортепиано, гитара, домбра", "Сурет, фортепиано, гитара, домбыра")
t("home.q4t", "Clubs", "Клубы", "Клубтар")
t("home.q4", "Faces · Mountain Kings · Running club", "Faces · Mountain Kings · Running club", "Faces · Mountain Kings · Running club")
t("home.plans.h", "Future plans", "Планы на будущее", "Болашақ жоспарлар")
t("home.plans.p1", "I want to work in machine learning and build tools that genuinely help people — systems that are tested, honest about their limits and easy to use.",
  "Я хочу работать в сфере машинного обучения и создавать инструменты, которые по-настоящему помогают людям: проверенные, честные в своих ограничениях и удобные.",
  "Мен машиналық оқыту саласында жұмыс істеп, адамдарға шынымен көмектесетін құралдар жасағым келеді: тексерілген, мүмкіндігінің шегін ашық көрсететін және қолдануға ыңғайлы жүйелер.")
t("home.plans.p2", "Next steps: deepen statistics and Python for data science, learn machine-learning models in practice, and keep growing as a tester and analyst. And, most importantly, to stay a kind person.",
  "Следующие шаги: углубить статистику и Python для анализа данных, освоить модели машинного обучения на практике и продолжать расти как тестировщик и аналитик. И самое главное — оставаться добрым человеком.",
  "Келесі қадамдар: деректер ғылымы үшін статистика мен Python-ды тереңірек меңгеру, машиналық оқыту модельдерін тәжірибеде үйрену, тестілеуші және талдаушы ретінде дамуды жалғастыру. Ең бастысы — мейірімді адам болып қалу.")

# ---------- education ----------
t("edu.title", "Education — Kamshat Baktygerey", "Образование — Камшат Бактыгерей", "Білім — Қамшат Бақтыгерей")
t("edu.desc", "Education of Kamshat Baktygerey: KBTU Information Systems, Lyceum No. 11 in Aktau and selected coursework.",
  "Образование Камшат Бактыгерей: «Информационные системы» в КБТУ, лицей №11 города Актау и избранные учебные работы.",
  "Қамшат Бақтыгерейдің білімі: ҚБТУ «Ақпараттық жүйелер», Ақтау қаласының №11 лицейі және таңдаулы оқу жұмыстары.")
t("edu.h1", "Education", "Образование", "Білім")
t("edu.kbtu.h", "Kazakh-British Technical University (KBTU), Almaty", "Казахстанско-Британский технический университет (КБТУ), Алматы", "Қазақстан-Британ техникалық университеті (ҚБТУ), Алматы")
t("edu.kbtu.when", "2024 — present · Bachelor's programme, 3rd year", "2024 — сейчас · бакалавриат, 3 курс", "2024 — қазір · бакалавриат, 3-курс")
t("edu.kbtu.p", "Major: Information Systems. I study how software, data and business processes work together — from requirements and databases to testing and business intelligence.",
  "Специальность: «Информационные системы». Я изучаю, как программы, данные и бизнес-процессы работают вместе — от требований и баз данных до тестирования и бизнес-аналитики.",
  "Мамандығы: «Ақпараттық жүйелер». Бағдарламалардың, деректердің және бизнес-процестердің бірге қалай жұмыс істейтінін зерттеймін — талаптар мен дерекқорлардан бастап тестілеу мен бизнес-аналитикаға дейін.")
t("edu.school.h", "Lyceum No. 11, Aktau", "Лицей №11, Актау", "№11 лицей, Ақтау")
t("edu.school.when", "Graduated in 2024 with honours", "Окончила в 2024 году с отличием", "2024 жылы үздік бітірдім")
t("edu.school.p", "At school I was an active student, took part in olympiads in informatics and mathematics, and studied music at the city philharmonic alongside my studies.",
  "В школе я была активисткой, участвовала в олимпиадах по информатике и математике и параллельно с учёбой занималась музыкой в городской филармонии.",
  "Мектепте белсенді оқушы болдым, информатика мен математикадан олимпиадаларға қатыстым және оқумен қатар қалалық филармонияда музыкамен айналыстым.")
t("edu.port.h", "Selected learning portfolio", "Избранные учебные работы", "Таңдаулы оқу жұмыстары")
t("edu.port.intro", "Courses from my current studies and what I actually did in them.", "Курсы из моей текущей учёбы и что я в них делала.", "Қазіргі оқуымдағы курстар және оларда не істегенім.")
t("edu.c1.h", "Software Engineering", "Программная инженерия", "Бағдарламалық инженерия")
t("edu.c1.p", "Requirements and acceptance criteria, Git branches, pull requests and code review, automated tests — and this website as an individual engineering project.",
  "Требования и критерии приёмки, ветки Git, pull request и код-ревью, автоматические тесты — и этот сайт как индивидуальный инженерный проект.",
  "Талаптар мен қабылдау критерийлері, Git тармақтары, pull request және код-ревью, автоматты тесттер — және осы сайт жеке инженерлік жоба ретінде.")
t("edu.c2.h", "Foundations of Business for Information Systems", "Основы бизнеса для информационных систем", "Ақпараттық жүйелерге арналған бизнес негіздері")
t("edu.c2.p", "Team ERP project, a supply-chain trust game and its data analysis, hardware planning and total cost of ownership.",
  "Командный ERP-проект, игра о доверии в цепочке поставок и анализ её данных, планирование оборудования и совокупная стоимость владения.",
  "Командалық ERP жобасы, жеткізу тізбегіндегі сенім туралы ойын және оның деректерін талдау, жабдықты жоспарлау және иелену құны.")
t("edu.c3.h", "Introduction to Business / Management Information Systems", "Введение в бизнес / управленческие информационные системы", "Бизнеске / басқарушылық ақпараттық жүйелерге кіріспе")
t("edu.c3.p", "Business intelligence: collecting real market data, cleaning it, building KPIs and a dashboard, and a break-even analysis.",
  "Бизнес-аналитика: сбор реальных рыночных данных, их очистка, KPI и дашборд, анализ безубыточности.",
  "Бизнес-аналитика: нақты нарықтық деректерді жинау, оларды тазалау, KPI мен дашборд құру, залалсыздық талдауы.")
t("edu.c4.h", "Probability and data analysis", "Теория вероятностей и анализ данных", "Ықтималдық теориясы және деректерді талдау")
t("edu.c4.p", "Python with pandas and SciPy: handling missing values, conditional probability, normal and binomial distributions.",
  "Python, pandas и SciPy: обработка пропусков, условная вероятность, нормальное и биномиальное распределения.",
  "Python, pandas және SciPy: жетіспейтін мәндермен жұмыс, шартты ықтималдық, қалыпты және биномдық үлестірімдер.")

# ---------- projects ----------
t("proj.title", "Projects — Kamshat Baktygerey", "Проекты — Камшат Бактыгерей", "Жобалар — Қамшат Бақтыгерей")
t("proj.desc", "Projects of Kamshat Baktygerey: Smart Campus, Jedel.Group ERP testing, a BI dashboard and this website.",
  "Проекты Камшат Бактыгерей: Smart Campus, тестирование ERP Jedel.Group, BI-дашборд и этот сайт.",
  "Қамшат Бақтыгерейдің жобалары: Smart Campus, Jedel.Group ERP тестілеуі, BI-дашборд және осы сайт.")
t("proj.h1", "Projects", "Проекты", "Жобалар")
t("proj.intro", "Real work from my courses. I only link repositories that are public.", "Реальные работы из моих курсов. Ссылки даю только на публичные репозитории.", "Курстарымдағы нақты жұмыстар. Тек ашық репозиторийлерге сілтеме беремін.")
t("proj.p1.h", "Smart Campus Room Availability Checker", "Smart Campus: проверка свободных аудиторий", "Smart Campus: бос аудиторияларды тексеру")
t("proj.p1.p", "A React + TypeScript app that checks whether a campus room can be booked. I worked through issues, a feature branch, a pull request and tests for the 120-minute booking rule.",
  "Приложение на React + TypeScript, которое проверяет, можно ли забронировать аудиторию. Я прошла путь от issue до ветки, pull request и тестов для правила бронирования в 120 минут.",
  "Аудиторияны брондауға болатынын тексеретін React + TypeScript қосымшасы. Issue-ден бастап тармақ, pull request және 120 минуттық брондау ережесінің тесттеріне дейін жұмыс істедім.")
t("proj.p1.tags", "React · TypeScript · Git · Testing", "React · TypeScript · Git · Тестирование", "React · TypeScript · Git · Тестілеу")
t("proj.p2.h", "Jedel.Group ERP — testing & integration", "Jedel.Group ERP — тестирование и интеграция", "Jedel.Group ERP — тестілеу және интеграция")
t("proj.p2.p", "Team ERP for suppliers, products and purchase orders (Angular, Django, PostgreSQL). My role: I wrote and ran 10 integration test cases, reported defects with steps to reproduce and prepared weekly QA reports.",
  "Командная ERP-система для поставщиков, товаров и заказов (Angular, Django, PostgreSQL). Моя роль: написала и провела 10 интеграционных тест-кейсов, оформила баг-репорты с шагами воспроизведения и готовила еженедельные QA-отчёты.",
  "Жеткізушілер, тауарлар және тапсырыстарға арналған командалық ERP жүйесі (Angular, Django, PostgreSQL). Менің рөлім: 10 интеграциялық тест-кейс жазып, орындадым, қайталау қадамдары бар қате есептерін жасадым және апта сайынғы QA есептерін дайындадым.")
t("proj.p2.tags", "QA · Integration · PostgreSQL · Team work", "QA · Интеграция · PostgreSQL · Командная работа", "QA · Интеграция · PostgreSQL · Командалық жұмыс")
t("proj.p3.h", "Coffee market BI dashboard", "BI-дашборд рынка кофеен", "Кофехана нарығының BI-дашборды")
t("proj.p3.p", "I collected 25 real competitor prices from four Almaty coffee chains, cleaned the data, built KPIs and charts and calculated a break-even point for a student coffee kiosk.",
  "Я собрала 25 реальных цен четырёх сетей кофеен Алматы, очистила данные, построила KPI и графики и рассчитала точку безубыточности для студенческого кофе-киоска.",
  "Алматыдағы төрт кофехана желісінің 25 нақты бағасын жинап, деректерді тазаладым, KPI мен графиктер құрып, студенттік кофе киоскісінің залалсыздық нүктесін есептедім.")
t("proj.p3.tags", "Business intelligence · Python · KPIs", "Бизнес-аналитика · Python · KPI", "Бизнес-аналитика · Python · KPI")
t("proj.p4.h", "This website", "Этот сайт", "Осы сайт")
t("proj.p4.p", "Built through a documented vibe-coding workflow: requirements, UML, three languages, tests, AI-assisted review and deployment.",
  "Создан по задокументированному процессу vibe coding: требования, UML, три языка, тесты, ревью с помощью AI и публикация.",
  "Құжатталған vibe coding процесі арқылы жасалды: талаптар, UML, үш тіл, тесттер, AI көмегімен ревью және жариялау.")
t("proj.p4.tags", "HTML · CSS · JavaScript · i18n", "HTML · CSS · JavaScript · i18n", "HTML · CSS · JavaScript · i18n")
t("proj.repo", "Repository on GitHub", "Репозиторий на GitHub", "GitHub-тағы репозиторий")
t("proj.private", "Coursework — no public link", "Учебная работа — без публичной ссылки", "Оқу жұмысы — ашық сілтемесіз")

# ---------- hobbies ----------
t("hob.title", "Hobbies & clubs — Kamshat Baktygerey", "Хобби и клубы — Камшат Бактыгерей", "Хобби мен клубтар — Қамшат Бақтыгерей")
t("hob.desc", "Drawings, music, cooking, achievements and student clubs of Kamshat Baktygerey.",
  "Рисунки, музыка, кулинария, достижения и студенческие клубы Камшат Бактыгерей.",
  "Қамшат Бақтыгерейдің суреттері, музыкасы, аспаздығы, жетістіктері және студенттік клубтары.")
t("hob.h1", "Hobbies, achievements & clubs", "Хобби, достижения и клубы", "Хобби, жетістіктер және клубтар")
t("hob.art.h", "Drawing", "Рисование", "Сурет салу")
t("hob.art.p", "I draw portraits and characters with ink, pencil and oil pastels. All drawings below are my own.",
  "Я рисую портреты и персонажей тушью, карандашом и масляной пастелью. Все рисунки ниже — мои.",
  "Портреттер мен кейіпкерлерді тушьпен, қарындашпен және майлы пастельмен саламын. Төмендегі суреттердің бәрі өзімдікі.")
t("hob.a1", "Ink drawing: a girl in a kimono holding a fox mask", "Рисунок тушью: девушка в кимоно с маской лисы", "Тушьпен салынған сурет: кимоно киген, түлкі бетперде ұстаған қыз")
t("hob.a2", "Oil-pastel drawing: a girl with butterfly wings in warm colours", "Рисунок масляной пастелью: девушка с крыльями бабочки в тёплых тонах", "Майлы пастельмен салынған сурет: жылы түстердегі көбелек қанатты қыз")
t("hob.a3", "Pencil drawing: a smiling girl in a steampunk hat with a clock", "Рисунок карандашом: улыбающаяся девушка в стимпанк-шляпе с часами", "Қарындашпен салынған сурет: сағаты бар стимпанк қалпақ киген күлімдеген қыз")
t("hob.a4", "Pencil drawing: a crying girl among flowers", "Рисунок карандашом: плачущая девушка среди цветов", "Қарындашпен салынған сурет: гүлдер арасында жылап тұрған қыз")
t("hob.music.h", "Music", "Музыка", "Музыка")
t("hob.music.p", "I play the piano, the guitar and the dombra. I completed music studies at the city philharmonic in Aktau.",
  "Я играю на фортепиано, гитаре и домбре. Окончила музыкальное обучение при городской филармонии Актау.",
  "Фортепиано, гитара және домбыра тартамын. Ақтау қалалық филармониясында музыкалық білім алдым.")
t("hob.m1", "Playing the classical guitar", "Игра на классической гитаре", "Классикалық гитарада ойнау")
t("hob.m2", "Hands on a digital piano keyboard", "Руки на клавишах цифрового фортепиано", "Цифрлық фортепиано пернелеріндегі қолдар")
t("hob.cook.h", "Cooking", "Кулинария", "Аспаздық")
t("hob.cook.p", "Cooking is my way to relax after classes — simple, colourful home food.", "Готовка — мой способ отдохнуть после пар: простая и яркая домашняя еда.", "Тамақ әзірлеу — сабақтан кейін демалу тәсілім: қарапайым әрі түрлі-түсті үй тағамы.")
t("hob.c1", "Chicken with vegetables cooking in a pan", "Курица с овощами на сковороде", "Табадағы көкөніс қосылған тауық еті")
t("hob.ach.h", "Achievements", "Достижения", "Жетістіктер")
t("hob.ach1", "Graduated from Lyceum No. 11 (Aktau) with honours, 2024", "Окончила лицей №11 (Актау) с отличием, 2024", "№11 лицейді (Ақтау) үздік бітірдім, 2024")
t("hob.ach2", "Participant of school olympiads in informatics and mathematics", "Участница олимпиад по информатике и математике", "Информатика мен математикадан олимпиадаларға қатысушы")
t("hob.ach3", "Completed music studies at the Aktau city philharmonic", "Окончила музыкальное обучение при городской филармонии Актау", "Ақтау қалалық филармониясында музыкалық білім алдым")
t("hob.ach4", "Active student at school (school activist)", "Активистка в школе", "Мектептегі белсенді оқушы")
t("hob.club.h", "Student clubs at KBTU", "Студенческие клубы КБТУ", "ҚБТУ студенттік клубтары")
t("hob.club1.h", "Faces", "Faces", "Faces")
t("hob.club1.p", "One of KBTU's student clubs — events, teamwork and new friends.",
  "Один из студенческих клубов КБТУ — мероприятия, командная работа и новые друзья.",
  "ҚБТУ студенттік клубтарының бірі — іс-шаралар, командалық жұмыс және жаңа достар.")
t("hob.club2.h", "Mountain Kings", "Mountain Kings", "Mountain Kings")
t("hob.club2.p", "A club for students who love the mountains around Almaty: trips, hikes and fresh air after studying.",
  "Клуб для студентов, которые любят горы вокруг Алматы: выезды, походы и свежий воздух после учёбы.",
  "Алматы маңындағы тауларды жақсы көретін студенттерге арналған клуб: сапарлар, жорықтар және оқудан кейінгі таза ауа.")
t("hob.club3.h", "Running club", "Running club", "Running club")
t("hob.club3.p", "Regular group runs with other students — good for the head and for the mood.",
  "Регулярные пробежки вместе с другими студентами — полезно для головы и настроения.",
  "Басқа студенттермен бірге тұрақты жүгіру — ойға да, көңіл-күйге де пайдалы.")

# ---------- contact ----------
t("con.title", "Contact — Kamshat Baktygerey", "Контакты — Камшат Бактыгерей", "Байланыс — Қамшат Бақтыгерей")
t("con.desc", "How to contact Kamshat Baktygerey and the privacy statement of this website.",
  "Как связаться с Камшат Бактыгерей и заявление о конфиденциальности сайта.",
  "Қамшат Бақтыгереймен байланысу жолы және сайттың құпиялылық туралы мәлімдемесі.")
t("con.h1", "Contact", "Контакты", "Байланыс")
t("con.intro", "The easiest way to reach me is by email. You can also see my code on GitHub.",
  "Проще всего связаться со мной по почте. Мой код можно посмотреть на GitHub.",
  "Маған хабарласудың ең оңай жолы — электрондық пошта. Кодымды GitHub-тан көруге болады.")
t("con.email", "Email", "Почта", "Пошта")
t("con.form.h", "Write a message", "Написать сообщение", "Хабарлама жазу")
t("con.form.note", "The form does not send or store anything on the server: it opens your own email app with the message ready to send.",
  "Форма ничего не отправляет и не хранит на сервере: она открывает ваше почтовое приложение с готовым письмом.",
  "Пішін серверге ештеңе жібермейді және сақтамайды: ол дайын хатпен өз пошта қолданбаңызды ашады.")
t("con.name", "Your name", "Ваше имя", "Атыңыз")
t("con.msg", "Message", "Сообщение", "Хабарлама")
t("con.send", "Open in my email app", "Открыть в почтовом приложении", "Пошта қолданбасында ашу")
t("con.err.name", "Please enter your name (2–60 characters).", "Введите имя (от 2 до 60 символов).", "Атыңызды енгізіңіз (2–60 таңба).")
t("con.err.msg", "Please write a message (10–1000 characters).", "Напишите сообщение (от 10 до 1000 символов).", "Хабарлама жазыңыз (10–1000 таңба).")
t("con.ok", "Your email app should open now. If it does not, write to the address above.",
  "Сейчас откроется почтовое приложение. Если этого не произошло, напишите на адрес выше.",
  "Қазір пошта қолданбасы ашылады. Ашылмаса, жоғарыдағы мекенжайға жазыңыз.")
t("con.subject", "Message from your website", "Сообщение с вашего сайта", "Сайтыңыздан хабарлама")
t("priv.h", "Privacy statement", "Заявление о конфиденциальности", "Құпиялылық туралы мәлімдеме")
t("priv.p1", "This website has no analytics, no cookies and no login. It only remembers your chosen language in your own browser (localStorage).",
  "На сайте нет аналитики, cookie и входа в аккаунт. Он только запоминает выбранный язык в вашем браузере (localStorage).",
  "Сайтта аналитика, cookie және аккаунтқа кіру жоқ. Ол тек таңдалған тілді өз браузеріңізде (localStorage) есте сақтайды.")
t("priv.p2", "I deliberately do not publish my phone number, home address, grades or documents. All drawings and photos are my own.",
  "Я намеренно не публикую номер телефона, домашний адрес, оценки и документы. Все рисунки и фотографии — мои.",
  "Телефон нөмірімді, үй мекенжайымды, бағаларымды және құжаттарымды әдейі жарияламаймын. Барлық сурет пен фото — өзімдікі.")

# ---------- 404 ----------
t("nf.title", "Page not found — Kamshat Baktygerey", "Страница не найдена — Камшат Бактыгерей", "Бет табылмады — Қамшат Бақтыгерей")
t("nf.desc", "The page you are looking for does not exist.", "Такой страницы нет.", "Мұндай бет жоқ.")
t("nf.h1", "Oops, this page got lost", "Ой, эта страница потерялась", "Ой, бұл бет адасып кетті")
t("nf.p", "Let's go back to the home page.", "Давайте вернёмся на главную.", "Басты бетке оралайық.")
