# -*- coding: utf-8 -*-
"""GreyStone site generator: RU (root), KZ (/kz), EN (/en)."""
import os, shutil

OUT = "/home/claude/greystone-new"
PHONE_DISPLAY = "+7 771 352 36 37"
PHONE_TEL = "+77713523637"
WA = "77713523637"
EMAIL = "sanacorp.manager@gmail.com"

# ---------------------------------------------------------------- content --
C = {
"ru": dict(
  lang="ru", dir="", prefix="", htmllang="ru",
  nav=["Главная","О компании","Услуги","Проекты","ОТ и ТБ","Документы","Контакты"],
  cta_nav="Оставить заявку",
  wa_text="Здравствуйте! Хочу получить консультацию по строительным работам.",
  wa_label="WhatsApp",
  footer_tag="Строительные, монтажные и инженерные работы с контролем качества, сроков и безопасности.",
  footer_sections="Разделы", footer_contacts="Контакты", footer_addr="г. Астана, Казахстан",
  footer_legal="Юридическое лицо", footer_legal_text="ТОО «SANA Corp», БИН 230540028526. Полные реквизиты — в разделе «Документы».",
  rights="Все права защищены.", up="Наверх ↑",
  # index
  i_title="GreyStone — строительная компания | Астана, Казахстан",
  i_desc="GreyStone — строительные, монтажные и инженерные работы для промышленных и коммерческих объектов Казахстана.",
  i_eyebrow="Строительство · Монтаж · Инженерные решения",
  i_marquee=["Строительно-монтажные работы","Инженерные сети","Демонтаж","Ремонт и отделка","Промышленные объекты","Охрана труда и ТБ","Проектная документация","Сдача под ключ"],
  i_h1="Строим и сдаём объекты по плану — безопасно и в срок",
  i_lead="GreyStone выполняет строительно-монтажные и инженерные работы на промышленных и коммерческих объектах: от допуска и ПОР до фотоотчёта и сдачи результата.",
  i_btn1="Получить консультацию", i_btn2="Смотреть проекты",
  i_stats=[("HSE","акцент на безопасность"),("ПОР","работа по процедурам"),("24/7","контроль процесса")],
  i_draw_label=("Объект под контролем","Планирование · Допуск · Выполнение · Сдача"),
  i_photo_kicker="Подрядная компания", i_photo_caption="Строительно-монтажные и инженерные работы по Казахстану",
  i_scroll="Листайте вниз",
  i_stats_big=[("5+","лет на рынке"),("200+","сданных объектов"),("100%","работа по договору"),("24/7","контроль качества")],
  show_eyebrow="Как идёт стройка", show_h2="Строительный процесс в движении",
  show_caption="Таймлапс строительства · смотреть",
  adv_eyebrow="Почему GreyStone", adv_h2="Подрядчик, за которого спокойно",
  adv=[("Фиксируем цену и сроки в договоре","Стоимость не меняется после подписания — вы защищены договором и законом РК."),
       ("Контроль качества по чек-листу","Каждый этап проверяем и перепроверяем, отправляем фотоотчёт по завершению."),
       ("Полный цикл под ключ","Берём на себя всё: материалы, технику, бригаду, документацию и сдачу объекта."),
       ("Безопасность по процедурам","ПОР, оценка рисков, допуски и СИЗ — работаем по требованиям ОТ и ТБ.")],
  proc_eyebrow="Процесс", proc_h2="Как мы работаем — от заявки до сдачи",
  proc=[("01","Заявка и консультация","Обсуждаем задачу, выезжаем на объект и уточняем объём работ."),
        ("02","Смета и ПОР","Готовим расчёт, план производства работ и согласуем график."),
        ("03","Производство работ","Выполняем по этапам с контролем качества и требований ОТ и ТБ."),
        ("04","Сдача объекта","Фотоотчёт, устранение замечаний и подписание актов.")],
  faq_eyebrow="Вопросы и ответы", faq_h2="Частые вопросы",
  faq=[("Вы работаете по договору?","Да. Все работы выполняем по договору с фиксированной ценой и сроками, защищёнными законом РК."),
       ("В каких городах вы работаете?","По всему Казахстану — выезжаем на объекты в любом регионе страны."),
       ("Готовите ли вы допуски и ПОР?","Да. Готовим ПОР, оценку рисков, допуски и СИЗ — работаем по требованиям ОТ и ТБ."),
       ("Как получить расчёт стоимости?","Заполните квиз на сайте или напишите нам в WhatsApp — пришлём предварительный расчёт в течение рабочего дня."),
       ("Даёте ли вы гарантию?","Да, на выполненные работы предоставляется гарантия по договору.")],
  quiz_eyebrow="Расчёт за минуту", quiz_h2="Рассчитайте стоимость работ за 4 шага",
  quiz_lead="Ответьте на несколько вопросов — мы подготовим предварительный расчёт и свяжемся с вами.",
  quiz_q=[("Какой тип работ нужен?",["Строительство объекта","Ремонт / отделка","Монтаж / инженерные сети","Демонтаж","Другое"]),
          ("Тип объекта?",["Промышленный","Коммерческий","Жилой / частный","Инфраструктура / вахта"]),
          ("Объём работ?",["До 100 м²","100–500 м²","500–2000 м²","Более 2000 м²","Затрудняюсь"]),
          ("Когда планируете начать?",["Сейчас","В течение месяца","1–3 месяца","Пока изучаю"])],
  quiz_back="Назад", quiz_next="Далее", quiz_step="Шаг", quiz_of="из",
  quiz_final_h="Куда отправить расчёт?", quiz_final_name="Ваше имя", quiz_final_phone="Телефон или WhatsApp",
  quiz_submit="Получить расчёт", quiz_note="Расчёт уйдёт нам в WhatsApp — ответим в течение рабочего дня.",
  quiz_done="Спасибо! Открываем WhatsApp с вашим расчётом — останется нажать «Отправить».",
  i_s1_eyebrow="Основные направления", i_s1_h2="Полный цикл — от заявки до сдачи объекта",
  i_s1_p="Услуги, проекты, безопасность и документация — всё, что нужно заказчику для уверенного решения.",
  i_cards=[("services","Услуги","Строительно-монтажные, ремонтные, инженерные и демонтажные работы."),
           ("projects","Проекты","Выполненные объекты: фото, описание задач и результата."),
           ("safety","ОТ и ТБ","Допуски, оценка рисков, ПОР, АБР и SLAM — безопасность как система."),
           ("documents","Документы","Реквизиты, сертификаты, лицензии, приказы и шаблоны.")],
  i_s2_eyebrow="Почему GreyStone", i_s2_h2="Подрядчик должен быть понятным и управляемым",
  i_s2_p="Заказчик всегда видит план, ответственных и текущий статус работ.",
  i_check=["Работа по утверждённому плану","Соблюдение требований ОТ и ТБ","Подготовка документации под объект","Фотоотчёт и закрытие замечаний"],
  i_progress=[("Планирование",95),("Безопасность",100),("Качество",92)],
  i_cta_h2="Нужна заявка прямо с сайта?", i_cta_p="Форма и WhatsApp-кнопка уже работают — опишите задачу, и мы свяжемся с вами.",
  i_cta_btn="Перейти к контактам",
  # about
  a_title="О компании — GreyStone", a_h1="Строительная компания с системным подходом",
  a_lead="GreyStone выполняет строительные, монтажные и инженерные работы для промышленных, коммерческих и производственных объектов.",
  a_eyebrow="О компании",
  a_s1_eyebrow="Кто мы", a_s1_h2="Работаем там, где важны допуск, процедуры и срок",
  a_s1_p="Команда GreyStone специализируется на объектах с высокими требованиями к безопасности и документации: промышленные площадки, вахтовые городки, действующие предприятия. Каждая задача проходит путь: осмотр, план, допуск, выполнение, сдача.",
  a_objects=["Промышленные объекты","Коммерческие помещения","Вахтовые городки и инфраструктура","Технические зоны и инженерные участки"],
  a_photo=("Место под фото компании","Команда, объекты, техника или строительная площадка — фото добавим после согласования."),
  a_s2_eyebrow="Для кого работаем", a_s2_h2="Клиенты и объекты",
  a_clients=[("factory","Промышленные предприятия","Работы на действующих объектах с требованиями допуска и безопасности."),
             ("building","Коммерческие помещения","Ремонт, реконструкция и подготовка помещений к эксплуатации."),
             ("camp","Вахтовые городки","Инфраструктурные, ремонтные и инженерные работы."),
             ("handshake","Подрядные организации","Выполнение отдельных видов работ и подготовка документации.")],
  # services
  s_title="Услуги — GreyStone", s_eyebrow="Услуги", s_h1="Направления работ GreyStone",
  s_lead="Каждое направление выполняется по плану, с допуском, контролем и сдачей результата.",
  s_cards=[("crane","Строительно-монтажные работы","Организация площадки, монтаж, демонтаж, восстановление, контроль качества и сдача результата."),
           ("brush","Ремонт помещений","Подготовка, отделка, восстановление и реконструкция внутренних помещений."),
           ("pipes","Инженерные сети","Работы с коммуникациями, узлами, техническими помещениями и инфраструктурой."),
           ("flame","Сварочные работы","Сварка с оформлением допусков, контролем швов и требованиями безопасности."),
           ("beam","Металлоконструкции","Монтаж, ремонт и усиление конструкций после согласования технического решения."),
           ("fence","Демонтажные работы","Безопасный демонтаж с ограждением зоны, выносом материалов и уборкой площадки."),
           ("bolt","Электромонтаж","Электромонтажные работы, освещение и подключение оборудования."),
           ("doc","Документация","ПОР, АБР, SLAM, оценка рисков, письма, приказы и исполнительные материалы.")],
  s_steps_eyebrow="Этапы", s_steps_h2="Как выполняются работы",
  s_steps=[("Заявка","Получаем задачу, сроки, ограничения и требования объекта."),
           ("Осмотр","Проверяем условия, риски, материалы и доступ к зоне работ."),
           ("Выполнение","Организуем бригаду, допуск, ограждение, СИЗ и контроль."),
           ("Сдача","Передаём результат, фотоотчёт и закрываем замечания.")],
  # projects
  p_title="Проекты — GreyStone", p_eyebrow="Проекты", p_h1="Портфолио и выполненные работы",
  p_lead="Реальные фото, описание объектов, сроки и результат — раздел пополняется.",
  p_cards=[("Промышленный объект","Монтаж и ремонт инженерной зоны","Описание выполненных работ, сроков и результата."),
           ("Коммерческое помещение","Реконструкция и отделка","Фотографии до/после и описание процесса."),
           ("Технический сервис","Восстановительные работы","Заказчик, объект, объём и закрытые замечания.")],
  p_gallery=("Место под галерею объектов","Сюда добавим 6–12 реальных фотографий: объект, процесс, команда, результат, фото до/после."),
  # safety
  h_title="ОТ и ТБ — GreyStone", h_eyebrow="ОТ и ТБ", h_h1="Безопасность — основа выполнения работ",
  h_lead="Работы выполняются не хаотично, а по процедурам: с оценкой рисков, допуском и контролем.",
  h_s1_eyebrow="Safety First", h_s1_h2="Система контроля перед началом работ",
  h_s1_p="Перед выполнением работ определяются опасности, меры контроля, ответственные лица и порядок допуска.",
  h_check=["Ограждение и обозначение зоны работ","Проверка СИЗ, инструмента и материалов","Оценка рисков и инструктаж","Контроль наряд-допуска и допуска персонала"],
  h_progress=[("Оценка рисков",100),("Проверка СИЗ",100),("Контроль допуска",95)],
  h_s2_eyebrow="Документы безопасности", h_s2_h2="Что применяется на объектах",
  h_cards=[("doc","ПОР","Проект организации работ: последовательность, ресурсы, меры контроля."),
           ("clipboard","АБР","Анализ безопасности работ с опасностями и мерами контроля."),
           ("check","SLAM","Быстрая проверка перед задачей: остановись, посмотри, оцени, управляй."),
           ("helmet","СИЗ","Каска, очки, перчатки, спецобувь, жилет и другие средства защиты.")],
  # documents
  d_title="Документы — GreyStone", d_eyebrow="Документы", d_h1="Реквизиты, сертификаты и шаблоны",
  d_lead="Официальные документы компании: реквизиты, регистрация, лицензии и внутренние процедуры.",
  d_cards=[("bank","Реквизиты компании","БИН, юридический адрес, банк, ИИК, БИК и контактные данные."),
           ("stamp","Свидетельство / регистрация","Сканы регистрационных документов — по запросу."),
           ("cert","Сертификаты и лицензии","Разрешения, сертификаты, допуски и подтверждающие документы."),
           ("doc","Приказы","Назначение ответственных лиц, производителя работ, пожарной безопасности."),
           ("clipboard","ПОР / АБР / SLAM","Примеры документации, которая применяется на объектах."),
           ("helmet","Политика ОТ и ТБ","Внутренние требования и правила безопасности.")],
  d_table_eyebrow="Реквизиты", d_table_h2="Карточка предприятия",
  d_table_field="Поле", d_table_value="Данные",
  d_table=[("Наименование","ТОО «SANA Corp» (бренд GreyStone)"),
           ("БИН","230540028526"),
           ("Директор","Акышбаев Азамат Бауыржанович"),
           ("Юридический адрес","г. Астана, Республика Казахстан"),
           ("Банковские реквизиты","Предоставляются по запросу"),
           ("Телефон",PHONE_DISPLAY),("Email",EMAIL)],
  # contacts
  c_title="Контакты — GreyStone", c_eyebrow="Контакты", c_h1="Оставить заявку на работы",
  c_lead="Опишите задачу — мы свяжемся с вами, уточним детали и предложим решение.",
  c_s1_eyebrow="Связаться", c_s1_h2="Контактные данные",
  c_hours="Пн–Сб, 9:00–18:00 (Астана)",
  c_form_name="Ваше имя", c_form_contact="Телефон или email", c_form_dir="Направление",
  c_form_msg="Что нужно выполнить?",
  c_form_opts=["Строительно-монтажные работы","Ремонт помещений","Инженерные работы","Документация","Другое"],
  c_form_btn="Отправить в WhatsApp",
  c_form_note="Заявка откроется в WhatsApp — останется только нажать «Отправить».",
  c_wa_tpl="Здравствуйте! Меня зовут {name}. Контакт: {contact}. Направление: {service}. Задача: {message}",
),
"kz": dict(
  lang="kz", dir="kz", prefix="../", htmllang="kk",
  nav=["Басты бет","Компания туралы","Қызметтер","Жобалар","ЕҚ және ТҚ","Құжаттар","Байланыс"],
  cta_nav="Өтінім қалдыру",
  wa_text="Сәлеметсіз бе! Құрылыс жұмыстары бойынша кеңес алғым келеді.",
  wa_label="WhatsApp",
  footer_tag="Сапаны, мерзімді және қауіпсіздікті бақылай отырып орындалатын құрылыс, монтаждау және инженерлік жұмыстар.",
  footer_sections="Бөлімдер", footer_contacts="Байланыс", footer_addr="Астана қ., Қазақстан",
  footer_legal="Заңды тұлға", footer_legal_text="«SANA Corp» ЖШС, БСН 230540028526. Толық деректемелер — «Құжаттар» бөлімінде.",
  rights="Барлық құқықтар қорғалған.", up="Жоғарыға ↑",
  i_title="GreyStone — құрылыс компаниясы | Астана, Қазақстан",
  i_desc="GreyStone — Қазақстанның өнеркәсіптік және коммерциялық нысандарына арналған құрылыс, монтаждау және инженерлік жұмыстар.",
  i_eyebrow="Құрылыс · Монтаждау · Инженерлік шешімдер",
  i_marquee=["Құрылыс-монтаждау жұмыстары","Инженерлік желілер","Бөлшектеу","Жөндеу және әрлеу","Өнеркәсіптік нысандар","Еңбекті қорғау және ҚТ","Жобалық құжаттама","Кілтпен тапсыру"],
  i_h1="Нысандарды жоспар бойынша — қауіпсіз әрі мерзімінде саламыз",
  i_lead="GreyStone өнеркәсіптік және коммерциялық нысандарда құрылыс-монтаждау және инженерлік жұмыстарды орындайды: рұқсаттама мен ЖҰЖ-дан бастап фотоесеп пен нәтижені тапсыруға дейін.",
  i_btn1="Кеңес алу", i_btn2="Жобаларды көру",
  i_stats=[("HSE","қауіпсіздікке басымдық"),("ЖҰЖ","рәсімдер бойынша жұмыс"),("24/7","процесті бақылау")],
  i_draw_label=("Нысан бақылауда","Жоспарлау · Рұқсаттама · Орындау · Тапсыру"),
  i_photo_kicker="Мердігер компания", i_photo_caption="Қазақстан бойынша құрылыс-монтаждау және инженерлік жұмыстар",
  i_scroll="Төмен қарай жылжытыңыз",
  i_stats_big=[("5+","нарықта жыл"),("200+","тапсырылған нысан"),("100%","шарт бойынша жұмыс"),("24/7","сапаны бақылау")],
  show_eyebrow="Құрылыс қалай жүреді", show_h2="Құрылыс процесі қозғалыста",
  show_caption="Құрылыс таймлапсы · қарау",
  adv_eyebrow="Неліктен GreyStone", adv_h2="Сенімді мердігер",
  adv=[("Бағаны және мерзімді шартта бекітеміз","Қол қойылғаннан кейін құны өзгермейді — сіз шартпен және ҚР заңымен қорғалғансыз."),
       ("Чек-лист бойынша сапаны бақылау","Әр кезеңді тексеріп, аяқталған соң фотоесеп жібереміз."),
       ("Кілтке дейін толық цикл","Материалдар, техника, бригада, құжаттама және нысанды тапсыру — бәрін өзімізге аламыз."),
       ("Рәсімдер бойынша қауіпсіздік","ЖҰЖ, тәуекелдерді бағалау, рұқсаттамалар және ЖҚҚ — ЕҚ және ТҚ талаптарымен жұмыс істейміз.")],
  proc_eyebrow="Процесс", proc_h2="Қалай жұмыс істейміз — өтінімнен тапсыруға дейін",
  proc=[("01","Өтінім және кеңес","Тапсырманы талқылаймыз, нысанға шығып, жұмыс көлемін нақтылаймыз."),
        ("02","Смета және ЖҰЖ","Есеп, жұмыс өндірісінің жоспарын дайындап, кестені келісеміз."),
        ("03","Жұмыстарды орындау","Сапа мен ЕҚ талаптарын бақылай отырып, кезең-кезеңмен орындаймыз."),
        ("04","Нысанды тапсыру","Фотоесеп, ескертулерді жою және актілерге қол қою.")],
  faq_eyebrow="Сұрақтар мен жауаптар", faq_h2="Жиі қойылатын сұрақтар",
  faq=[("Сіздер шарт бойынша жұмыс істейсіздер ме?","Иә. Барлық жұмыстарды ҚР заңымен қорғалған тіркелген баға мен мерзімі бар шарт бойынша орындаймыз."),
       ("Қай қалаларда жұмыс істейсіздер?","Бүкіл Қазақстан бойынша — елдің кез келген өңіріндегі нысандарға шығамыз."),
       ("Допуск пен ЖҰЖ дайындайсыздар ма?","Иә. ЖҰЖ, тәуекелдерді бағалау, рұқсаттар мен ЖҚҚ дайындаймыз — ЕҚ талаптары бойынша."),
       ("Құн есебін қалай алуға болады?","Сайттағы квизді толтырыңыз немесе WhatsApp-қа жазыңыз — жұмыс күні ішінде алдын ала есеп жібереміз."),
       ("Кепілдік бересіздер ме?","Иә, орындалған жұмыстарға шарт бойынша кепілдік беріледі.")],
  quiz_eyebrow="Бір минутта есептеу", quiz_h2="Жұмыс құнын 4 қадаммен есептеңіз",
  quiz_lead="Бірнеше сұраққа жауап беріңіз — біз алдын ала есеп дайындап, сізбен хабарласамыз.",
  quiz_q=[("Қандай жұмыс түрі қажет?",["Нысан салу","Жөндеу / әрлеу","Монтаждау / инженерлік желілер","Бөлшектеу","Басқа"]),
          ("Нысан түрі?",["Өнеркәсіптік","Коммерциялық","Тұрғын / жеке","Инфрақұрылым / вахта"]),
          ("Жұмыс көлемі?",["100 м²-ге дейін","100–500 м²","500–2000 м²","2000 м²-ден астам","Білмеймін"]),
          ("Қашан бастауды жоспарлайсыз?",["Қазір","Бір ай ішінде","1–3 ай","Әзірге қарап жүрмін"])],
  quiz_back="Артқа", quiz_next="Әрі қарай", quiz_step="Қадам", quiz_of="/",
  quiz_final_h="Есепті қайда жіберейік?", quiz_final_name="Атыңыз", quiz_final_phone="Телефон немесе WhatsApp",
  quiz_submit="Есепті алу", quiz_note="Есеп бізге WhatsApp-қа түседі — жұмыс күні ішінде жауап береміз.",
  quiz_done="Рақмет! WhatsApp-ты есебіңізбен ашамыз — «Жіберу» батырмасын басу ғана қалады.",
  i_s1_eyebrow="Негізгі бағыттар", i_s1_h2="Толық цикл — өтінімнен нысанды тапсыруға дейін",
  i_s1_p="Қызметтер, жобалар, қауіпсіздік және құжаттама — тапсырыс берушіге сенімді шешім қабылдау үшін қажеттінің бәрі.",
  i_cards=[("services","Қызметтер","Құрылыс-монтаждау, жөндеу, инженерлік және бөлшектеу жұмыстары."),
           ("projects","Жобалар","Орындалған нысандар: фото, міндеттер мен нәтиже сипаттамасы."),
           ("safety","ЕҚ және ТҚ","Рұқсаттамалар, тәуекелдерді бағалау, ЖҰЖ, ЖҚТ және SLAM — жүйелі қауіпсіздік."),
           ("documents","Құжаттар","Деректемелер, сертификаттар, лицензиялар, бұйрықтар және үлгілер.")],
  i_s2_eyebrow="Неліктен GreyStone", i_s2_h2="Мердігер түсінікті әрі басқарылатын болуы тиіс",
  i_s2_p="Тапсырыс беруші жоспарды, жауапты тұлғаларды және жұмыстың ағымдағы мәртебесін әрқашан көреді.",
  i_check=["Бекітілген жоспар бойынша жұмыс","ЕҚ және ТҚ талаптарын сақтау","Нысанға арналған құжаттаманы дайындау","Фотоесеп және ескертулерді жабу"],
  i_progress=[("Жоспарлау",95),("Қауіпсіздік",100),("Сапа",92)],
  i_cta_h2="Өтінімді сайттан-ақ қалдырғыңыз келе ме?", i_cta_p="Форма мен WhatsApp батырмасы жұмыс істейді — міндетті сипаттаңыз, біз сізбен хабарласамыз.",
  i_cta_btn="Байланысқа өту",
  a_title="Компания туралы — GreyStone", a_h1="Жүйелі тәсілі бар құрылыс компаниясы",
  a_lead="GreyStone өнеркәсіптік, коммерциялық және өндірістік нысандарға арналған құрылыс, монтаждау және инженерлік жұмыстарды орындайды.",
  a_eyebrow="Компания туралы",
  a_s1_eyebrow="Біз кімбіз", a_s1_h2="Рұқсаттама, рәсім және мерзім маңызды жерде жұмыс істейміз",
  a_s1_p="GreyStone командасы қауіпсіздік пен құжаттамаға қойылатын талаптары жоғары нысандарға маманданған: өнеркәсіптік алаңдар, вахталық қалашықтар, жұмыс істеп тұрған кәсіпорындар. Әр міндет мынадай жолдан өтеді: тексеру, жоспар, рұқсаттама, орындау, тапсыру.",
  a_objects=["Өнеркәсіптік нысандар","Коммерциялық үй-жайлар","Вахталық қалашықтар мен инфрақұрылым","Техникалық аймақтар мен инженерлік учаскелер"],
  a_photo=("Компания фотосына арналған орын","Команда, нысандар, техника немесе құрылыс алаңы — фотолар келісімнен кейін қосылады."),
  a_s2_eyebrow="Кім үшін жұмыс істейміз", a_s2_h2="Клиенттер мен нысандар",
  a_clients=[("factory","Өнеркәсіптік кәсіпорындар","Рұқсаттама мен қауіпсіздік талаптары бар жұмыс істеп тұрған нысандардағы жұмыстар."),
             ("building","Коммерциялық үй-жайлар","Жөндеу, қайта жаңарту және үй-жайларды пайдалануға дайындау."),
             ("camp","Вахталық қалашықтар","Инфрақұрылымдық, жөндеу және инженерлік жұмыстар."),
             ("handshake","Мердігер ұйымдар","Жекелеген жұмыс түрлерін орындау және құжаттаманы дайындау.")],
  s_title="Қызметтер — GreyStone", s_eyebrow="Қызметтер", s_h1="GreyStone жұмыс бағыттары",
  s_lead="Әр бағыт жоспар бойынша, рұқсаттамамен, бақылаумен және нәтижені тапсырумен орындалады.",
  s_cards=[("crane","Құрылыс-монтаждау жұмыстары","Алаңды ұйымдастыру, монтаждау, бөлшектеу, қалпына келтіру, сапаны бақылау және нәтижені тапсыру."),
           ("brush","Үй-жайларды жөндеу","Ішкі үй-жайларды дайындау, әрлеу, қалпына келтіру және қайта жаңарту."),
           ("pipes","Инженерлік желілер","Коммуникациялармен, тораптармен, техникалық үй-жайлармен және инфрақұрылыммен жұмыс."),
           ("flame","Дәнекерлеу жұмыстары","Рұқсаттамаларды рәсімдеп, жіктерді бақылай отырып, қауіпсіздік талаптарымен дәнекерлеу."),
           ("beam","Металл конструкциялар","Техникалық шешім келісілгеннен кейін конструкцияларды монтаждау, жөндеу және күшейту."),
           ("fence","Бөлшектеу жұмыстары","Аймақты қоршап, материалдарды шығарып, алаңды тазалай отырып қауіпсіз бөлшектеу."),
           ("bolt","Электр монтаждау","Электр монтаждау жұмыстары, жарықтандыру және жабдықты қосу."),
           ("doc","Құжаттама","ЖҰЖ (ПОР), ЖҚТ (АБР), SLAM, тәуекелдерді бағалау, хаттар, бұйрықтар және атқарушылық материалдар.")],
  s_steps_eyebrow="Кезеңдер", s_steps_h2="Жұмыстар қалай орындалады",
  s_steps=[("Өтінім","Міндетті, мерзімдерді, шектеулер мен нысан талаптарын қабылдаймыз."),
           ("Тексеру","Жағдайларды, тәуекелдерді, материалдарды және жұмыс аймағына қолжетімділікті тексереміз."),
           ("Орындау","Бригаданы, рұқсаттаманы, қоршауды, ЖҚҚ мен бақылауды ұйымдастырамыз."),
           ("Тапсыру","Нәтижені, фотоесепті тапсырамыз және ескертулерді жабамыз.")],
  p_title="Жобалар — GreyStone", p_eyebrow="Жобалар", p_h1="Портфолио және орындалған жұмыстар",
  p_lead="Нақты фотолар, нысандар сипаттамасы, мерзімдер мен нәтиже — бөлім толықтырылып отырады.",
  p_cards=[("Өнеркәсіптік нысан","Инженерлік аймақты монтаждау және жөндеу","Орындалған жұмыстардың, мерзімдер мен нәтиженің сипаттамасы."),
           ("Коммерциялық үй-жай","Қайта жаңарту және әрлеу","Дейін/кейін фотолары және процесс сипаттамасы."),
           ("Техникалық сервис","Қалпына келтіру жұмыстары","Тапсырыс беруші, нысан, көлем және жабылған ескертулер.")],
  p_gallery=("Нысандар галереясына арналған орын","Мұнда 6–12 нақты фото қосылады: нысан, процесс, команда, нәтиже, дейін/кейін фотолары."),
  h_title="ЕҚ және ТҚ — GreyStone", h_eyebrow="ЕҚ және ТҚ", h_h1="Қауіпсіздік — жұмысты орындаудың негізі",
  h_lead="Жұмыстар бейберекет емес, рәсімдер бойынша орындалады: тәуекелдерді бағалау, рұқсаттама және бақылаумен.",
  h_s1_eyebrow="Safety First", h_s1_h2="Жұмыс басталар алдындағы бақылау жүйесі",
  h_s1_p="Жұмысты орындамас бұрын қауіптер, бақылау шаралары, жауапты тұлғалар және рұқсаттама тәртібі айқындалады.",
  h_check=["Жұмыс аймағын қоршау және белгілеу","ЖҚҚ, құрал мен материалдарды тексеру","Тәуекелдерді бағалау және нұсқама","Наряд-рұқсаттама мен персонал рұқсаттамасын бақылау"],
  h_progress=[("Тәуекелдерді бағалау",100),("ЖҚҚ тексеру",100),("Рұқсаттаманы бақылау",95)],
  h_s2_eyebrow="Қауіпсіздік құжаттары", h_s2_h2="Нысандарда не қолданылады",
  h_cards=[("doc","ЖҰЖ (ПОР)","Жұмыстарды ұйымдастыру жобасы: реттілік, ресурстар, бақылау шаралары."),
           ("clipboard","ЖҚТ (АБР)","Қауіптер мен бақылау шаралары көрсетілген жұмыс қауіпсіздігін талдау."),
           ("check","SLAM","Міндет алдындағы жылдам тексеру: тоқта, қара, бағала, басқар."),
           ("helmet","ЖҚҚ (СИЗ)","Каска, көзілдірік, қолғап, арнайы аяқ киім, кеудеше және басқа қорғаныс құралдары.")],
  d_title="Құжаттар — GreyStone", d_eyebrow="Құжаттар", d_h1="Деректемелер, сертификаттар және үлгілер",
  d_lead="Компанияның ресми құжаттары: деректемелер, тіркеу, лицензиялар және ішкі рәсімдер.",
  d_cards=[("bank","Компания деректемелері","БСН, заңды мекенжай, банк, ЖСК, БСК және байланыс деректері."),
           ("stamp","Куәлік / тіркеу","Тіркеу құжаттарының сканерленген көшірмелері — сұрау бойынша."),
           ("cert","Сертификаттар мен лицензиялар","Рұқсаттар, сертификаттар, рұқсаттамалар және растайтын құжаттар."),
           ("doc","Бұйрықтар","Жауапты тұлғаларды, жұмыс өндірушісін, өрт қауіпсіздігін тағайындау."),
           ("clipboard","ЖҰЖ / ЖҚТ / SLAM","Нысандарда қолданылатын құжаттама үлгілері."),
           ("helmet","ЕҚ және ТҚ саясаты","Ішкі талаптар мен қауіпсіздік ережелері.")],
  d_table_eyebrow="Деректемелер", d_table_h2="Кәсіпорын карточкасы",
  d_table_field="Өріс", d_table_value="Деректер",
  d_table=[("Атауы","«SANA Corp» ЖШС (GreyStone бренді)"),
           ("БСН","230540028526"),
           ("Директор","Ақышбаев Азамат Бауыржанұлы"),
           ("Заңды мекенжай","Астана қ., Қазақстан Республикасы"),
           ("Банк деректемелері","Сұрау бойынша беріледі"),
           ("Телефон",PHONE_DISPLAY),("Email",EMAIL)],
  c_title="Байланыс — GreyStone", c_eyebrow="Байланыс", c_h1="Жұмыстарға өтінім қалдыру",
  c_lead="Міндетті сипаттаңыз — біз сізбен хабарласып, мән-жайларды нақтылап, шешім ұсынамыз.",
  c_s1_eyebrow="Хабарласу", c_s1_h2="Байланыс деректері",
  c_hours="Дс–Сб, 9:00–18:00 (Астана)",
  c_form_name="Атыңыз", c_form_contact="Телефон немесе email", c_form_dir="Бағыт",
  c_form_msg="Қандай жұмыс орындау керек?",
  c_form_opts=["Құрылыс-монтаждау жұмыстары","Үй-жайларды жөндеу","Инженерлік жұмыстар","Құжаттама","Басқа"],
  c_form_btn="WhatsApp-қа жіберу",
  c_form_note="Өтінім WhatsApp-та ашылады — «Жіберу» батырмасын басу ғана қалады.",
  c_wa_tpl="Сәлеметсіз бе! Менің атым {name}. Байланыс: {contact}. Бағыт: {service}. Міндет: {message}",
),
"en": dict(
  lang="en", dir="en", prefix="../", htmllang="en",
  nav=["Home","About","Services","Projects","HSE","Documents","Contacts"],
  cta_nav="Request a quote",
  wa_text="Hello! I would like to get a consultation on construction works.",
  wa_label="WhatsApp",
  footer_tag="Construction, installation and engineering works with control over quality, deadlines and safety.",
  footer_sections="Sections", footer_contacts="Contacts", footer_addr="Astana, Kazakhstan",
  footer_legal="Legal entity", footer_legal_text="SANA Corp LLP, BIN 230540028526. Full details — in the Documents section.",
  rights="All rights reserved.", up="Back to top ↑",
  i_title="GreyStone — construction company | Astana, Kazakhstan",
  i_desc="GreyStone — construction, installation and engineering works for industrial and commercial facilities in Kazakhstan.",
  i_eyebrow="Construction · Installation · Engineering",
  i_marquee=["Construction & assembly","Engineering networks","Demolition","Renovation & finishing","Industrial facilities","Health, Safety & Environment","Project documentation","Turnkey delivery"],
  i_h1="We build and deliver — safely, on plan and on time",
  i_lead="GreyStone performs construction, installation and engineering works at industrial and commercial sites: from permits and method statements to photo reports and handover.",
  i_btn1="Get a consultation", i_btn2="View projects",
  i_stats=[("HSE","safety-first approach"),("PTW","work by procedures"),("24/7","process control")],
  i_draw_label=("Site under control","Planning · Permit · Execution · Handover"),
  i_photo_kicker="Contractor", i_photo_caption="Construction, installation and engineering works across Kazakhstan",
  i_scroll="Scroll down",
  i_stats_big=[("5+","years on the market"),("200+","completed projects"),("100%","work under contract"),("24/7","quality control")],
  show_eyebrow="Construction in motion", show_h2="The building process, sped up",
  show_caption="Construction timelapse · watch",
  adv_eyebrow="Why GreyStone", adv_h2="A contractor you can rely on",
  adv=[("Price and deadlines fixed in the contract","The cost does not change after signing — you are protected by the contract and the law."),
       ("Quality control by checklist","We check and re-check every stage and send a photo report on completion."),
       ("Full turnkey cycle","We handle everything: materials, machinery, crew, documentation and handover."),
       ("Safety by procedure","Method statements, risk assessment, permits and PPE — we work to HSE requirements.")],
  proc_eyebrow="Process", proc_h2="How we work — from request to handover",
  proc=[("01","Request & consultation","We discuss the task, visit the site and clarify the scope of work."),
        ("02","Estimate & work plan","We prepare the costing and work execution plan, and agree the schedule."),
        ("03","Execution","We work in stages with quality control and full HSE compliance."),
        ("04","Handover","Photo report, fixing of remarks and signing of acceptance acts.")],
  faq_eyebrow="Questions & answers", faq_h2="Frequently asked questions",
  faq=[("Do you work under contract?","Yes. All works are carried out under a contract with a fixed price and deadlines protected by the law of Kazakhstan."),
       ("Which cities do you cover?","All of Kazakhstan — we travel to sites in any region of the country."),
       ("Do you handle permits and work plans?","Yes. We prepare work plans, risk assessments, permits and PPE — in line with HSE requirements."),
       ("How do I get an estimate?","Fill in the quiz on the site or message us on WhatsApp — we'll send a preliminary estimate within a business day."),
       ("Do you provide a warranty?","Yes, completed works come with a contractual warranty.")],
  quiz_eyebrow="Estimate in a minute", quiz_h2="Estimate your project in 4 steps",
  quiz_lead="Answer a few questions — we will prepare a preliminary estimate and get back to you.",
  quiz_q=[("What type of work do you need?",["New construction","Renovation / finishing","Installation / utilities","Dismantling","Other"]),
          ("Type of facility?",["Industrial","Commercial","Residential / private","Infrastructure / camp"]),
          ("Scope of work?",["Up to 100 m²","100–500 m²","500–2000 m²","Over 2000 m²","Not sure"]),
          ("When do you plan to start?",["Now","Within a month","1–3 months","Just researching"])],
  quiz_back="Back", quiz_next="Next", quiz_step="Step", quiz_of="of",
  quiz_final_h="Where to send the estimate?", quiz_final_name="Your name", quiz_final_phone="Phone or WhatsApp",
  quiz_submit="Get the estimate", quiz_note="The estimate goes to us via WhatsApp — we reply within a business day.",
  quiz_done="Thanks! Opening WhatsApp with your estimate — just press Send.",
  i_s1_eyebrow="Key areas", i_s1_h2="Full cycle — from request to handover",
  i_s1_p="Services, projects, safety and documentation — everything a client needs to make a confident decision.",
  i_cards=[("services","Services","Construction, installation, renovation, engineering and dismantling works."),
           ("projects","Projects","Completed sites: photos, scope and results."),
           ("safety","HSE","Permits, risk assessment, method statements, JSA and SLAM — safety as a system."),
           ("documents","Documents","Company details, certificates, licenses, orders and templates.")],
  i_s2_eyebrow="Why GreyStone", i_s2_h2="A contractor should be transparent and manageable",
  i_s2_p="The client always sees the plan, the people responsible and the current status of works.",
  i_check=["Work according to the approved plan","Compliance with HSE requirements","Site-specific documentation","Photo reports and punch-list close-out"],
  i_progress=[("Planning",95),("Safety",100),("Quality",92)],
  i_cta_h2="Need to send a request right from the site?", i_cta_p="The form and the WhatsApp button are live — describe your task and we will get back to you.",
  i_cta_btn="Go to contacts",
  a_title="About — GreyStone", a_h1="A construction company with a systematic approach",
  a_lead="GreyStone performs construction, installation and engineering works for industrial, commercial and production facilities.",
  a_eyebrow="About",
  a_s1_eyebrow="Who we are", a_s1_h2="We work where permits, procedures and deadlines matter",
  a_s1_p="The GreyStone team specializes in sites with strict safety and documentation requirements: industrial sites, shift camps, operating facilities. Every task follows the path: survey, plan, permit, execution, handover.",
  a_objects=["Industrial facilities","Commercial premises","Shift camps and infrastructure","Technical zones and utility areas"],
  a_photo=("Company photo placeholder","Team, sites, equipment or a construction site — photos will be added after approval."),
  a_s2_eyebrow="Who we work for", a_s2_h2="Clients and facilities",
  a_clients=[("factory","Industrial companies","Works at operating facilities with permit and safety requirements."),
             ("building","Commercial premises","Renovation, reconstruction and preparing premises for operation."),
             ("camp","Shift camps","Infrastructure, repair and engineering works."),
             ("handshake","Contractors","Performing specific work types and preparing documentation.")],
  s_title="Services — GreyStone", s_eyebrow="Services", s_h1="GreyStone work areas",
  s_lead="Every area is delivered by plan, with permits, control and formal handover.",
  s_cards=[("crane","Construction & installation","Site setup, installation, dismantling, restoration, quality control and handover."),
           ("brush","Premises renovation","Preparation, finishing, restoration and reconstruction of interiors."),
           ("pipes","Utility networks","Works with utilities, nodes, technical rooms and infrastructure."),
           ("flame","Welding works","Welding with permits, weld inspection and safety requirements."),
           ("beam","Steel structures","Installation, repair and reinforcement of structures after technical approval."),
           ("fence","Dismantling","Safe dismantling with zone barricading, material removal and site cleanup."),
           ("bolt","Electrical works","Electrical installation, lighting and equipment connection."),
           ("doc","Documentation","Method statements, JSA, SLAM, risk assessments, letters, orders and as-built materials.")],
  s_steps_eyebrow="Stages", s_steps_h2="How the work is done",
  s_steps=[("Request","We receive the task, deadlines, constraints and site requirements."),
           ("Survey","We check conditions, risks, materials and access to the work zone."),
           ("Execution","We organize the crew, permits, barricading, PPE and control."),
           ("Handover","We deliver the result, the photo report and close out punch items.")],
  p_title="Projects — GreyStone", p_eyebrow="Projects", p_h1="Portfolio and completed works",
  p_lead="Real photos, site descriptions, timelines and results — the section keeps growing.",
  p_cards=[("Industrial facility","Installation and repair of a utility zone","Description of completed works, timeline and result."),
           ("Commercial premises","Reconstruction and finishing","Before/after photos and process description."),
           ("Technical service","Restoration works","Client, facility, scope and closed punch items.")],
  p_gallery=("Project gallery placeholder","We will add 6–12 real photos here: site, process, team, result, before/after."),
  h_title="HSE — GreyStone", h_eyebrow="HSE", h_h1="Safety is the foundation of every job",
  h_lead="Works follow procedures, not chaos: with risk assessment, permits and control.",
  h_s1_eyebrow="Safety First", h_s1_h2="Control system before work starts",
  h_s1_p="Before work begins we identify hazards, control measures, responsible persons and the permit procedure.",
  h_check=["Barricading and marking the work zone","Checking PPE, tools and materials","Risk assessment and briefing","Permit-to-work and personnel access control"],
  h_progress=[("Risk assessment",100),("PPE checks",100),("Permit control",95)],
  h_s2_eyebrow="Safety documents", h_s2_h2="What we use on site",
  h_cards=[("doc","Method statement","Work organization plan: sequence, resources, control measures."),
           ("clipboard","JSA","Job safety analysis with hazards and control measures."),
           ("check","SLAM","Quick check before a task: Stop, Look, Assess, Manage."),
           ("helmet","PPE","Helmet, glasses, gloves, safety boots, vest and other protective equipment.")],
  d_title="Documents — GreyStone", d_eyebrow="Documents", d_h1="Company details, certificates and templates",
  d_lead="Official company documents: details, registration, licenses and internal procedures.",
  d_cards=[("bank","Company details","BIN, legal address, bank, IBAN, BIC and contact details."),
           ("stamp","Registration certificate","Scans of registration documents — on request."),
           ("cert","Certificates and licenses","Permits, certificates, qualifications and supporting documents."),
           ("doc","Orders","Appointment of responsible persons, works supervisor, fire safety."),
           ("clipboard","Method statements / JSA / SLAM","Examples of documentation used on site."),
           ("helmet","HSE policy","Internal requirements and safety rules.")],
  d_table_eyebrow="Details", d_table_h2="Company card",
  d_table_field="Field", d_table_value="Value",
  d_table=[("Name","SANA Corp LLP (GreyStone brand)"),
           ("BIN","230540028526"),
           ("Director","Azamat Akyshbayev"),
           ("Legal address","Astana, Republic of Kazakhstan"),
           ("Bank details","Available on request"),
           ("Phone",PHONE_DISPLAY),("Email",EMAIL)],
  c_title="Contacts — GreyStone", c_eyebrow="Contacts", c_h1="Request our services",
  c_lead="Describe your task — we will contact you, clarify the details and propose a solution.",
  c_s1_eyebrow="Get in touch", c_s1_h2="Contact details",
  c_hours="Mon–Sat, 9:00–18:00 (Astana)",
  c_form_name="Your name", c_form_contact="Phone or email", c_form_dir="Work area",
  c_form_msg="What needs to be done?",
  c_form_opts=["Construction & installation","Premises renovation","Engineering works","Documentation","Other"],
  c_form_btn="Send via WhatsApp",
  c_form_note="The request opens in WhatsApp — just press “Send”.",
  c_wa_tpl="Hello! My name is {name}. Contact: {contact}. Work area: {service}. Task: {message}",
)}

PAGES = ["index","about","services","projects","safety","documents","contacts"]

# ----------------------------------------------------------------- icons --
def icon(name):
    P = {
    "services":'<path d="M3 21h18M5 21V8l6-4 6 4v13M9 21v-5h6v5M9 11h.01M15 11h.01"/>',
    "projects":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 15l5-5 4 4 3-3 6 6"/>',
    "safety":'<path d="M12 3l8 3v5c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6l8-3z"/><path d="M9 12l2 2 4-4"/>',
    "documents":'<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "factory":'<path d="M3 21h18M5 21V11l5 3v-3l5 3v-3l4 2v8"/><path d="M7 7V4h3v4"/>',
    "building":'<rect x="5" y="3" width="14" height="18"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M11 21v-3h2v3"/>',
    "camp":'<path d="M12 4L3 20h18L12 4z"/><path d="M12 12l-4 8M12 12l4 8"/>',
    "handshake":'<path d="M4 11l4-4 4 2 4-3 4 4-5 6a3 3 0 01-4 .5L8 14l-4-3z"/><path d="M8 14l3 3"/>',
    "crane":'<path d="M3 21h18M7 21V6h2v15M7 6l12 0M19 6v4M19 10l-1.5 2h3L19 10zM12 6v3"/>',
    "brush":'<path d="M4 14l8-8 4 4-8 8H4v-4z"/><path d="M13 5l3-2 3 3-2 3"/>',
    "pipes":'<path d="M4 6h8a4 4 0 014 4v8M4 10h8M16 18h4M4 6V4M4 10v2"/>',
    "flame":'<path d="M12 3s5 4 5 9a5 5 0 01-10 0c0-3 2-5 2-5s.5 2 2 2c0-3 1-6 1-6z"/>',
    "beam":'<path d="M4 5h16M4 19h16M8 5v14M16 5v14M8 9h8M8 15h8"/>',
    "fence":'<path d="M5 21V8l2-3 2 3v13M15 21V8l2-3 2 3v13M3 12h18M3 17h18"/>',
    "bolt":'<path d="M13 2L5 13h6l-1 9 8-12h-6l1-8z"/>',
    "doc":'<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "clipboard":'<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4a3 3 0 016 0M9 11h6M9 15h6"/>',
    "check":'<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
    "helmet":'<path d="M4 16a8 8 0 0116 0M2 16h20v3H2zM12 5v3"/>',
    "bank":'<path d="M3 9l9-5 9 5M4 9v9M9 9v9M15 9v9M20 9v9M2 21h20"/>',
    "stamp":'<path d="M9 4h6v6a4 4 0 01-1 3h-4a4 4 0 01-1-3V4zM6 17h12v4H6z"/><path d="M8 13h8l1 4H7l1-4z"/>',
    "cert":'<circle cx="12" cy="9" r="5"/><path d="M9 13l-2 8 5-3 5 3-2-8"/>',
    "phone":'<path d="M5 4h4l2 5-2.5 1.5a12 12 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
    "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "pin":'<path d="M12 21s7-6 7-11a7 7 0 10-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    }
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

# ----------------------------------------------------------- hero media --
def hero_media(t):
    """Cinematic hero visual: full-bleed photo slot with graceful fallback."""
    return f'''<div class="hero__media reveal-soft">
<div class="hero__photo" role="img" aria-label="{t["i_photo_caption"]}">
<div class="hero__noimg"><span class="hero__noimg-mark">GS</span></div>
</div>
<div class="hero__scrim"></div>
<div class="hero__plate">
<span class="hero__kicker">{t["i_photo_kicker"]}</span>
<strong>{t["i_photo_caption"]}</strong>
</div>
</div>'''

# ------------------------------------------------------------- fragments --
def lang_switch(page, lang):
    cur = C[lang]["lang"]
    def href(target):
        if target == "ru":
            return f"../{page}.html" if cur != "ru" else f"{page}.html"
        if cur == "ru":
            return f"{target}/{page}.html"
        return f"{page}.html" if target == cur else f"../{target}/{page}.html"
    items = []
    for code, label in [("ru","RU"),("kz","KZ"),("en","EN")]:
        cls = ' class="active"' if code == cur else ""
        items.append(f'<a{cls} href="{href(code)}" hreflang="{code}">{label}</a>')
    return '<div class="lang">' + "".join(items) + "</div>"

def header(page, lang):
    t = C[lang]; p = t["prefix"]
    links = ""
    for i, pg in enumerate(PAGES):
        active = ' class="active"' if pg == page else ""
        links += f'<a{active} href="{pg}.html">{t["nav"][i]}</a>'
    return f'''<header class="site-header"><nav class="navbar container">
<a class="logo" href="index.html"><span class="logo__icon">GS</span><span class="logo__text">Grey<b>Stone</b></span></a>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<div class="nav-links" id="navLinks">{links}{lang_switch(page, lang)}
<a class="nav-cta" href="contacts.html">{t["cta_nav"]}</a></div></nav></header>'''

def footer(lang):
    t = C[lang]
    sec = "".join(f'<a href="{pg}.html">{t["nav"][i]}</a>' for i, pg in
                  [(1,"about"),(2,"services"),(3,"projects"),(5,"documents")])
    return f'''<a class="float-wa" href="https://wa.me/{WA}?text={t["wa_text"]}" target="_blank" rel="noopener">{icon("phone")}<span>{t["wa_label"]}</span></a>
<footer class="footer"><div class="container footer__grid">
<div><a class="logo" href="index.html"><span class="logo__icon">GS</span><span class="logo__text">Grey<b>Stone</b></span></a><p>{t["footer_tag"]}</p></div>
<div><h4>{t["footer_sections"]}</h4>{sec}</div>
<div><h4>{t["footer_contacts"]}</h4><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><a href="mailto:{EMAIL}">{EMAIL}</a><p>{t["footer_addr"]}</p></div>
<div><h4>{t["footer_legal"]}</h4><p>{t["footer_legal_text"]}</p></div></div>
<div class="footer__bottom container"><span>© <span data-year></span> GreyStone. {t["rights"]}</span><a href="#top">{t["up"]}</a></div>
</footer><script src="{t["prefix"]}assets/js/main.js"></script>'''

def shell(page, lang, title, desc, body):
    t = C[lang]; p = t["prefix"]
    return f'''<!DOCTYPE html>
<html lang="{t["htmllang"]}"><head>
<meta charset="UTF-8"><script>document.documentElement.classList.add("js");try{{var t=localStorage.getItem("gs-theme")||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light");document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script><meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#F3F6FA">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&family=Source+Sans+3:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/css/style.css"><link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
</head><body id="top">
{header(page, lang)}
<main>
{body}
</main>
{footer(lang)}
</body></html>'''

def page_hero(eyebrow, h1, lead):
    return f'''<section class="page-hero"><div class="blueprint-bg"></div><div class="container">
<p class="eyebrow reveal">{eyebrow}</p><h1 class="reveal">{h1}</h1><p class="lead reveal">{lead}</p>
</div><div class="ticks"></div></section>'''

def cards_grid(items, cls="cards", link=False):
    out = ""
    for it in items:
        if link:
            ic, title, desc = it
            out += f'<a class="card reveal" href="{ic}.html"><div class="card__icon">{icon(ic)}</div><h3>{title}</h3><p>{desc}</p><span class="card__arrow">→</span></a>'
        else:
            ic, title, desc = it
            out += f'<div class="card reveal"><div class="card__icon">{icon(ic)}</div><h3>{title}</h3><p>{desc}</p></div>'
    return f'<div class="{cls}">{out}</div>'

def checklist(items):
    return '<ul class="check-list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def progress_panel(rows):
    out = ""
    for name, v in rows:
        out += f'<div class="progress-row"><span>{name}</span><b>{v}%</b></div><div class="progress"><i style="--w:{v}%"></i></div>'
    return f'<div class="panel reveal">{out}</div>'

# ----------------------------------------------------------------- pages --
def page_index(lang):
    t = C[lang]
    hero_stats = "".join(f'<div><strong>{a}</strong><span>{b}</span></div>' for a, b in t["i_stats"])
    big = "".join(f'<div class="stat reveal"><strong>{a}</strong><span>{b}</span></div>' for a, b in t["i_stats_big"])
    adv = "".join(f'<div class="adv reveal"><span class="adv__num">{i:02d}</span><h3>{h}</h3><p>{p}</p></div>' for i,(h,p) in enumerate(t["adv"],1))
    marq = "".join(f'<li>{x}</li>' for x in t["i_marquee"])
    marquee = f'<div class="marquee-band" aria-hidden="true"><div class="marquee"><ul class="marquee__row">{marq}</ul><ul class="marquee__row">{marq}</ul></div></div>'
    proc = "".join(f'<div class="timeline__item reveal"><span>{n}</span><h3>{h}</h3><p>{p}</p></div>' for n,h,p in t["proc"])
    faq = "".join(f'<details class="faq__item"><summary>{q}</summary><div class="faq__a">{a}</div></details>' for q,a in t["faq"])
    pre = "" if lang == "ru" else "../"
    sound_labels = {"ru": ("Включить звук", "Выключить звук"),
                    "kz": ("Дыбысты қосу", "Дыбысты өшіру"),
                    "en": ("Unmute", "Mute")}
    hint_labels = {"ru": "Наведите курсор, чтобы посмотреть",
                   "kz": "Көру үшін курсорды апарыңыз",
                   "en": "Hover to play"}
    reel_aria = {"ru": "Таймлапс строительства — наведите курсор, чтобы воспроизвести",
                 "kz": "Құрылыс таймлапсы — көру үшін курсорды апарыңыз",
                 "en": "Construction timelapse — hover to play"}
    s_on, s_off = sound_labels[lang]
    hint = hint_labels[lang]
    play_svg = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
    caption = t["show_caption"].split(" · ")[0]
    showreel = f'<div class="showreel reveal" tabindex="0" aria-label="{reel_aria[lang]}"><video class="showreel__video" src="{pre}assets/video/timelapse.mp4" poster="{pre}assets/img/hero.jpg" muted loop playsinline preload="metadata"></video><span class="showreel__badge" aria-hidden="true">{play_svg}</span><button class="showreel__sound" type="button" aria-label="{s_on}" aria-pressed="false" data-label-on="{s_on}" data-label-off="{s_off}"></button><div class="showreel__overlay"><span class="showreel__caption">{caption}</span><span class="showreel__hint">{hint}</span></div></div>'
    # quiz data as JS
    import json as _j
    qjson = _j.dumps([{"q":q,"a":a} for q,a in t["quiz_q"]], ensure_ascii=False)
    body = f'''<section class="hero">
{hero_media(t)}
<div class="container hero__content">
<div class="hero__text">
<p class="eyebrow reveal-soft">{t["i_eyebrow"]}</p>
<h1 class="reveal-soft">{t["i_h1"]}</h1>
<p class="lead reveal-soft">{t["i_lead"]}</p>
<div class="hero__actions reveal-soft"><a class="btn btn--primary" href="#quiz">{t["i_btn1"]}</a><a class="btn btn--line" href="projects.html">{t["i_btn2"]}</a></div>
</div>
</div>
<div class="hero__bar"><div class="container hero__bar-inner">{hero_stats}</div></div>
</section>
{marquee}
<section class="section section--tight"><div class="container">
<div class="stats-grid">{big}</div>
</div></section>

<section class="section"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["i_s1_eyebrow"]}</p><h2>{t["i_s1_h2"]}</h2><p>{t["i_s1_p"]}</p></div>
{cards_grid(t["i_cards"], "cards cards--4", link=True)}
</div></section>

<section class="section"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["show_eyebrow"]}</p><h2>{t["show_h2"]}</h2></div>
{showreel}
</div></section>

<section class="section section--alt"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["adv_eyebrow"]}</p><h2>{t["adv_h2"]}</h2></div>
<div class="adv-grid">{adv}</div>
</div></section>

<section class="section section--tight"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["proc_eyebrow"]}</p><h2>{t["proc_h2"]}</h2></div>
<div class="timeline timeline--process">{proc}</div>
</div></section>

<section class="section quiz-section" id="quiz"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["quiz_eyebrow"]}</p><h2>{t["quiz_h2"]}</h2><p>{t["quiz_lead"]}</p></div>
<div class="quiz reveal" data-wa="{WA}"
 data-labels=\'{{"back":"{t["quiz_back"]}","next":"{t["quiz_next"]}","step":"{t["quiz_step"]}","of":"{t["quiz_of"]}","finalH":"{t["quiz_final_h"]}","name":"{t["quiz_final_name"]}","phone":"{t["quiz_final_phone"]}","submit":"{t["quiz_submit"]}","note":"{t["quiz_note"]}","done":"{t["quiz_done"]}"}}\'
 data-quiz=\'{qjson}\'>
<div class="quiz__progress"><i></i></div>
<div class="quiz__body"></div>
</div>
</div></section>

<section class="section section--alt"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["faq_eyebrow"]}</p><h2>{t["faq_h2"]}</h2></div>
<div class="faq reveal">{faq}</div>
</div></section>

<section class="section"><div class="container"><div class="cta reveal">
<div><h2>{t["i_cta_h2"]}</h2><p>{t["i_cta_p"]}</p></div>
<a class="btn btn--primary" href="contacts.html">{t["i_cta_btn"]}</a>
</div></div></section>'''
    return shell("index", lang, t["i_title"], t["i_desc"], body)

def page_about(lang):
    t = C[lang]
    body = page_hero(t["a_eyebrow"], t["a_h1"], t["a_lead"]) + f'''
<section class="section"><div class="container split">
<div class="reveal"><p class="eyebrow">{t["a_s1_eyebrow"]}</p><h2>{t["a_s1_h2"]}</h2><p>{t["a_s1_p"]}</p>{checklist(t["a_objects"])}</div>
<div class="placeholder reveal"><strong>{t["a_photo"][0]}</strong><p>{t["a_photo"][1]}</p></div>
</div></section>
<section class="section section--alt"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["a_s2_eyebrow"]}</p><h2>{t["a_s2_h2"]}</h2></div>
{cards_grid(t["a_clients"], "cards cards--4")}
</div></section>'''
    return shell("about", lang, t["a_title"], t["a_lead"], body)

def page_services(lang):
    t = C[lang]
    steps = ""
    for i, (name, desc) in enumerate(t["s_steps"], 1):
        steps += f'<div class="timeline__item reveal"><span>0{i}</span><h3>{name}</h3><p>{desc}</p></div>'
    body = page_hero(t["s_eyebrow"], t["s_h1"], t["s_lead"]) + f'''
<section class="section"><div class="container">
{cards_grid(t["s_cards"], "cards cards--4")}
</div></section>
<section class="section section--alt"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["s_steps_eyebrow"]}</p><h2>{t["s_steps_h2"]}</h2></div>
<div class="timeline">{steps}</div>
</div></section>'''
    return shell("services", lang, t["s_title"], t["s_lead"], body)

def page_projects(lang):
    t = C[lang]
    pre = "" if lang == "ru" else "../"
    imgs = ["project-2.jpg", "project-1.jpg", "project-3.jpg"]
    cards = ""
    for i, (tag, title, desc) in enumerate(t["p_cards"]):
        img = imgs[i % len(imgs)]
        cards += f'''<article class="project reveal"><div class="project__image"><img src="{pre}assets/img/{img}" alt="{title}" loading="lazy"><span class="project__badge">{tag}</span></div>
<div class="project__body"><h3>{title}</h3><p>{desc}</p></div></article>'''
    body = page_hero(t["p_eyebrow"], t["p_h1"], t["p_lead"]) + f'''
<section class="section"><div class="container">
<div class="projects">{cards}</div>
<div class="placeholder reveal" style="margin-top:22px"><strong>{t["p_gallery"][0]}</strong><p>{t["p_gallery"][1]}</p></div>
</div></section>'''
    return shell("projects", lang, t["p_title"], t["p_lead"], body)

def page_safety(lang):
    t = C[lang]
    body = page_hero(t["h_eyebrow"], t["h_h1"], t["h_lead"]) + f'''
<section class="section dark"><div class="container split">
<div class="reveal"><p class="eyebrow">{t["h_s1_eyebrow"]}</p><h2>{t["h_s1_h2"]}</h2><p>{t["h_s1_p"]}</p>{checklist(t["h_check"])}</div>
{progress_panel(t["h_progress"])}
</div></section>
<section class="section"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["h_s2_eyebrow"]}</p><h2>{t["h_s2_h2"]}</h2></div>
{cards_grid(t["h_cards"], "cards cards--4")}
</div></section>'''
    return shell("safety", lang, t["h_title"], t["h_lead"], body)

def page_documents(lang):
    t = C[lang]
    rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in t["d_table"])
    body = page_hero(t["d_eyebrow"], t["d_h1"], t["d_lead"]) + f'''
<section class="section"><div class="container">
{cards_grid(t["d_cards"], "cards cards--3")}
</div></section>
<section class="section section--alt"><div class="container">
<div class="section-head reveal"><p class="eyebrow">{t["d_table_eyebrow"]}</p><h2>{t["d_table_h2"]}</h2></div>
<div class="table-wrap reveal"><table class="table"><thead><tr><th>{t["d_table_field"]}</th><th>{t["d_table_value"]}</th></tr></thead>
<tbody>{rows}</tbody></table></div>
</div></section>'''
    return shell("documents", lang, t["d_title"], t["d_lead"], body)

def page_contacts(lang):
    t = C[lang]
    opts = "".join(f"<option>{o}</option>" for o in t["c_form_opts"])
    body = page_hero(t["c_eyebrow"], t["c_h1"], t["c_lead"]) + f'''
<section class="section"><div class="container contact-grid">
<div class="reveal"><p class="eyebrow">{t["c_s1_eyebrow"]}</p><h2>{t["c_s1_h2"]}</h2>
<div class="contact-list">
<a href="tel:{PHONE_TEL}">{icon("phone")}<span>{PHONE_DISPLAY}</span></a>
<a href="mailto:{EMAIL}">{icon("mail")}<span>{EMAIL}</span></a>
<span>{icon("pin")}<span>{t["footer_addr"]}</span></span>
<span>{icon("clock")}<span>{t["c_hours"]}</span></span>
</div></div>
<form class="contact-form reveal" data-wa="{WA}" data-tpl="{t["c_wa_tpl"]}">
<label>{t["c_form_name"]}<input name="name" required></label>
<label>{t["c_form_contact"]}<input name="contact" required></label>
<label>{t["c_form_dir"]}<select name="service">{opts}</select></label>
<label>{t["c_form_msg"]}<textarea name="message" rows="4"></textarea></label>
<button class="btn btn--primary" type="submit">{t["c_form_btn"]}</button>
<p class="form-note">{t["c_form_note"]}</p>
</form>
</div></section>'''
    return shell("contacts", lang, t["c_title"], t["c_lead"], body)

BUILDERS = dict(index=page_index, about=page_about, services=page_services,
                projects=page_projects, safety=page_safety,
                documents=page_documents, contacts=page_contacts)

# ------------------------------------------------------------------ write --
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(f"{OUT}/assets/css", exist_ok=True)
os.makedirs(f"{OUT}/assets/js", exist_ok=True)
os.makedirs(f"{OUT}/assets/img", exist_ok=True)
os.makedirs(f"{OUT}/assets/docs", exist_ok=True)
open(f"{OUT}/assets/docs/.gitkeep", "w").close()

for lang in ("ru", "kz", "en"):
    d = OUT if lang == "ru" else f"{OUT}/{C[lang]['dir']}"
    os.makedirs(d, exist_ok=True)
    for pg in PAGES:
        with open(f"{d}/{pg}.html", "w", encoding="utf-8") as f:
            f.write(BUILDERS[pg](lang))

print("pages written")
