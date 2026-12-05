# Single source of the site text in three languages.
# Run tools/build.py to write lang/*.json and the HTML pages.
# Style rule: no emoji and no long dashes in visible text.
T = {}
def t(key, en, ru, kk):
    T[key] = {"en": en, "ru": ru, "kk": kk}

# ---------- common ----------
t("skip", "Skip to main content", "Перейти к основному содержанию", "Негізгі мазмұнға өту")
t("brand", "Kamshat Baktygerey", "Камшат Бактыгерей", "Камшат Бақтыгерей")
t("nav.home", "Home", "Главная", "Басты бет")
t("nav.education", "Education", "Образование", "Білім")
t("nav.projects", "Projects", "Проекты", "Жобалар")
t("nav.hobbies", "Hobbies & clubs", "Хобби и клубы", "Хобби мен клубтар")
t("nav.contact", "Contact", "Контакты", "Байланыс")
t("nav.menu", "Menu", "Меню", "Мәзір")
t("nav.label", "Main navigation", "Основная навигация", "Негізгі навигация")
t("lang.label", "Choose language", "Выбор языка", "Тілді таңдау")
t("footer.text", "© 2026 Kamshat Baktygerey. Made with care, pastel colours and a little help from AI.",
  "© 2026 Камшат Бактыгерей. Сделано с любовью, пастельными цветами и небольшой помощью AI.",
  "© 2026 Камшат Бақтыгерей. Ықыласпен, пастель түстермен және AI-дың аздаған көмегімен жасалды.")
t("footer.privacy", "Privacy statement", "Заявление о конфиденциальности", "Құпиялылық туралы мәлімдеме")

# ---------- home ----------
t("home.title", "Kamshat Baktygerey | Information Systems student at KBTU",
  "Камшат Бактыгерей | студентка информационных систем КБТУ",
  "Камшат Бақтыгерей | ҚБТУ ақпараттық жүйелер студенті")
t("home.desc", "Personal website of Kamshat Baktygerey, 3rd-year Information Systems student at KBTU: education, projects, art, music and plans.",
  "Личный сайт Камшат Бактыгерей, студентки 3 курса «Информационные системы» КБТУ: образование, проекты, рисунки, музыка и планы.",
  "Камшат Бақтыгерейдің жеке сайты, ҚБТУ «Ақпараттық жүйелер» 3-курс студенті: білім, жобалар, сурет, музыка және жоспарлар.")
t("home.hello", "Hi, I'm Kamshat", "Привет, я Камшат", "Сәлем, мен Камшатпын")
t("home.lead", "I am a 3rd-year Information Systems student at KBTU in Almaty. I grew up in Aktau by the Caspian Sea and came to Almaty to study technology. What I enjoy most is understanding how a system really works: checking it step by step, finding where it breaks and helping to make it better.",
  "Я студентка 3 курса специальности «Информационные системы» в КБТУ, Алматы. Я выросла в Актау, у Каспийского моря, и приехала в Алматы учиться технологиям. Больше всего мне нравится разбираться, как система работает на самом деле: проверять её шаг за шагом, находить, где она ломается, и помогать сделать её лучше.",
  "Мен Алматыдағы ҚБТУ-дың «Ақпараттық жүйелер» мамандығының 3-курс студентімін. Каспий теңізінің жағасындағы Ақтауда өстім және технологияны оқу үшін Алматыға келдім. Маған ең ұнайтыны жүйенің шын мәнінде қалай жұмыс істейтінін түсіну: оны қадам сайын тексеру, қай жерде бұзылатынын табу және жақсартуға көмектесу.")
t("home.lead2", "Outside of study I draw, play the piano, guitar and dombra, cook and run with friends. These hobbies keep me calm and curious, and I think they make me a more attentive engineer.",
  "Вне учёбы я рисую, играю на фортепиано, гитаре и домбре, готовлю и бегаю с друзьями. Эти увлечения помогают мне оставаться спокойной и любопытной, и, мне кажется, делают меня внимательнее как инженера.",
  "Оқудан тыс уақытта сурет саламын, фортепиано, гитара және домбыра тартамын, тамақ әзірлеймін және достарыммен жүгіремін. Бұл әуестіктер маған сабырлы әрі қызығушылыққа толы болуға көмектеседі, менің ойымша, инженер ретінде де мұқият болуыма әсер етеді.")
t("home.cta1", "See my projects", "Мои проекты", "Жобаларым")
t("home.cta2", "Write to me", "Написать мне", "Маған жазу")
t("home.portrait", "Photo of Kamshat sitting on a bench in a park", "Фото Камшат на скамейке в парке", "Саябақтағы орындықта отырған Камшаттың суреті")
t("home.quick", "A little about me", "Немного обо мне", "Мен туралы қысқаша")
t("home.q1t", "Study", "Учёба", "Оқу")
t("home.q1", "Information Systems at KBTU, 3rd year. I like the moment when data, code and people's needs finally fit together.",
  "Информационные системы в КБТУ, 3 курс. Люблю момент, когда данные, код и потребности людей наконец складываются вместе.",
  "ҚБТУ-да ақпараттық жүйелер, 3-курс. Деректер, код және адамдардың қажеттілігі ақыры бір-біріне сәйкес келетін сәтті жақсы көремін.")
t("home.q2t", "What interests me", "Что мне интересно", "Маған не қызық")
t("home.q2", "Testing, data analysis and machine learning. I want technology to be reliable and honest.",
  "Тестирование, анализ данных и машинное обучение. Хочу, чтобы технологии были надёжными и честными.",
  "Тестілеу, деректерді талдау және машиналық оқыту. Технологиялар сенімді әрі адал болғанын қалаймын.")
t("home.q3t", "Creativity", "Творчество", "Шығармашылық")
t("home.q3", "Drawing with ink, pencil and pastels; piano, guitar and dombra.",
  "Рисую тушью, карандашом и пастелью; играю на фортепиано, гитаре и домбре.",
  "Тушьпен, қарындашпен және пастельмен сурет саламын; фортепиано, гитара және домбыра тартамын.")
t("home.q4t", "Clubs", "Клубы", "Клубтар")
t("home.q4", "Faces, Mountain Kings and the Running club at KBTU.",
  "Faces, Mountain Kings и Running club в КБТУ.",
  "ҚБТУ-дағы Faces, Mountain Kings және Running club.")
t("home.plans.h", "Future plans", "Планы на будущее", "Болашақ жоспарлар")
t("home.plans.p1", "I want to work in machine learning. Not for the sake of trendy words, but to build tools that really help people in everyday life: in study, health or simple daily tasks. For me a good system is one that people can trust, so I want my models to be tested, explainable and honest about their limits.",
  "Я хочу работать в сфере машинного обучения. Не ради модных слов, а чтобы создавать инструменты, которые действительно помогают людям в обычной жизни: в учёбе, здоровье или простых ежедневных делах. Для меня хорошая система это та, которой люди могут доверять, поэтому я хочу, чтобы мои модели были проверенными, понятными и честными в своих ограничениях.",
  "Мен машиналық оқыту саласында жұмыс істегім келеді. Сәнді сөздер үшін емес, адамдардың күнделікті өміріне шынымен көмектесетін құралдар жасау үшін: оқуда, денсаулықта немесе қарапайым күнделікті істерде. Мен үшін жақсы жүйе дегеніміз адамдар сене алатын жүйе, сондықтан модельдерімнің тексерілген, түсінікті және мүмкіндігінің шегін ашық көрсететін болғанын қалаймын.")
t("home.plans.p2", "My next steps are to go deeper into statistics and Python for data science, to practise machine-learning models on real data and to keep growing as a tester and analyst. And the most important plan, which has nothing to do with my CV: to stay a kind and good person.",
  "Мои следующие шаги: глубже изучить статистику и Python для анализа данных, практиковаться с моделями машинного обучения на реальных данных и продолжать расти как тестировщик и аналитик. И самый важный план, который не имеет отношения к резюме: оставаться доброй и хорошим человеком.",
  "Келесі қадамдарым: деректер ғылымы үшін статистика мен Python-ды тереңірек меңгеру, нақты деректерде машиналық оқыту модельдерімен жаттығу және тестілеуші мен талдаушы ретінде дамуды жалғастыру. Ал түйіндемеге қатысы жоқ ең маңызды жоспарым: мейірімді әрі жақсы адам болып қалу.")

# ---------- education ----------
t("edu.title", "Education | Kamshat Baktygerey", "Образование | Камшат Бактыгерей", "Білім | Камшат Бақтыгерей")
t("edu.desc", "Education of Kamshat Baktygerey: KBTU Information Systems, Lyceum No. 11 in Aktau and selected coursework.",
  "Образование Камшат Бактыгерей: «Информационные системы» в КБТУ, лицей №11 города Актау и избранные учебные работы.",
  "Камшат Бақтыгерейдің білімі: ҚБТУ «Ақпараттық жүйелер», Ақтау қаласының №11 лицейі және таңдаулы оқу жұмыстары.")
t("edu.h1", "Education", "Образование", "Білім")
t("edu.kbtu.h", "Kazakh-British Technical University (KBTU), Almaty", "Казахстанско-Британский технический университет (КБТУ), Алматы", "Қазақстан-Британ техникалық университеті (ҚБТУ), Алматы")
t("edu.kbtu.when", "Since 2024, Bachelor's programme, 3rd year", "С 2024 года, бакалавриат, 3 курс", "2024 жылдан бастап, бакалавриат, 3-курс")
t("edu.kbtu.p", "Major: Information Systems. Here I learn how software, data and business processes work together, from requirements and databases to testing and business intelligence. KBTU taught me to work in teams, to meet hard deadlines and to check my work with facts, not only with feelings.",
  "Специальность: «Информационные системы». Здесь я изучаю, как программы, данные и бизнес-процессы работают вместе: от требований и баз данных до тестирования и бизнес-аналитики. КБТУ научил меня работать в команде, укладываться в сложные дедлайны и проверять свою работу фактами, а не только ощущениями.",
  "Мамандығы: «Ақпараттық жүйелер». Мұнда бағдарламалардың, деректердің және бизнес-процестердің бірге қалай жұмыс істейтінін үйренемін: талаптар мен дерекқорлардан бастап тестілеу мен бизнес-аналитикаға дейін. ҚБТУ мені командада жұмыс істеуге, қиын мерзімдерге үлгеруге және жұмысымды сезіммен ғана емес, фактілермен тексеруге үйретті.")
t("edu.school.h", "Lyceum No. 11, Aktau", "Лицей №11, Актау", "№11 лицей, Ақтау")
t("edu.school.when", "Graduated in 2024 with honours", "Окончила в 2024 году с отличием", "2024 жылы үздік бітірдім")
t("edu.school.p", "My school years were busy and happy. I was an active student, took part in olympiads in informatics and mathematics, and at the same time studied music at the city philharmonic. That is where I first understood that I like both logic and creativity, and that they can live together.",
  "Школьные годы были насыщенными и счастливыми. Я была активисткой, участвовала в олимпиадах по информатике и математике и параллельно занималась музыкой в городской филармонии. Именно тогда я поняла, что мне нравятся и логика, и творчество, и что они прекрасно уживаются вместе.",
  "Мектеп жылдарым қызықты әрі бақытты өтті. Белсенді оқушы болдым, информатика мен математикадан олимпиадаларға қатыстым және сонымен қатар қалалық филармонияда музыкамен айналыстым. Дәл сол кезде маған логика да, шығармашылық та ұнайтынын және олар бірге өмір сүре алатынын түсіндім.")
t("edu.port.h", "Selected learning portfolio", "Избранные учебные работы", "Таңдаулы оқу жұмыстары")
t("edu.port.intro", "Courses from my current studies and what I actually did in them.", "Курсы из моей текущей учёбы и что я в них делала.", "Қазіргі оқуымдағы курстар және оларда не істегенім.")
t("edu.c1.h", "Software Engineering", "Программная инженерия", "Бағдарламалық инженерия")
t("edu.c1.p", "Requirements and acceptance criteria, Git branches, pull requests and code review, automated tests. This website is my individual project for the course.",
  "Требования и критерии приёмки, ветки Git, pull request и код-ревью, автоматические тесты. Этот сайт мой индивидуальный проект по курсу.",
  "Талаптар мен қабылдау критерийлері, Git тармақтары, pull request және код-ревью, автоматты тесттер. Осы сайт курс бойынша менің жеке жобам.")
t("edu.c2.h", "Foundations of Business for Information Systems", "Основы бизнеса для информационных систем", "Ақпараттық жүйелерге арналған бизнес негіздері")
t("edu.c2.p", "A team ERP project, a supply-chain trust game with data analysis, hardware planning and total cost of ownership.",
  "Командный ERP-проект, игра о доверии в цепочке поставок с анализом данных, планирование оборудования и совокупная стоимость владения.",
  "Командалық ERP жобасы, деректерді талдауы бар жеткізу тізбегіндегі сенім ойыны, жабдықты жоспарлау және иелену құны.")
t("edu.c3.h", "Introduction to Business / Management Information Systems", "Введение в бизнес / управленческие информационные системы", "Бизнеске / басқарушылық ақпараттық жүйелерге кіріспе")
t("edu.c3.p", "Business intelligence: collecting real market data, cleaning it, building KPIs and a dashboard, and a break-even analysis.",
  "Бизнес-аналитика: сбор реальных рыночных данных, их очистка, KPI и дашборд, анализ безубыточности.",
  "Бизнес-аналитика: нақты нарықтық деректерді жинау, оларды тазалау, KPI мен дашборд құру, залалсыздық талдауы.")
t("edu.c4.h", "Probability and data analysis", "Теория вероятностей и анализ данных", "Ықтималдық теориясы және деректерді талдау")
t("edu.c4.p", "Python with pandas and SciPy: handling missing values, conditional probability, normal and binomial distributions.",
  "Python, pandas и SciPy: обработка пропусков, условная вероятность, нормальное и биномиальное распределения.",
  "Python, pandas және SciPy: жетіспейтін мәндермен жұмыс, шартты ықтималдық, қалыпты және биномдық үлестірімдер.")

# ---------- projects ----------
t("proj.title", "Projects | Kamshat Baktygerey", "Проекты | Камшат Бактыгерей", "Жобалар | Камшат Бақтыгерей")
t("proj.desc", "Projects of Kamshat Baktygerey: Smart Campus, Jedel.Group ERP testing, a BI dashboard and this website.",
  "Проекты Камшат Бактыгерей: Smart Campus, тестирование ERP Jedel.Group, BI-дашборд и этот сайт.",
  "Камшат Бақтыгерейдің жобалары: Smart Campus, Jedel.Group ERP тестілеуі, BI-дашборд және осы сайт.")
t("proj.h1", "Projects", "Проекты", "Жобалар")
t("proj.intro", "Real work from my courses. Each of them taught me something, so I wrote not only what the project is, but also what I learned. I link only repositories that are public.",
  "Реальные работы из моих курсов. Каждая чему-то меня научила, поэтому я написала не только о самом проекте, но и о том, что вынесла из него. Ссылки даю только на публичные репозитории.",
  "Курстарымдағы нақты жұмыстар. Әрқайсысы маған бір нәрсе үйретті, сондықтан жобаның өзін ғана емес, одан не үйренгенімді де жаздым. Тек ашық репозиторийлерге сілтеме беремін.")
t("proj.p1.h", "Smart Campus Room Availability Checker", "Smart Campus: проверка свободных аудиторий", "Smart Campus: бос аудиторияларды тексеру")
t("proj.p1.p", "A React and TypeScript app that checks whether a campus room can be booked. I went through the full team workflow: issues, a feature branch, a pull request, review and tests for the 120-minute booking rule. I learned that even a one-line change deserves a clear issue and a test.",
  "Приложение на React и TypeScript, которое проверяет, можно ли забронировать аудиторию. Я прошла весь командный процесс: issue, отдельную ветку, pull request, ревью и тесты для правила бронирования в 120 минут. Поняла, что даже изменение в одну строку заслуживает понятного issue и теста.",
  "Аудиторияны брондауға болатынын тексеретін React және TypeScript қосымшасы. Командалық процестің бәрінен өттім: issue, жеке тармақ, pull request, ревью және 120 минуттық брондау ережесінің тесттері. Бір жолдық өзгерістің өзі түсінікті issue мен тестке лайық екенін түсіндім.")
t("proj.p1.tags", "React, TypeScript, Git, Testing", "React, TypeScript, Git, тестирование", "React, TypeScript, Git, тестілеу")
t("proj.p2.h", "Jedel.Group ERP: testing and integration", "Jedel.Group ERP: тестирование и интеграция", "Jedel.Group ERP: тестілеу және интеграция")
t("proj.p2.p", "A team ERP system for suppliers, products and purchase orders (Angular, Django, PostgreSQL). I was responsible for testing and integration: I wrote and ran 10 integration test cases, reported defects with clear steps to reproduce and prepared weekly QA reports for the team. This role showed me how much a careful tester helps developers.",
  "Командная ERP-система для поставщиков, товаров и заказов (Angular, Django, PostgreSQL). Я отвечала за тестирование и интеграцию: написала и провела 10 интеграционных тест-кейсов, оформляла баг-репорты с понятными шагами воспроизведения и готовила для команды еженедельные QA-отчёты. Эта роль показала мне, как сильно внимательный тестировщик помогает разработчикам.",
  "Жеткізушілер, тауарлар және тапсырыстарға арналған командалық ERP жүйесі (Angular, Django, PostgreSQL). Мен тестілеу мен интеграцияға жауап бердім: 10 интеграциялық тест-кейс жазып, орындадым, қайталау қадамдары түсінікті қате есептерін жасадым және командаға апта сайынғы QA есептерін дайындадым. Бұл рөл мұқият тестілеушінің әзірлеушілерге қаншалықты көмектесетінін көрсетті.")
t("proj.p2.tags", "QA, Integration, PostgreSQL, Teamwork", "QA, интеграция, PostgreSQL, командная работа", "QA, интеграция, PostgreSQL, командалық жұмыс")
t("proj.p3.h", "Coffee market BI dashboard", "BI-дашборд рынка кофеен", "Кофехана нарығының BI-дашборды")
t("proj.p3.p", "I collected 25 real competitor prices from four Almaty coffee chains, cleaned the data, built KPIs and charts and calculated a break-even point for a student coffee kiosk. The data changed my first idea: instead of being the cheapest, it is wiser to offer quality at a fair middle price.",
  "Я собрала 25 реальных цен четырёх сетей кофеен Алматы, очистила данные, построила KPI и графики и рассчитала точку безубыточности для студенческого кофе-киоска. Данные изменили мою первую идею: вместо того чтобы быть самым дешёвым, разумнее предлагать качество по честной средней цене.",
  "Алматыдағы төрт кофехана желісінің 25 нақты бағасын жинап, деректерді тазаладым, KPI мен графиктер құрып, студенттік кофе киоскісінің залалсыздық нүктесін есептедім. Деректер бастапқы идеямды өзгертті: ең арзан болудан гөрі сапаны әділ орташа бағамен ұсыну ақылдырақ.")
t("proj.p3.tags", "Business intelligence, Python, KPIs", "Бизнес-аналитика, Python, KPI", "Бизнес-аналитика, Python, KPI")
t("proj.p4.h", "This website", "Этот сайт", "Осы сайт")
t("proj.p4.p", "Built through a documented vibe-coding workflow: requirements, UML, three languages, tests, AI-assisted review and deployment. I checked every fact on it myself.",
  "Создан по задокументированному процессу vibe coding: требования, UML, три языка, тесты, ревью с помощью AI и публикация. Каждый факт на нём я проверила сама.",
  "Құжатталған vibe coding процесі арқылы жасалды: талаптар, UML, үш тіл, тесттер, AI көмегімен ревью және жариялау. Ондағы әр фактіні өзім тексердім.")
t("proj.p4.tags", "HTML, CSS, JavaScript, i18n", "HTML, CSS, JavaScript, i18n", "HTML, CSS, JavaScript, i18n")
t("proj.repo", "Repository on GitHub", "Репозиторий на GitHub", "GitHub-тағы репозиторий")
t("proj.private", "Coursework, no public link", "Учебная работа, без публичной ссылки", "Оқу жұмысы, ашық сілтемесіз")

# ---------- hobbies ----------
t("hob.title", "Hobbies & clubs | Kamshat Baktygerey", "Хобби и клубы | Камшат Бактыгерей", "Хобби мен клубтар | Камшат Бақтыгерей")
t("hob.desc", "Drawings, music, cooking, achievements and student clubs of Kamshat Baktygerey.",
  "Рисунки, музыка, кулинария, достижения и студенческие клубы Камшат Бактыгерей.",
  "Камшат Бақтыгерейдің суреттері, музыкасы, аспаздығы, жетістіктері және студенттік клубтары.")
t("hob.h1", "Hobbies, achievements & clubs", "Хобби, достижения и клубы", "Хобби, жетістіктер және клубтар")
t("hob.art.h", "Drawing", "Рисование", "Сурет салу")
t("hob.art.p", "Drawing is the place where I rest and think. I draw portraits and characters with ink, pencil and oil pastels, often in the evening after classes. I like faces most of all, because one line can change the whole mood. All drawings below are my own.",
  "Рисование для меня место, где я отдыхаю и думаю. Я рисую портреты и персонажей тушью, карандашом и масляной пастелью, часто вечером после пар. Больше всего люблю рисовать лица, потому что одна линия может изменить всё настроение. Все рисунки ниже мои.",
  "Сурет салу мен үшін демалып, ойланатын орын. Портреттер мен кейіпкерлерді тушьпен, қарындашпен және майлы пастельмен саламын, көбіне сабақтан кейін кешке. Ең алдымен жүздерді салғанды ұнатамын, өйткені бір сызық бүкіл көңіл-күйді өзгерте алады. Төмендегі суреттердің бәрі өзімдікі.")
t("hob.a1", "Ink drawing: a girl in a kimono holding a fox mask", "Рисунок тушью: девушка в кимоно с маской лисы", "Тушьпен салынған сурет: кимоно киген, түлкі бетперде ұстаған қыз")
t("hob.a2", "Oil-pastel drawing: a girl with butterfly wings in warm colours", "Рисунок масляной пастелью: девушка с крыльями бабочки в тёплых тонах", "Майлы пастельмен салынған сурет: жылы түстердегі көбелек қанатты қыз")
t("hob.a3", "Pencil drawing: a smiling girl in a steampunk hat with a clock", "Рисунок карандашом: улыбающаяся девушка в стимпанк-шляпе с часами", "Қарындашпен салынған сурет: сағаты бар стимпанк қалпақ киген күлімдеген қыз")
t("hob.a4", "Pencil drawing: a crying girl among flowers", "Рисунок карандашом: плачущая девушка среди цветов", "Қарындашпен салынған сурет: гүлдер арасында жылап тұрған қыз")
t("hob.music.h", "Music", "Музыка", "Музыка")
t("hob.music.p", "Music has been with me since childhood. I studied at the city philharmonic in Aktau and still play the piano, the guitar and the dombra. The dombra is special for me: it connects me with home and with Kazakh culture.",
  "Музыка со мной с детства. Я окончила обучение при городской филармонии Актау и до сих пор играю на фортепиано, гитаре и домбре. Домбра для меня особенная: она связывает меня с домом и казахской культурой.",
  "Музыка менімен бала кезден бірге. Ақтау қалалық филармониясында оқыдым және әлі күнге дейін фортепиано, гитара және домбыра тартамын. Домбыра мен үшін ерекше: ол мені үйіммен және қазақ мәдениетімен байланыстырады.")
t("hob.m1", "Playing the classical guitar", "Игра на классической гитаре", "Классикалық гитарада ойнау")
t("hob.m2", "Hands on a digital piano keyboard", "Руки на клавишах цифрового фортепиано", "Цифрлық фортепиано пернелеріндегі қолдар")
t("hob.cook.h", "Cooking", "Кулинария", "Аспаздық")
t("hob.cook.p", "Cooking is my way to relax after a long day of study. I like simple, colourful home food and cooking for friends, because a shared meal makes any week better.",
  "Готовка мой способ отдохнуть после долгого учебного дня. Люблю простую и яркую домашнюю еду и готовить для друзей, потому что общий ужин делает любую неделю лучше.",
  "Тамақ әзірлеу ұзақ оқу күнінен кейін демалу тәсілім. Қарапайым әрі түрлі-түсті үй тағамын және достарыма тамақ әзірлегенді ұнатамын, өйткені бірге ішкен ас кез келген аптаны жақсартады.")
t("hob.c1", "Chicken with vegetables cooking in a pan", "Курица с овощами на сковороде", "Табадағы көкөніс қосылған тауық еті")
t("hob.ach.h", "Achievements", "Достижения", "Жетістіктер")
t("hob.ach1", "Graduated from Lyceum No. 11 (Aktau) with honours, 2024", "Окончила лицей №11 (Актау) с отличием, 2024", "№11 лицейді (Ақтау) үздік бітірдім, 2024")
t("hob.ach2", "Participant of school olympiads in informatics and mathematics", "Участница олимпиад по информатике и математике", "Информатика мен математикадан олимпиадаларға қатыстым")
t("hob.ach3", "Completed music studies at the Aktau city philharmonic", "Окончила музыкальное обучение при городской филармонии Актау", "Ақтау қалалық филармониясында музыкалық білім алдым")
t("hob.ach4", "Active student at school (school activist)", "Активистка в школе", "Мектептегі белсенді оқушы болдым")
t("hob.club.h", "Student clubs at KBTU", "Студенческие клубы КБТУ", "ҚБТУ студенттік клубтары")
t("hob.club.intro", "University for me is not only lectures. In clubs I found friends, new experiences and a balance between study and rest.",
  "Университет для меня не только лекции. В клубах я нашла друзей, новый опыт и баланс между учёбой и отдыхом.",
  "Университет мен үшін тек дәрістер емес. Клубтардан достар, жаңа тәжірибе және оқу мен демалыс арасындағы тепе-теңдікті таптым.")
t("hob.club1.h", "Faces", "Faces", "Faces")
t("hob.club1.p", "One of KBTU's student clubs: events, teamwork and new friends.",
  "Один из студенческих клубов КБТУ: мероприятия, командная работа и новые друзья.",
  "ҚБТУ студенттік клубтарының бірі: іс-шаралар, командалық жұмыс және жаңа достар.")
t("hob.club2.h", "Mountain Kings", "Mountain Kings", "Mountain Kings")
t("hob.club2.p", "A club for students who love the mountains around Almaty: trips, hikes and fresh air after studying.",
  "Клуб для студентов, которые любят горы вокруг Алматы: выезды, походы и свежий воздух после учёбы.",
  "Алматы маңындағы тауларды жақсы көретін студенттерге арналған клуб: сапарлар, жорықтар және оқудан кейінгі таза ауа.")
t("hob.club3.h", "Running club", "Running club", "Running club")
t("hob.club3.p", "Regular group runs with other students. Running clears my head and reminds me that progress comes step by step.",
  "Регулярные пробежки вместе с другими студентами. Бег очищает голову и напоминает, что прогресс приходит шаг за шагом.",
  "Басқа студенттермен бірге тұрақты жүгіру. Жүгіру ойымды тазартады және прогресс қадам сайын келетінін еске салады.")

# ---------- contact ----------
t("con.title", "Contact | Kamshat Baktygerey", "Контакты | Камшат Бактыгерей", "Байланыс | Камшат Бақтыгерей")
t("con.desc", "How to contact Kamshat Baktygerey and the privacy statement of this website.",
  "Как связаться с Камшат Бактыгерей и заявление о конфиденциальности сайта.",
  "Камшат Бақтыгереймен байланысу жолы және сайттың құпиялылық туралы мәлімдемесі.")
t("con.h1", "Contact", "Контакты", "Байланыс")
t("con.intro", "I am always happy to hear about study projects, internships or just a kind word. The easiest way to reach me is by email, and you can see my code on GitHub.",
  "Я всегда рада узнать об учебных проектах, стажировках или просто получить доброе слово. Проще всего связаться со мной по почте, а мой код можно посмотреть на GitHub.",
  "Оқу жобалары, тағылымдамалар туралы естісем немесе жай ғана жылы сөз алсам әрқашан қуанамын. Маған хабарласудың ең оңай жолы электрондық пошта, ал кодымды GitHub-тан көруге болады.")
t("con.email", "Email", "Почта", "Пошта")
t("con.form.h", "Write a message", "Написать сообщение", "Хабарлама жазу")
t("con.form.note", "The form does not send or store anything on the server: it opens your own email app with the message ready to send.",
  "Форма ничего не отправляет и не хранит на сервере: она открывает ваше почтовое приложение с готовым письмом.",
  "Пішін серверге ештеңе жібермейді және сақтамайды: ол дайын хатпен өз пошта қолданбаңызды ашады.")
t("con.name", "Your name", "Ваше имя", "Атыңыз")
t("con.msg", "Message", "Сообщение", "Хабарлама")
t("con.send", "Open in my email app", "Открыть в почтовом приложении", "Пошта қолданбасында ашу")
t("con.err.name", "Please enter your name (from 2 to 60 characters).", "Введите имя (от 2 до 60 символов).", "Атыңызды енгізіңіз (2-ден 60 таңбаға дейін).")
t("con.err.msg", "Please write a message (from 10 to 1000 characters).", "Напишите сообщение (от 10 до 1000 символов).", "Хабарлама жазыңыз (10-нан 1000 таңбаға дейін).")
t("con.ok", "Your email app should open now. If it does not, write to the address above.",
  "Сейчас откроется почтовое приложение. Если этого не произошло, напишите на адрес выше.",
  "Қазір пошта қолданбасы ашылады. Ашылмаса, жоғарыдағы мекенжайға жазыңыз.")
t("con.subject", "Message from your website", "Сообщение с вашего сайта", "Сайтыңыздан хабарлама")
t("priv.h", "Privacy statement", "Заявление о конфиденциальности", "Құпиялылық туралы мәлімдеме")
t("priv.p1", "This website has no analytics, no cookies and no login. It only remembers your chosen language in your own browser (localStorage).",
  "На сайте нет аналитики, cookie и входа в аккаунт. Он только запоминает выбранный язык в вашем браузере (localStorage).",
  "Сайтта аналитика, cookie және аккаунтқа кіру жоқ. Ол тек таңдалған тілді өз браузеріңізде (localStorage) есте сақтайды.")
t("priv.p2", "I deliberately do not publish my phone number, home address, grades or documents. All drawings and photos are my own.",
  "Я намеренно не публикую номер телефона, домашний адрес, оценки и документы. Все рисунки и фотографии мои.",
  "Телефон нөмірімді, үй мекенжайымды, бағаларымды және құжаттарымды әдейі жарияламаймын. Барлық сурет пен фото өзімдікі.")

# ---------- 404 ----------
t("nf.title", "Page not found | Kamshat Baktygerey", "Страница не найдена | Камшат Бактыгерей", "Бет табылмады | Камшат Бақтыгерей")
t("nf.desc", "The page you are looking for does not exist.", "Такой страницы нет.", "Мұндай бет жоқ.")
t("nf.h1", "Oops, this page got lost", "Ой, эта страница потерялась", "Ой, бұл бет адасып кетті")
t("nf.p", "Let's go back to the home page.", "Давайте вернёмся на главную.", "Басты бетке оралайық.")

# ---------- interactive features ----------
t("theme.night", "Switch to night mode", "Включить ночной режим", "Түнгі режимді қосу")
t("theme.day", "Switch to day mode", "Включить дневной режим", "Күндізгі режимді қосу")
t("home.iam", "I am", "Я", "Мен")
t("home.role1", "a curious tester", "любопытный тестировщик", "қызығушылығы мол тестілеуші")
t("home.role2", "an artist with a pencil", "художница с карандашом", "қарындашы бар суретші")
t("home.role3", "a dombra and piano player", "играю на домбре и фортепиано", "домбыра мен фортепиано тартамын")
t("home.role4", "a future ML engineer", "будущий ML-инженер", "болашақ ML инженері")
t("home.role5", "a morning runner", "бегаю по утрам", "таңертең жүгіремін")
t("home.rolesr", "I am a curious tester, an artist, a dombra and piano player, a future ML engineer and a runner.",
  "Я любопытный тестировщик, художница, играю на домбре и фортепиано, будущий ML-инженер и бегунья.",
  "Мен қызығушылығы мол тестілеуші, суретші, домбыра мен фортепиано тартатын, болашақ ML инженері және жүгірушімін.")
t("fact.h", "Flip the cards", "Переверни карточки", "Карточкаларды аудар")
t("fact.hint", "Click or tap a card to see what is behind the number.", "Нажми на карточку, чтобы узнать, что стоит за цифрой.", "Санның артында не тұрғанын білу үшін карточканы бас.")
t("fact1.n", "3", "3", "3")
t("fact1.f", "instruments I play", "инструмента, на которых я играю", "мен тартатын аспап")
t("fact1.b", "Piano, guitar and dombra. The dombra is my favourite: it sounds like home.", "Фортепиано, гитара и домбра. Домбра любимая: она звучит как дом.", "Фортепиано, гитара және домбыра. Ең сүйіктім домбыра: оның үні үйдей естіледі.")
t("fact2.n", "2", "2", "2")
t("fact2.f", "cities in my story", "города в моей истории", "қала менің тарихымда")
t("fact2.b", "Aktau by the Caspian Sea, where I grew up, and Almaty with its mountains, where I study now.", "Актау у Каспийского моря, где я выросла, и Алматы с горами, где я сейчас учусь.", "Мен өскен Каспий жағасындағы Ақтау және қазір оқып жүрген таулы Алматы.")
t("fact3.n", "10", "10", "10")
t("fact3.f", "integration tests I ran", "интеграционных тестов я провела", "интеграциялық тест өткіздім")
t("fact3.b", "In the Jedel.Group ERP project: 6 passed, 3 found real bugs, 1 needed a retest.", "В проекте Jedel.Group ERP: 6 прошли, 3 нашли настоящие баги, 1 потребовал повторной проверки.", "Jedel.Group ERP жобасында: 6-уы өтті, 3-еуі нақты қателерді тапты, 1-еуі қайта тексеруді қажет етті.")
t("fact4.n", "3", "3", "3")
t("fact4.f", "student clubs", "студенческих клуба", "студенттік клуб")
t("fact4.b", "Faces, Mountain Kings and the Running club. They keep my week balanced.", "Faces, Mountain Kings и Running club. Они делают мою неделю сбалансированной.", "Faces, Mountain Kings және Running club. Олар аптамды теңгерімді етеді.")
t("fact.flip", "Flip the card", "Перевернуть карточку", "Карточканы аудару")
t("gal.open", "Open the drawing in full size", "Открыть рисунок в полном размере", "Суретті толық өлшемде ашу")
t("gal.close", "Close", "Закрыть", "Жабу")
t("gal.prev", "Previous drawing", "Предыдущий рисунок", "Алдыңғы сурет")
t("gal.next", "Next drawing", "Следующий рисунок", "Келесі сурет")
t("sketch.h", "Draw with me", "Порисуй со мной", "Менімен бірге сал")
t("sketch.p", "A small canvas in my favourite colours. Draw something, then save it or clear the sheet.", "Маленький холст в моих любимых цветах. Нарисуй что-нибудь, а потом сохрани рисунок или очисти лист.", "Сүйікті түстерімдегі кішкентай кенеп. Бірдеңе салып, кейін суретті сақта немесе парақты тазала.")
t("sketch.canvas", "Drawing canvas. Draw with a mouse, finger or stylus.", "Холст для рисования. Рисуй мышкой, пальцем или стилусом.", "Сурет салуға арналған кенеп. Тінтуірмен, саусақпен немесе стилуспен сал.")
t("sketch.colors", "Brush colour", "Цвет кисти", "Қылқалам түсі")
t("sketch.c1", "Ink", "Тушь", "Тушь")
t("sketch.c2", "Sky blue", "Небесно-голубой", "Аспан көк")
t("sketch.c3", "Pastel yellow", "Пастельный жёлтый", "Пастель сары")
t("sketch.c4", "Soft pink", "Нежно-розовый", "Нәзік қызғылт")
t("sketch.size", "Brush size", "Толщина кисти", "Қылқалам жуандығы")
t("sketch.clear", "Clear", "Очистить", "Тазалау")
t("sketch.save", "Save as picture", "Сохранить картинку", "Сурет ретінде сақтау")
t("piano.h", "Play my piano", "Сыграй на моём пианино", "Менің фортепианомда ойна")
t("piano.p", "Press the keys with the mouse or use the keyboard letters A S D F G H J K. The button below plays a short melody.", "Нажимай на клавиши мышкой или используй буквы на клавиатуре A S D F G H J K. Кнопка ниже сыграет короткую мелодию.", "Пернелерді тінтуірмен бас немесе пернетақтадағы A S D F G H J K әріптерін қолдан. Төмендегі батырма қысқа әуен ойнайды.")
t("piano.label", "Piano keyboard, one octave", "Клавиатура пианино, одна октава", "Фортепиано пернетақтасы, бір октава")
t("piano.play", "Play a melody", "Сыграть мелодию", "Әуен ойнату")
t("piano.note", "Note", "Нота", "Нота")
