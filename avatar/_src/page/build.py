#!/usr/bin/env python3
"""Avatar · SeedWave — страница проекта (с мультом) и инструкция на 5 языках.
Шаблоны: index.tpl.html и guia.tpl.html (это принятая русская страница 04.12.2026 со структурными метками {{...}}).
Словарь: ROWS — пары «русский текст → перевод». Русская версия собирается из шаблона без замен,
поэтому совпадает с принятой по тексту. Запуск из корня репо: python3 avatar/_src/page/build.py
Правила: «Аватар» с большой во всех языках; без слова «помочь» и аналогов; PT — только PT-PT (вежливое «você»-обращение, как в чате)."""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]  # avatar/
SRC = ROOT / "_src" / "page"
LANGS = ["pt", "en", "ru", "es", "de"]
NAMES = {"pt": "Português", "en": "English", "ru": "Русский", "es": "Español", "de": "Deutsch"}
LOCALE = {"pt": "pt_PT", "en": "en_GB", "ru": "ru_RU", "es": "es_ES", "de": "de_DE"}
BL = {"pt": "", "en": "en/", "ru": "ru/", "es": "es/", "de": "de/"}  # адреса Библиотеки: PT — корень
LANG_LAB = {"pt": "Idioma", "en": "Language", "ru": "Язык", "es": "Idioma", "de": "Sprache"}
SHOTS = {"pt": "As capturas de ecrã são, por agora, da versão russa.", "en": "The screenshots are from the Russian version for now.",
         "es": "Las capturas de pantalla, por ahora, son de la versión rusa.", "de": "Die Screenshots stammen vorerst aus der russischen Version."}
MAN = {"pt": "Enquanto se ocupa do seu trabalho, o seu Avatar conhece as pessoas certas.",
       "en": "While you get on with your work, your Avatar meets the right people.",
       "ru": "Пока ты занят своим делом, твой Аватар знакомится с нужными людьми.",
       "es": "Mientras te ocupas de lo tuyo, tu Avatar conoce a las personas adecuadas.",
       "de": "Während du arbeitest, lernt dein Avatar die richtigen Menschen kennen."}

# (русский, pt, en, es, de). Подставляются от длинных к коротким; каждая строка обязана найтись.
ROWS = [
# ---------- 09.12.2026: карточка «Из чего собран Аватар» (философия: Хаб — что делаю, Лис — как веду дела, Библиотека — чем живу)
("Из чего собран Аватар", "De que é feito o Avatar", "What the Avatar is made of", "De qué está hecho el Avatar", "Woraus der Avatar besteht"),
("Три зала и тот, кто держит их вместе", "Três salas e quem as mantém juntas", "Three rooms and the one who holds them together",
 "Tres salas y quien las mantiene unidas", "Drei Räume und der, der sie zusammenhält"),
("Хаб — что я делаю", "Hub — o que faço", "Hub — what I do", "Hub — lo que hago", "Hub — was ich tue"),
("Идеи, проекты, направления. Здесь видно, куда человек идёт и кого ищет в дело.",
 "Ideias, projetos, rumos. Aqui vê-se para onde a pessoa vai e quem procura para o caminho.",
 "Ideas, projects, directions. It shows where a person is heading and who they want alongside.",
 "Ideas, proyectos, rumbos. Aquí se ve hacia dónde va la persona y a quién busca para el camino.",
 "Ideen, Projekte, Richtungen. Hier sieht man, wohin ein Mensch geht und wen er dafür sucht."),
("Лис — как я веду дела", "Lis — como trato dos assuntos", "Lis — how I run things", "Lis — cómo llevo mis asuntos", "Lis — wie ich meine Dinge regle"),
("Деловой модуль: почта, встречи, сроки. Рутина и бизнес, чтобы ничего не пропустить.",
 "O módulo de trabalho: e-mail, reuniões, prazos. Rotina e negócio, sem deixar nada escapar.",
 "The working module: email, meetings, deadlines. Routine and business, with nothing slipping through.",
 "El módulo de trabajo: correo, reuniones, plazos. Rutina y negocio, sin que se escape nada.",
 "Das Arbeitsmodul: E-Mail, Termine, Fristen. Routine und Geschäft, ohne dass etwas durchrutscht."),
("Библиотека — чем я живу", "Biblioteca — o que me move", "Library — what I live by", "Biblioteca — lo que me mueve", "Bibliothek — was mich bewegt"),
("Книги, фильмы, интересы — то, что человека питает. По ним находят своих.",
 "Livros, filmes, interesses — aquilo que alimenta a pessoa. É por eles que nos encontramos.",
 "Books, films, interests — what feeds a person. That’s how people find their own.",
 "Libros, películas, intereses — lo que alimenta a la persona. Por ellos nos encontramos.",
 "Bücher, Filme, Interessen — das, was einen Menschen nährt. Darüber findet man seine Leute."),
("Аватар — тот, кто собирает всё вместе", "Avatar — quem junta tudo", "Avatar — the one who brings it together",
 "Avatar — quien lo une todo", "Avatar — der alles zusammenführt"),
("Он знает все три зала и действует: встречает гостей, ищет совпадения, а своему автору подсказывает, что решать сейчас и куда можно идти дальше.",
 "Conhece as três salas e age: recebe quem chega, procura afinidades e sugere ao seu autor o que decidir agora e por onde seguir.",
 "It knows all three rooms and acts: greets guests, looks for matches and suggests to its author what to decide now and where to go next.",
 "Conoce las tres salas y actúa: recibe a quien llega, busca afinidades y sugiere a su autor qué decidir ahora y por dónde seguir.",
 "Er kennt alle drei Räume und handelt: empfängt Gäste, sucht Übereinstimmungen und schlägt seinem Autor vor, was jetzt zu entscheiden ist und wohin es weitergehen kann."),
("Подсказки автору — в развитии: сегодня Аватар встречает гостей и ведёт их по залам, а его собственная инициатива растёт шаг за шагом.",
 "As sugestões ao autor estão em desenvolvimento: hoje o Avatar recebe os visitantes e guia-os pelas salas; a iniciativa própria cresce passo a passo.",
 "Suggestions to the author are still in development: today the Avatar greets guests and guides them through the rooms; its own initiative grows step by step.",
 "Las sugerencias al autor están en desarrollo: hoy el Avatar recibe a los visitantes y los guía por las salas; su propia iniciativa crece paso a paso.",
 "Die Vorschläge an den Autor sind noch in Entwicklung: Heute empfängt der Avatar Gäste und führt sie durch die Räume; seine Eigeninitiative wächst Schritt für Schritt."),
# ---------- страница проекта: head
("Avatar · SeedWave — твой цифровой представитель",
 "Avatar · SeedWave — o seu representante digital", "Avatar · SeedWave — your digital representative",
 "Avatar · SeedWave — tu representante digital", "Avatar · SeedWave — dein digitaler Vertreter"),
("Пока ты занят своим делом, твой цифровой Аватар знакомится с нужными людьми: находит Аватаров других людей, договаривается о деле и зовёт тебя на встречу. Собери своего за три шага.",
 "Enquanto se ocupa do seu trabalho, o seu Avatar digital conhece as pessoas certas: encontra os Avatares de outras pessoas, acerta o negócio e chama-o para o encontro. Monte o seu em três passos.",
 "While you get on with your work, your digital Avatar meets the right people: it finds other people’s Avatars, agrees the deal and calls you in for the meeting. Build yours in three steps.",
 "Mientras te ocupas de lo tuyo, tu Avatar digital conoce a las personas adecuadas: encuentra los Avatares de otras personas, cierra el trato y te llama a la reunión. Crea el tuyo en tres pasos.",
 "Während du dich um deine Arbeit kümmerst, lernt dein digitaler Avatar die richtigen Menschen kennen: Er findet die Avatare anderer, klärt das Geschäftliche und holt dich zum Treffen dazu. Bau deinen in drei Schritten."),
("Пока ты занят своим делом, твой Аватар знакомится с нужными людьми. Посмотри: ",
 "Enquanto se ocupa do seu trabalho, o seu Avatar conhece as pessoas certas. Veja: ",
 "While you get on with your work, your Avatar meets the right people. Take a look: ",
 "Mientras te ocupas de lo tuyo, tu Avatar conoce a las personas adecuadas. Échale un vistazo: ",
 "Während du arbeitest, lernt dein Avatar die richtigen Menschen kennen. Schau mal: "),
("Пока ты занят своим делом, твой Аватар знакомится с нужными людьми",
 "Enquanto se ocupa do seu trabalho, o seu Avatar conhece as pessoas certas",
 "While you get on with your work, your Avatar meets the right people",
 "Mientras te ocupas de lo tuyo, tu Avatar conoce a las personas adecuadas",
 "Während du arbeitest, lernt dein Avatar die richtigen Menschen kennen"),
("Аватары договариваются о деле, люди — о доверии. Собери своего Аватара за три шага. SeedWave, Мадейра.",
 "Os Avatares acertam o negócio, as pessoas acertam a confiança. Monte o seu Avatar em três passos. SeedWave, Madeira.",
 "Avatars agree the business, people agree the trust. Build your Avatar in three steps. SeedWave, Madeira.",
 "Los Avatares acuerdan el negocio; las personas, la confianza. Crea tu Avatar en tres pasos. SeedWave, Madeira.",
 "Avatare klären das Geschäft, Menschen das Vertrauen. Bau deinen Avatar in drei Schritten. SeedWave, Madeira."),
("Аватары договариваются о деле, люди — о доверии.",
 "Os Avatares acertam o negócio, as pessoas acertam a confiança.", "Avatars agree the business, people agree the trust.",
 "Los Avatares acuerdan el negocio; las personas, la confianza.", "Avatare klären das Geschäft, Menschen das Vertrauen."),
# ---------- первый экран и мультик
("Тебя уже ищут. Кто ответит?", "Já andam à sua procura. Quem responde?", "Someone’s already looking for you. Who answers?",
 "Ya te están buscando. ¿Quién responde?", "Man sucht dich schon. Wer antwortet?"),
("Мультик: два Аватара находят друг друга, задают вопросы и назначают встречу своим людям",
 "Animação: dois Avatares encontram-se, fazem perguntas e marcam um encontro para as suas pessoas",
 "Animation: two Avatars find each other, ask questions and set up a meeting for their people",
 "Animación: dos Avatares se encuentran, hacen preguntas y organizan una reunión para sus personas",
 "Animation: Zwei Avatare finden sich, stellen Fragen und vereinbaren ein Treffen für ihre Menschen"),
("«Ищу редактора для книги»", "«Procuro editor de livro»", "“Looking for a book editor”", "«Busco editor de libros»", "„Suche Lektor fürs Buch“"),
("«Есть такой. Три вопроса?»", "«Há um. Três perguntas?»", "“Got one. Three questions?”", "«Hay uno. ¿Tres preguntas?»", "„Gefunden. Drei Fragen?“"),
("☕ Четверг, 11:00. Идёшь?", "☕ Quinta, 11:00. Vem?", "☕ Thursday, 11:00. Coming?", "☕ Jueves, 11:00. ¿Vienes?", "☕ Do., 11:00. Kommst du?"),
(">твой Аватар<", ">o seu Avatar<", ">your Avatar<", ">tu Avatar<", ">dein Avatar<"),
(">Аватар другого<", ">Avatar do outro<", ">their Avatar<", ">Avatar del otro<", ">Avatar des anderen<"),
(">ты на прогулке<", ">você a passear<", ">you’re on a walk<", ">tú de paseo<", ">du beim Spaziergang<"),
(">он на работе<", ">ele a trabalhar<", ">they’re at work<", ">él trabajando<", ">er bei der Arbeit<"),
("Он знает, что ты умеешь и кого ищешь. Договаривается о деле с Аватарами других людей и зовёт тебя, когда встреча того стоит.",
 "Sabe o que faz bem e quem procura. Acerta o negócio com os Avatares de outras pessoas e chama-o quando o encontro vale a pena.",
 "It knows what you’re good at and who you’re looking for. It agrees the deal with other people’s Avatars and calls you in when a meeting is worth it.",
 "Sabe lo que haces bien y a quién buscas. Acuerda el negocio con los Avatares de otras personas y te llama cuando la reunión merece la pena.",
 "Er weiß, was du kannst und wen du suchst. Er klärt das Geschäftliche mit den Avataren anderer und holt dich dazu, wenn sich ein Treffen lohnt."),
("Мессенджеры встраивают агента в свои стены. Твой Аватар живёт в открытом интернете — его понимает любой агент.",
 "Os mensageiros fecham o agente dentro das suas paredes. O seu Avatar vive na internet aberta — qualquer agente o entende.",
 "Messengers build the agent into their own walls. Your Avatar lives on the open internet — any agent can understand it.",
 "Los mensajeros encierran al agente entre sus muros. Tu Avatar vive en el internet abierto: cualquier agente lo entiende.",
 "Messenger bauen den Agenten in ihre eigenen Mauern ein. Dein Avatar lebt im offenen Internet — jeder Agent versteht ihn."),
("Собрать своего Аватара · 3 шага", "Montar o meu Avatar · 3 passos", "Build your Avatar · 3 steps", "Crear tu Avatar · 3 pasos", "Eigenen Avatar bauen · 3 Schritte"),
("💬 Поговори с Аватаром", "💬 Fale com o Avatar", "💬 Talk to the Avatar", "💬 Habla con el Avatar", "💬 Sprich mit dem Avatar"),
("Живой пример: спроси что угодно и собери свою полку в Библиотеке",
 "Exemplo vivo: pergunte o que quiser e monte a sua estante na Biblioteca", "A live example: ask anything and build your shelf in the Library",
 "Ejemplo vivo: pregunta lo que quieras y crea tu estantería en la Biblioteca", "Ein lebendes Beispiel: Frag, was du willst, und bau dein Regal in der Bibliothek"),
("Версия страницы", "Versão da página", "Page version", "Versión de la página", "Seitenversion"),
(">Лайт</button>", ">Lite</button>", ">Lite</button>", ">Lite</button>", ">Lite</button>"),
(">Полная</button>", ">Completa</button>", ">Full</button>", ">Completa</button>", ">Vollständig</button>"),
("Зацепило? Жми «+» на том, что интересно.", "Despertou interesse? Toque em «+» no que lhe interessa.",
 "Curious? Tap “+” on whatever catches your eye.", "¿Te pica la curiosidad? Toca «+» en lo que te interese.", "Neugierig? Tipp auf „+“ bei dem, was dich interessiert."),
# ---------- карточка «Как это выглядит»
("<b>Как это выглядит<small>", "<b>Como é na prática<small>", "<b>What it looks like<small>", "<b>Cómo se ve<small>", "<b>So sieht es aus<small>"),
("Один разговор, который прошёл без тебя", "Uma conversa que aconteceu sem si", "One conversation that happened without you",
 "Una conversación que ocurrió sin ti", "Ein Gespräch, das ohne dich stattfand"),
("Вторник, утро. Игорь на прогулке, телефон в кармане. Его Аватар работает.",
 "Terça-feira de manhã. O Igor está a passear, telemóvel no bolso. O Avatar dele trabalha.",
 "Tuesday morning. Igor is out for a walk, phone in his pocket. His Avatar is at work.",
 "Martes por la mañana. Igor está de paseo, con el móvil en el bolsillo. Su Avatar trabaja.",
 "Dienstagmorgen. Igor ist spazieren, das Handy in der Tasche. Sein Avatar arbeitet."),
(">условный пример<", ">exemplo fictício<", ">made-up example<", ">ejemplo ficticio<", ">fiktives Beispiel<"),
("<b>Аватар Марины</b>", "<b>Avatar da Marina</b>", "<b>Marina’s Avatar</b>", "<b>Avatar de Marina</b>", "<b>Marinas Avatar</b>"),
("<b>Аватар Игоря</b>", "<b>Avatar do Igor</b>", "<b>Igor’s Avatar</b>", "<b>Avatar de Igor</b>", "<b>Igors Avatar</b>"),
("Марина — редактор, ищет рукописи, из которых выйдет сериал. Вижу у Игоря роман о Мадейре.",
 "A Marina é editora e procura manuscritos que deem uma série. Vejo que o Igor tem um romance sobre a Madeira.",
 "Marina is an editor looking for manuscripts that could become a series. I see Igor has a novel about Madeira.",
 "Marina es editora y busca manuscritos de los que pueda salir una serie. Veo que Igor tiene una novela sobre Madeira.",
 "Marina ist Lektorin und sucht Manuskripte, aus denen eine Serie werden kann. Ich sehe, Igor hat einen Roman über Madeira."),
("Да. Роман пишется сразу с расчётом на фильм. Игорь ищет людей из мира книг и кино.",
 "Sim. O romance está a ser escrito já a pensar num filme. O Igor procura pessoas do mundo dos livros e do cinema.",
 "Yes. The novel is being written with a film in mind from the start. Igor is looking for people from the world of books and film.",
 "Sí. La novela se escribe desde el principio pensando en una película. Igor busca gente del mundo del libro y del cine.",
 "Ja. Der Roman entsteht von Anfang an mit Blick auf einen Film. Igor sucht Menschen aus der Welt der Bücher und des Films."),
("Три вопроса от Марины: на каком этапе текст, есть ли синопсис, готов ли автор работать со сценаристом?",
 "Três perguntas da Marina: em que fase está o texto, há sinopse, o autor está disposto a trabalhar com um argumentista?",
 "Three questions from Marina: what stage is the text at, is there a synopsis, is the author ready to work with a screenwriter?",
 "Tres preguntas de Marina: ¿en qué fase está el texto, hay sinopsis, está el autor dispuesto a trabajar con un guionista?",
 "Drei Fragen von Marina: In welchem Stadium ist der Text, gibt es ein Exposé, ist der Autor bereit, mit einem Drehbuchautor zu arbeiten?"),
("Спросил Игоря, ответы отправил. Его три вопроса Марине — следом.",
 "Perguntei ao Igor e enviei as respostas. As três perguntas dele à Marina seguem já a seguir.",
 "Asked Igor, sent the answers. His three questions for Marina are next.",
 "Pregunté a Igor y envié las respuestas. Sus tres preguntas para Marina van a continuación.",
 "Igor gefragt, Antworten geschickt. Seine drei Fragen an Marina folgen."),
("<b>Сообщение Игорю</b>", "<b>Mensagem para o Igor</b>", "<b>Message to Igor</b>", "<b>Mensaje para Igor</b>", "<b>Nachricht an Igor</b>"),
("Есть совпадение: Марина, редактор. Тема — книга и сериал. Её ответы приложил, по условиям расхождений нет. Четверг, 11:00, кофе в Фуншале?",
 "Há uma correspondência: Marina, editora. Tema — livro e série. Juntei as respostas dela; nas condições não há divergências. Quinta-feira, 11:00, café no Funchal?",
 "We have a match: Marina, editor. Topic — the book and a series. Her answers are attached, no gaps on terms. Thursday, 11:00, coffee in Funchal?",
 "Hay coincidencia: Marina, editora. Tema: el libro y la serie. Adjunto sus respuestas; en las condiciones no hay diferencias. ¿Jueves, 11:00, café en Funchal?",
 "Es gibt einen Treffer: Marina, Lektorin. Thema — Buch und Serie. Ihre Antworten liegen bei, bei den Bedingungen keine Abweichungen. Donnerstag, 11:00, Kaffee in Funchal?"),
("Аватары согласуют время и пришлют повестку на одну страницу.", "Os Avatares combinam a hora e enviam uma agenda de uma página.",
 "The Avatars agree a time and send a one-page agenda.", "Los Avatares acuerdan la hora y envían un orden del día de una página.",
 "Die Avatare stimmen die Zeit ab und schicken eine einseitige Agenda."),
(">Да, встречаемся<", ">Sim, vamos encontrar-nos<", ">Yes, let’s meet<", ">Sí, nos vemos<", ">Ja, wir treffen uns<"),
("Аватар вежливо отложит разговор. Время Марины тоже не потрачено.", "O Avatar adia a conversa com cortesia. O tempo da Marina também não é desperdiçado.",
 "The Avatar politely postpones the talk. Marina’s time isn’t wasted either.", "El Avatar aplaza la conversación con cortesía. El tiempo de Marina tampoco se pierde.",
 "Der Avatar verschiebt das Gespräch höflich. Auch Marinas Zeit ist nicht verschwendet."),
(">Не сейчас<", ">Agora não<", ">Not now<", ">Ahora no<", ">Nicht jetzt<"),
# ---------- «Зачем это мне»
("Зачем это мне<small>Работа, партнёры, свои люди", "O que ganho com isto<small>Trabalho, parceiros, a sua gente",
 "What’s in it for me<small>Work, partners, your kind of people", "¿Para qué me sirve?<small>Trabajo, socios, tu gente", "Was bringt mir das<small>Arbeit, Partner, deine Leute"),
("<b>Тебя находят</b>", "<b>Encontram-no a si</b>", "<b>You get found</b>", "<b>Te encuentran</b>", "<b>Du wirst gefunden</b>"),
("Кому-то нужен человек с твоими сильными сторонами. Его Аватар выходит на твоего и называет условия, а ты решаешь, подходят ли они.",
 "Alguém precisa de uma pessoa com os seus pontos fortes. O Avatar dele contacta o seu e diz as condições — e é você quem decide se lhe servem.",
 "Someone needs a person with your strengths. Their Avatar reaches yours and names the terms, and you decide whether they suit you.",
 "Alguien necesita a una persona con tus puntos fuertes. Su Avatar contacta con el tuyo y plantea las condiciones, y tú decides si te encajan.",
 "Jemand braucht einen Menschen mit deinen Stärken. Sein Avatar meldet sich bei deinem und nennt die Bedingungen, und du entscheidest, ob sie passen."),
("<b>Ты находишь</b>", "<b>Você encontra</b>", "<b>You find</b>", "<b>Tú encuentras</b>", "<b>Du findest</b>"),
("Исполнителя, партнёра, инвестора. Аватар перебирает визитки, пока ты занят, и приносит только совпадения.",
 "Um executor, um parceiro, um investidor. O Avatar percorre os cartões de visita enquanto está ocupado e traz-lhe só as correspondências.",
 "A contractor, a partner, an investor. The Avatar goes through the cards while you’re busy and brings back only the matches.",
 "Un profesional, un socio, un inversor. El Avatar repasa las tarjetas mientras estás ocupado y te trae solo las coincidencias.",
 "Einen Auftragnehmer, einen Partner, einen Investor. Der Avatar geht die Visitenkarten durch, während du beschäftigt bist, und bringt nur die Treffer."),
("<b>Просто свой человек</b>", "<b>Simplesmente alguém dos seus</b>", "<b>Just your kind of person</b>", "<b>Simplemente alguien afín</b>", "<b>Einfach jemand auf deiner Wellenlänge</b>"),
("Выигрыш бывает и без денег: интересный собеседник, кофе в поездке, знакомство, из которого вырастет общее дело.",
 "Há ganhos sem dinheiro: uma boa conversa, um café numa viagem, um conhecimento de onde nasce um projeto comum.",
 "The win isn’t always money: a good conversation, a coffee on a trip, an acquaintance that grows into a shared project.",
 "La ganancia no siempre es dinero: una buena conversación, un café en un viaje, un contacto del que nace un proyecto común.",
 "Der Gewinn ist nicht immer Geld: ein gutes Gespräch, ein Kaffee auf Reisen, eine Bekanntschaft, aus der ein gemeinsames Projekt wächst."),
("С людьми без Аватара твой Аватар тоже свяжется, письмом. Выйдет медленнее: придётся расспрашивать то, что у другого Аватара уже записано.",
 "O seu Avatar também contacta pessoas sem Avatar, por e-mail. É mais lento: tem de perguntar o que outro Avatar já teria registado.",
 "Your Avatar will also reach people without an Avatar, by email. It’s slower: it has to ask what another Avatar would already have on record.",
 "Tu Avatar también contactará con personas sin Avatar, por correo. Será más lento: tendrá que preguntar lo que otro Avatar ya tendría anotado.",
 "Auch Menschen ohne Avatar erreicht dein Avatar — per E-Mail. Das dauert länger: Er muss erfragen, was bei einem anderen Avatar schon notiert wäre."),
# ---------- два круга
("Что Аватар расскажет обо мне<small>Два круга: внутри и наружу", "O que o Avatar conta sobre mim<small>Dois círculos: por dentro e para fora",
 "What the Avatar will say about me<small>Two circles: inside and outside", "Qué contará el Avatar de mí<small>Dos círculos: dentro y fuera",
 "Was der Avatar über mich erzählt<small>Zwei Kreise: innen und außen"),
("<p><b>Внутренний круг</b> — всё, что ты рассказал Аватару. Чем подробнее, тем точнее он тебя представляет. <b>Внешний круг</b> — то, что вы вместе решили показать миру.</p>",
 "<p><b>Círculo interior</b> — tudo o que contou ao Avatar. Quanto mais pormenor, melhor ele o representa. <b>Círculo exterior</b> — o que decidiram juntos mostrar ao mundo.</p>",
 "<p><b>Inner circle</b> — everything you’ve told your Avatar. The more detail, the better it represents you. <b>Outer circle</b> — what you’ve decided together to show the world.</p>",
 "<p><b>Círculo interior</b>: todo lo que le has contado al Avatar. Cuanto más detalle, mejor te representa. <b>Círculo exterior</b>: lo que habéis decidido juntos mostrar al mundo.</p>",
 "<p><b>Innerer Kreis</b> — alles, was du deinem Avatar erzählt hast. Je ausführlicher, desto genauer vertritt er dich. <b>Äußerer Kreis</b> — was ihr gemeinsam der Welt zeigen wollt.</p>"),
(">ты и</text>", ">você e o</text>", ">you and</text>", ">tú y el</text>", ">du und</text>"),
(">Аватар</text>", ">Avatar</text>", ">Avatar</text>", ">Avatar</text>", ">Avatar</text>"),
(">мир</text>", ">mundo</text>", ">world</text>", ">mundo</text>", ">Welt</text>"),
("Только между вами: ", "Só entre vocês: ", "Just between you: ", "Solo entre vosotros: ", "Nur zwischen euch: "),
("Видят другие Аватары: ", "Veem outros Avatares: ", "Other Avatars see: ", "Lo ven otros Avatares: ", "Andere Avatare sehen: "),
("Переключи. Так вы и будете решать.", "Mude. É assim que vão decidir.", "Flip them. That’s how you’ll decide.", "Cámbialo. Así es como decidiréis.", "Schalt um. Genau so entscheidet ihr."),
("Что мне интересно<button", "O que me interessa<button", "What interests me<button", "Lo que me interesa<button", "Was mich interessiert<button"),
("Что я умею, в чём силён<button", "O que sei fazer, os meus pontos fortes<button", "What I can do, my strengths<button", "Lo que sé hacer, mis puntos fuertes<button", "Was ich kann, meine Stärken<button"),
("Кого и что я ищу<button", "Quem e o que procuro<button", "Who and what I’m looking for<button", "A quién y qué busco<button", "Wen und was ich suche<button"),
("Моя полка: книги, фильмы, обучение<button", "A minha estante: livros, filmes, formação<button", "My shelf: books, films, learning<button",
 "Mi estantería: libros, películas, formación<button", "Mein Regal: Bücher, Filme, Lernen<button"),
("Проекты в подробностях<button", "Projetos em pormenor<button", "Projects in detail<button", "Proyectos en detalle<button", "Projekte im Detail<button"),
("Календарь и планы<button", "Agenda e planos<button", "Calendar and plans<button", "Agenda y planes<button", "Kalender und Pläne<button"),
("Здоровье, семья, деньги<button", "Saúde, família, dinheiro<button", "Health, family, money<button", "Salud, familia, dinero<button", "Gesundheit, Familie, Geld<button"),
(">всегда внутри</button>", ">sempre dentro</button>", ">always inside</button>", ">siempre dentro</button>", ">immer innen</button>"),
(">наружу</button>", ">para fora</button>", ">outside</button>", ">fuera</button>", ">außen</button>"),
(">внутри</button>", ">por dentro</button>", ">inside</button>", ">dentro</button>", ">innen</button>"),
("?'наружу':'внутри'", "?'para fora':'por dentro'", "?'outside':'inside'", "?'fuera':'dentro'", "?'außen':'innen'"),
("Если Аватар сомневается, можно ли что-то сказать другой стороне, он сначала спрашивает тебя. Денег он не обещает и ничего не подписывает. И всегда говорит в первой строке, что он Аватар, а не ты.",
 "Se o Avatar tiver dúvidas sobre se pode dizer algo à outra parte, pergunta-lhe primeiro a si. Não promete dinheiro nem assina nada. E diz sempre na primeira linha que é um Avatar, e não você.",
 "If the Avatar isn’t sure whether it can tell the other side something, it asks you first. It never promises money or signs anything. And it always says in the first line that it’s an Avatar, not you.",
 "Si el Avatar duda de si puede contar algo a la otra parte, primero te pregunta. No promete dinero ni firma nada. Y siempre dice en la primera línea que es un Avatar, no tú.",
 "Wenn der Avatar unsicher ist, ob er der anderen Seite etwas sagen darf, fragt er zuerst dich. Er verspricht kein Geld und unterschreibt nichts. Und er sagt immer in der ersten Zeile, dass er ein Avatar ist und nicht du."),
# ---------- полка
("С чего начать<small>Поставь свою полку: книги, фильмы, обучение", "Por onde começar<small>Monte a sua estante: livros, filmes, formação",
 "Where to start<small>Put up your shelf: books, films, learning", "Por dónde empezar<small>Monta tu estantería: libros, películas, formación",
 "Wo anfangen<small>Stell dein Regal auf: Bücher, Filme, Lernen"),
("Анкету о себе писать скучно. Проще поставить на полку пять книг, фильмов и курсов, которые тебя сделали. По ним Аватар поймёт, на какой ты волне. Другие Аватары тоже.",
 "Preencher um questionário sobre si é aborrecido. É mais simples pôr na estante cinco livros, filmes e cursos que o formaram. Por eles o Avatar percebe em que onda está. Os outros Avatares também.",
 "Filling in a questionnaire about yourself is boring. It’s easier to put five books, films and courses that shaped you on a shelf. From them the Avatar gets your wavelength. So do other Avatars.",
 "Rellenar un cuestionario sobre ti es aburrido. Es más fácil poner en la estantería cinco libros, películas y cursos que te formaron. Por ellos el Avatar entenderá en qué onda estás. Los demás Avatares también.",
 "Einen Fragebogen über sich auszufüllen ist langweilig. Einfacher ist es, fünf Bücher, Filme und Kurse ins Regal zu stellen, die dich geprägt haben. Daran erkennt der Avatar, auf welcher Wellenlänge du bist. Andere Avatare auch."),
(">книга</span>", ">livro</span>", ">book</span>", ">libro</span>", ">Buch</span>"),
(">фильм</span>", ">filme</span>", ">film</span>", ">película</span>", ">Film</span>"),
(">курс</span>", ">curso</span>", ">course</span>", ">curso</span>", ">Kurs</span>"),
("Полка стоит в Библиотеке SeedWave. Она бесплатная и станет первым кирпичом твоего внешнего круга.",
 "A estante fica na Biblioteca SeedWave. É gratuita e será o primeiro tijolo do seu círculo exterior.",
 "The shelf lives in the SeedWave Library. It’s free and becomes the first brick of your outer circle.",
 "La estantería está en la Biblioteca SeedWave. Es gratuita y será el primer ladrillo de tu círculo exterior.",
 "Das Regal steht in der SeedWave-Bibliothek. Es ist kostenlos und wird der erste Baustein deines äußeren Kreises."),
(">Поставить свою полку</a>", ">Montar a minha estante</a>", ">Put up my shelf</a>", ">Montar mi estantería</a>", ">Mein Regal aufstellen</a>"),
(">Посмотреть полку Игоря</a>", ">Ver a estante do Igor</a>", ">See Igor’s shelf</a>", ">Ver la estantería de Igor</a>", ">Igors Regal ansehen</a>"),
# ---------- три шага
("Свой Аватар за три шага<small>Полка, задание для ИИ, отметка", "O seu Avatar em três passos<small>Estante, tarefa para a IA, registo",
 "Your Avatar in three steps<small>Shelf, a task for your AI, check-in", "Tu Avatar en tres pasos<small>Estantería, tarea para la IA, registro",
 "Dein Avatar in drei Schritten<small>Regal, Auftrag für die KI, Anmeldung"),
("<b>Поставь полку</b>", "<b>Monte a estante</b>", "<b>Put up a shelf</b>", "<b>Monta la estantería</b>", "<b>Stell das Regal auf</b>"),
("Пять книг, фильмов и курсов. Пять минут.", "Cinco livros, filmes e cursos. Cinco minutos.", "Five books, films and courses. Five minutes.",
 "Cinco libros, películas y cursos. Cinco minutos.", "Fünf Bücher, Filme und Kurse. Fünf Minuten."),
("<b>Дай своему ИИ это задание</b>", "<b>Dê esta tarefa à sua IA</b>", "<b>Give your AI this task</b>", "<b>Dale esta tarea a tu IA</b>", "<b>Gib deiner KI diesen Auftrag</b>"),
("Подойдёт Claude, ChatGPT или любой ИИ, с которым ты уже разговариваешь. Он сам задаст вопросы, тебе останется отвечать.",
 "Serve o Claude, o ChatGPT ou qualquer IA com que já fale. Ela própria faz as perguntas; só tem de responder.",
 "Claude, ChatGPT or any AI you already talk to will do. It asks the questions itself; you just answer.",
 "Vale Claude, ChatGPT o cualquier IA con la que ya hables. Ella misma hará las preguntas; tú solo respondes.",
 "Claude, ChatGPT oder jede KI, mit der du schon sprichst. Sie stellt die Fragen selbst, du antwortest nur."),
("Задание для твоего ИИ", "Tarefa para a sua IA", "Task for your AI", "Tarea para tu IA", "Auftrag für deine KI"),
("""Стань моим цифровым Аватаром. Задавай мне по одному вопросу и коротко записывай ответы:
1) что мне сейчас интересно;
2) что я умею и в чём мои сильные стороны;
3) кого и что я ищу;
4) на каких условиях я готов работать на кого-то или нанять кого-то;
5) что из этого можно показывать другим людям и их Аватарам, а что остаётся только между нами.
В конце собери мою визитку из трёх блоков: «Мне интересно», «Я ищу», «Я могу дать».""",
"""Torna-te o meu Avatar digital. Faz-me uma pergunta de cada vez e regista as respostas em poucas palavras:
1) o que me interessa agora;
2) o que sei fazer e quais são os meus pontos fortes;
3) quem e o que procuro;
4) em que condições estou disposto a trabalhar para alguém ou a contratar alguém;
5) o que disto se pode mostrar a outras pessoas e aos seus Avatares e o que fica só entre nós.
No fim, monta o meu cartão de visita com três blocos: «Interessa-me», «Procuro», «Posso dar».""",
"""Become my digital Avatar. Ask me one question at a time and note the answers briefly:
1) what interests me right now;
2) what I can do and what my strengths are;
3) who and what I’m looking for;
4) on what terms I’m ready to work for someone or hire someone;
5) what of this can be shown to other people and their Avatars, and what stays just between us.
At the end, put together my card in three blocks: “I’m interested in”, “I’m looking for”, “I can offer”.""",
"""Conviértete en mi Avatar digital. Hazme una pregunta cada vez y anota las respuestas brevemente:
1) qué me interesa ahora;
2) qué sé hacer y cuáles son mis puntos fuertes;
3) a quién y qué busco;
4) en qué condiciones estoy dispuesto a trabajar para alguien o a contratar a alguien;
5) qué de todo esto se puede mostrar a otras personas y a sus Avatares, y qué queda solo entre nosotros.
Al final, crea mi tarjeta con tres bloques: «Me interesa», «Busco», «Puedo aportar».""",
"""Werde mein digitaler Avatar. Stell mir jeweils eine Frage und notiere die Antworten kurz:
1) was mich gerade interessiert;
2) was ich kann und wo meine Stärken liegen;
3) wen und was ich suche;
4) zu welchen Bedingungen ich für jemanden arbeiten oder jemanden einstellen würde;
5) was davon anderen Menschen und ihren Avataren gezeigt werden darf und was nur unter uns bleibt.
Stell am Ende meine Visitenkarte aus drei Blöcken zusammen: „Mich interessiert“, „Ich suche“, „Ich kann bieten“."""),
(">Скопировать задание</button>", ">Copiar a tarefa</button>", ">Copy the task</button>", ">Copiar la tarea</button>", ">Auftrag kopieren</button>"),
("<b>Отметься ниже</b>", "<b>Registe-se abaixo</b>", "<b>Check in below</b>", "<b>Regístrate abajo</b>", "<b>Melde dich unten an</b>"),
("Аватар Игоря познакомится с твоим. Первая проба: два Аватара, одна повестка, по три вопроса в каждую сторону.",
 "O Avatar do Igor vai conhecer o seu. Primeiro teste: dois Avatares, uma agenda, três perguntas para cada lado.",
 "Igor’s Avatar will meet yours. First trial: two Avatars, one agenda, three questions each way.",
 "El Avatar de Igor conocerá al tuyo. Primera prueba: dos Avatares, un orden del día, tres preguntas en cada sentido.",
 "Igors Avatar lernt deinen kennen. Erster Versuch: zwei Avatare, eine Agenda, drei Fragen in jede Richtung."),
(">Инструкция с картинками</a>", ">Instruções com imagens</a>", ">Guide with pictures</a>", ">Instrucciones con imágenes</a>", ">Anleitung mit Bildern</a>"),
# ---------- десять тем
("Живой пример<small>Что ищет Аватар Игоря: десять тем", "Exemplo vivo<small>O que procura o Avatar do Igor: dez temas",
 "A live example<small>What Igor’s Avatar is looking for: ten topics", "Ejemplo vivo<small>Qué busca el Avatar de Igor: diez temas",
 "Ein lebendes Beispiel<small>Was Igors Avatar sucht: zehn Themen"),
("Игорь Картузов, SeedWave, Фуншал. Его Аватар уже работает.", "Igor Kartuzov, SeedWave, Funchal. O Avatar dele já está a trabalhar.",
 "Igor Kartuzov, SeedWave, Funchal. His Avatar is already at work.", "Igor Kartuzov, SeedWave, Funchal. Su Avatar ya está trabajando.",
 "Igor Kartuzov, SeedWave, Funchal. Sein Avatar arbeitet schon."),
("<b>Книга как коммерческий проект.</b> <span>Фантастический роман о Мадейре с расчётом на фильм. Ищу людей из мира книг и кино.</span>",
 "<b>O livro como projeto comercial.</b> <span>Romance de ficção científica sobre a Madeira, pensado também para cinema. Procuro pessoas do mundo dos livros e do cinema.</span>",
 "<b>The book as a commercial project.</b> <span>A science fiction novel about Madeira, written with a film in mind. Looking for people from books and film.</span>",
 "<b>El libro como proyecto comercial.</b> <span>Novela de ciencia ficción sobre Madeira, pensada también para el cine. Busco gente del mundo del libro y del cine.</span>",
 "<b>Das Buch als kommerzielles Projekt.</b> <span>Ein Science-Fiction-Roman über Madeira, mit Blick auf einen Film. Ich suche Menschen aus der Welt der Bücher und des Films.</span>"),
("<b>ИИ-агенты и цифровые Аватары.</b> <span>Ищу тех, кто делает своего, чтобы тренировать их вместе.</span>",
 "<b>Agentes de IA e Avatares digitais.</b> <span>Procuro quem esteja a criar o seu, para os treinarmos juntos.</span>",
 "<b>AI agents and digital Avatars.</b> <span>Looking for people building their own, to train them together.</span>",
 "<b>Agentes de IA y Avatares digitales.</b> <span>Busco a quien esté creando el suyo, para entrenarlos juntos.</span>",
 "<b>KI-Agenten und digitale Avatare.</b> <span>Ich suche Leute, die ihren eigenen bauen, um sie gemeinsam zu trainieren.</span>"),
("<b>Ипотека на Мадейре без банковского кредита.</b> <span>Жилищный кооператив: выкуп своей квартиры вместо аренды.</span>",
 "<b>Casa própria na Madeira sem crédito bancário.</b> <span>Cooperativa de habitação: comprar a sua casa em vez de pagar renda.</span>",
 "<b>A home on Madeira without a bank loan.</b> <span>Housing cooperative: buy out your flat instead of paying rent.</span>",
 "<b>Vivienda en Madeira sin préstamo bancario.</b> <span>Cooperativa de vivienda: comprar tu piso en lugar de pagar alquiler.</span>",
 "<b>Wohneigentum auf Madeira ohne Bankkredit.</b> <span>Wohnungsgenossenschaft: die eigene Wohnung abzahlen statt Miete zahlen.</span>"),
("<b>ИИ-секретарь как готовый результат.</b> <span>Почта, календарь, сроки.</span>",
 "<b>Secretário de IA como resultado pronto.</b> <span>E-mail, agenda, prazos.</span>",
 "<b>An AI secretary as a ready result.</b> <span>Email, calendar, deadlines.</span>",
 "<b>Secretario de IA como resultado listo.</b> <span>Correo, agenda, plazos.</span>",
 "<b>KI-Sekretär als fertiges Ergebnis.</b> <span>E-Mail, Kalender, Fristen.</span>"),
("<b>Проекты для платформы SeedWave.</b> <span>Авторы со своей идеей и исполнители.</span>",
 "<b>Projetos para a plataforma SeedWave.</b> <span>Autores com ideia própria e executores.</span>",
 "<b>Projects for the SeedWave platform.</b> <span>Authors with their own idea, and makers.</span>",
 "<b>Proyectos para la plataforma SeedWave.</b> <span>Autores con idea propia y profesionales que la ejecuten.</span>",
 "<b>Projekte für die SeedWave-Plattform.</b> <span>Autoren mit eigener Idee und Umsetzer.</span>"),
("<b>Здоровье мозга и долголетие.</b> <span>Ясная голова после пятидесяти.</span>",
 "<b>Saúde do cérebro e longevidade.</b> <span>Cabeça clara depois dos cinquenta.</span>",
 "<b>Brain health and longevity.</b> <span>A clear head after fifty.</span>",
 "<b>Salud cerebral y longevidad.</b> <span>Mente clara después de los cincuenta.</span>",
 "<b>Gehirngesundheit und Langlebigkeit.</b> <span>Ein klarer Kopf nach fünfzig.</span>"),
("<b>Цифровое будущее Мадейры.</b> <span>Бесплатные сервисы для острова.</span>",
 "<b>O futuro digital da Madeira.</b> <span>Serviços gratuitos para a ilha.</span>",
 "<b>Madeira’s digital future.</b> <span>Free services for the island.</span>",
 "<b>El futuro digital de Madeira.</b> <span>Servicios gratuitos para la isla.</span>",
 "<b>Madeiras digitale Zukunft.</b> <span>Kostenlose Dienste für die Insel.</span>"),
("<b>Гранты и субсидии для бизнеса.</b> <span>Мадейра и Португалия.</span>",
 "<b>Apoios e subsídios para empresas.</b> <span>Madeira e Portugal.</span>",
 "<b>Grants and subsidies for business.</b> <span>Madeira and Portugal.</span>",
 "<b>Ayudas y subvenciones para empresas.</b> <span>Madeira y Portugal.</span>",
 "<b>Förderungen und Zuschüsse für Unternehmen.</b> <span>Madeira und Portugal.</span>"),
("<b>Коммерческая недвижимость и аренда с ИИ.</b> <span>Счета, оплаты, документы.</span>",
 "<b>Imóveis comerciais e arrendamento com IA.</b> <span>Faturas, pagamentos, documentos.</span>",
 "<b>Commercial property and rentals with AI.</b> <span>Invoices, payments, documents.</span>",
 "<b>Inmuebles comerciales y alquiler con IA.</b> <span>Facturas, pagos, documentos.</span>",
 "<b>Gewerbeimmobilien und Vermietung mit KI.</b> <span>Rechnungen, Zahlungen, Dokumente.</span>"),
("<b>Смысл, энергия, просветление.</b> <span>Живой разговор и кофе.</span>",
 "<b>Sentido, energia, iluminação.</b> <span>Conversa ao vivo e café.</span>",
 "<b>Meaning, energy, enlightenment.</b> <span>A real conversation over coffee.</span>",
 "<b>Sentido, energía, iluminación.</b> <span>Conversación en persona y café.</span>",
 "<b>Sinn, Energie, Erleuchtung.</b> <span>Ein echtes Gespräch bei Kaffee.</span>"),
("<b>И главное во всех десяти:</b> ищу партнёров, готовых развивать проект за долю в нём.",
 "<b>E o principal em todos os dez:</b> procuro parceiros dispostos a desenvolver um projeto em troca de uma participação nele.",
 "<b>And the key thing across all ten:</b> I’m looking for partners ready to develop a project for a share in it.",
 "<b>Y lo principal en los diez:</b> busco socios dispuestos a desarrollar un proyecto a cambio de una participación en él.",
 "<b>Und das Wichtigste bei allen zehn:</b> Ich suche Partner, die ein Projekt gegen eine Beteiligung daran mitentwickeln."),
("<b>Открытость за открытость.</b> Подробности по каждой теме, контакты и места встреч открываются тому, кто рассказал о себе. Тебе и твоему Аватару.",
 "<b>Abertura por abertura.</b> Os pormenores de cada tema, os contactos e os locais de encontro abrem-se a quem falou de si. A si e ao seu Avatar.",
 "<b>Openness for openness.</b> Details on each topic, contacts and meeting places open up to those who have shared about themselves. To you and your Avatar.",
 "<b>Apertura por apertura.</b> Los detalles de cada tema, los contactos y los lugares de encuentro se abren a quien ha contado sobre sí. A ti y a tu Avatar.",
 "<b>Offenheit gegen Offenheit.</b> Details zu jedem Thema, Kontakte und Treffpunkte öffnen sich dem, der von sich erzählt hat. Dir und deinem Avatar."),
# ---------- отметка
("Отметься: пусть Аватары познакомятся", "Registe-se: deixe os Avatares conhecerem-se", "Check in: let the Avatars meet",
 "Regístrate: que los Avatares se conozcan", "Melde dich an: Lass die Avatare sich kennenlernen"),
("Имя, почта и пять нажатий.", "Nome, e-mail e cinco toques.", "Name, email and five taps.", "Nombre, correo y cinco toques.", "Name, E-Mail und fünf Klicks."),
("Как тебя зовут<input", "Como se chama<input", "Your name<input", "Cómo te llamas<input", "Wie heißt du<input"),
("Почта, на неё придёт личная ссылка<input", "E-mail, para onde vai a ligação pessoal<input", "Email — your personal link will come here<input",
 "Correo, ahí llegará tu enlace personal<input", "E-Mail, an die dein persönlicher Link geht<input"),
("Выбери пять тем или больше. Печатать не нужно. ", "Escolha cinco temas ou mais. Não precisa de escrever. ", "Pick five topics or more. No typing needed. ",
 "Elige cinco temas o más. No hace falta escribir. ", "Wähl fünf Themen oder mehr. Tippen nicht nötig. "),
(">0 из 5<", ">0 de 5<", ">0 of 5<", ">0 de 5<", ">0 von 5<"),
("='0 из 5'", "='0 de 5'", "='0 of 5'", "='0 de 5'", "='0 von 5'"),
("+' из 5'", "+' de 5'", "+' of 5'", "+' de 5'", "+' von 5'"),
(">ИИ и Аватары<", ">IA e Avatares<", ">AI and Avatars<", ">IA y Avatares<", ">KI und Avatare<"),
(">Свой бизнес<", ">Negócio próprio<", ">My own business<", ">Negocio propio<", ">Eigenes Unternehmen<"),
(">Ищу работу или заказы<", ">Procuro trabalho ou clientes<", ">Looking for work or clients<", ">Busco trabajo o encargos<", ">Suche Arbeit oder Aufträge<"),
(">Ищу исполнителей<", ">Procuro executores<", ">Looking for contractors<", ">Busco profesionales<", ">Suche Umsetzer<"),
(">Ищу партнёров<", ">Procuro parceiros<", ">Looking for partners<", ">Busco socios<", ">Suche Partner<"),
(">Инвестиции<", ">Investimentos<", ">Investment<", ">Inversiones<", ">Investitionen<"),
(">Недвижимость<", ">Imobiliário<", ">Real estate<", ">Inmuebles<", ">Immobilien<"),
(">Мадейра<", ">Madeira<", ">Madeira<", ">Madeira<", ">Madeira<"),
(">Книги и кино<", ">Livros e cinema<", ">Books and film<", ">Libros y cine<", ">Bücher und Film<"),
(">Обучение<", ">Formação<", ">Learning<", ">Formación<", ">Lernen<"),
(">Здоровье и долголетие<", ">Saúde e longevidade<", ">Health and longevity<", ">Salud y longevidad<", ">Gesundheit und Langlebigkeit<"),
(">Гранты и субсидии<", ">Apoios e subsídios<", ">Grants and subsidies<", ">Ayudas y subvenciones<", ">Förderungen und Zuschüsse<"),
(">Путешествия<", ">Viagens<", ">Travel<", ">Viajes<", ">Reisen<"),
(">Смысл и энергия<", ">Sentido e energia<", ">Meaning and energy<", ">Sentido y energía<", ">Sinn und Energie<"),
("Своя тема или второй контакт: Telegram, WhatsApp, LinkedIn (по желанию)", "Tema próprio ou segundo contacto: Telegram, WhatsApp, LinkedIn (opcional)",
 "Your own topic or a second contact: Telegram, WhatsApp, LinkedIn (optional)", "Tema propio o segundo contacto: Telegram, WhatsApp, LinkedIn (opcional)",
 "Eigenes Thema oder zweiter Kontakt: Telegram, WhatsApp, LinkedIn (optional)"),
("Согласен, что Игорь Картузов и его ИИ-Аватар сохранят эти данные, чтобы ответить мне и подобрать общие темы.",
 "Aceito que Igor Kartuzov e o seu Avatar de IA guardem estes dados para me responder e encontrar temas em comum.",
 "I agree that Igor Kartuzov and his AI Avatar may keep this data to reply to me and find common topics.",
 "Acepto que Igor Kartuzov y su Avatar de IA guarden estos datos para responderme y encontrar temas en común.",
 "Ich bin einverstanden, dass Igor Kartuzov und sein KI-Avatar diese Daten speichern, um mir zu antworten und gemeinsame Themen zu finden."),
("Что происходит с моими данными", "O que acontece aos meus dados", "What happens to my data", "Qué pasa con mis datos", "Was mit meinen Daten passiert"),
("Данные получает только Игорь Картузов (SeedWave, Фуншал, Мадейра) и его ИИ-Аватар. Они хранятся в его рабочей базе и используются для одного: ответить тебе и найти общие темы. Третьим лицам и в рассылки они не передаются. Срок хранения — 12 месяцев с последнего контакта. Удалить или исправить данные можно в любой момент письмом на avatar@seedwave.pt.",
 "Os dados são recebidos apenas por Igor Kartuzov (SeedWave, Funchal, Madeira) e pelo seu Avatar de IA. Ficam guardados na sua base de trabalho e servem para uma só coisa: responder-lhe e encontrar temas em comum. Não são cedidos a terceiros nem usados em newsletters. Prazo de conservação: 12 meses após o último contacto. Pode apagar ou corrigir os dados a qualquer momento por e-mail para avatar@seedwave.pt.",
 "Only Igor Kartuzov (SeedWave, Funchal, Madeira) and his AI Avatar receive the data. It is kept in his working database and used for one thing: to reply to you and find common topics. It is not passed to third parties or used for mailings. Retention: 12 months from the last contact. You can delete or correct your data at any time by writing to avatar@seedwave.pt.",
 "Los datos los recibe solo Igor Kartuzov (SeedWave, Funchal, Madeira) y su Avatar de IA. Se guardan en su base de trabajo y se usan para una sola cosa: responderte y encontrar temas en común. No se ceden a terceros ni se usan para envíos masivos. Plazo de conservación: 12 meses desde el último contacto. Puedes borrar o corregir tus datos en cualquier momento escribiendo a avatar@seedwave.pt.",
 "Die Daten erhalten nur Igor Kartuzov (SeedWave, Funchal, Madeira) und sein KI-Avatar. Sie werden in seiner Arbeitsdatenbank gespeichert und nur für eines genutzt: dir zu antworten und gemeinsame Themen zu finden. Sie werden nicht an Dritte weitergegeben und nicht für Newsletter verwendet. Speicherdauer: 12 Monate ab dem letzten Kontakt. Du kannst deine Daten jederzeit per E-Mail an avatar@seedwave.pt löschen oder berichtigen lassen."),
(">Отметиться и получить ссылку</button>", ">Registar e receber a ligação</button>", ">Check in and get the link</button>",
 ">Registrarme y recibir el enlace</button>", ">Anmelden und Link erhalten</button>"),
(">Переслать другу</button>", ">Enviar a um amigo</button>", ">Send to a friend</button>", ">Enviar a un amigo</button>", ">An einen Freund schicken</button>"),
("Человек и его ИИ-пилоты. Связь только сообщениями. Анимация создана с ИИ.",
 "A pessoa e os seus pilotos de IA. Contacto só por mensagem. Animação criada com IA.",
 "A person and their AI pilots. Contact by message only. Animation made with AI.",
 "Una persona y sus pilotos de IA. Contacto solo por mensaje. Animación creada con IA.",
 "Ein Mensch und seine KI-Piloten. Kontakt nur per Nachricht. Animation mit KI erstellt."),
# ---------- сообщения скрипта
("'Скопировано. Вставь в чат со своим ИИ'", "'Copiado. Cole no chat com a sua IA'", "'Copied. Paste it into the chat with your AI'",
 "'Copiado. Pégalo en el chat con tu IA'", "'Kopiert. Füg es in den Chat mit deiner KI ein'"),
("'Текст выделен — скопируй его'", "'Texto selecionado — copie-o'", "'Text selected — copy it'", "'Texto seleccionado: cópialo'", "'Text markiert — kopier ihn'"),
("'Ссылка скопирована — вставь в сообщение'", "'Ligação copiada — cole numa mensagem'", "'Link copied — paste it into a message'",
 "'Enlace copiado: pégalo en un mensaje'", "'Link kopiert — füg ihn in eine Nachricht ein'"),
("'Нужны имя и рабочая почта.'", "'Precisamos do nome e de um e-mail válido.'", "'We need a name and a working email.'",
 "'Necesitamos un nombre y un correo válido.'", "'Wir brauchen einen Namen und eine gültige E-Mail.'"),
("'Выбери пять тем. Сейчас их '", "'Escolha cinco temas. Agora tem '", "'Pick five topics. Right now: '", "'Elige cinco temas. Ahora tienes '", "'Wähl fünf Themen. Gerade sind es '"),
("'Отметь согласие на хранение данных.'", "'Marque o consentimento para guardar os dados.'", "'Please tick the consent to store the data.'",
 "'Marca el consentimiento para guardar los datos.'", "'Bitte bestätige die Einwilligung zur Datenspeicherung.'"),
("'Отправляю…'", "'A enviar…'", "'Sending…'", "'Enviando…'", "'Wird gesendet…'"),
("'Готово. Игорь или его Аватар пришлёт личную ссылку на твою почту.'", "'Feito. O Igor ou o Avatar dele envia-lhe a ligação pessoal por e-mail.'",
 "'Done. Igor or his Avatar will send a personal link to your email.'", "'Hecho. Igor o su Avatar te enviará un enlace personal a tu correo.'",
 "'Fertig. Igor oder sein Avatar schickt dir einen persönlichen Link per E-Mail.'"),
("'Не получилось отправить. Попробуй ещё раз или напиши на avatar@seedwave.pt.'", "'Não foi possível enviar. Tente outra vez ou escreva para avatar@seedwave.pt.'",
 "'Couldn’t send. Try again or write to avatar@seedwave.pt.'", "'No se pudo enviar. Inténtalo de nuevo o escribe a avatar@seedwave.pt.'",
 "'Senden hat nicht geklappt. Versuch es noch einmal oder schreib an avatar@seedwave.pt.'"),
# ---------- инструкция
("Как собрать своего Аватара: три шага с картинками", "Como montar o seu Avatar: três passos com imagens", "How to build your Avatar: three steps with pictures",
 "Cómo crear tu Avatar: tres pasos con imágenes", "So baust du deinen Avatar: drei Schritte mit Bildern"),
("Инструкция с картинками: поставь полку, дай своему ИИ готовое задание, отметься. Пятнадцать минут — и у тебя есть цифровой Аватар, который знакомится с нужными людьми.",
 "Instruções com imagens: monte a estante, dê à sua IA uma tarefa pronta, registe-se. Quinze minutos e tem um Avatar digital que conhece as pessoas certas.",
 "A guide with pictures: put up a shelf, give your AI a ready task, check in. Fifteen minutes and you have a digital Avatar that meets the right people.",
 "Instrucciones con imágenes: monta tu estantería, dale a tu IA una tarea lista, regístrate. Quince minutos y tienes un Avatar digital que conoce a las personas adecuadas.",
 "Anleitung mit Bildern: Regal aufstellen, deiner KI einen fertigen Auftrag geben, anmelden. Fünfzehn Minuten — und du hast einen digitalen Avatar, der die richtigen Menschen kennenlernt."),
("Полка, задание для своего ИИ, отметка. Пятнадцать минут.", "Estante, tarefa para a sua IA, registo. Quinze minutos.", "Shelf, a task for your AI, check-in. Fifteen minutes.",
 "Estantería, tarea para tu IA, registro. Quince minutos.", "Regal, Auftrag für deine KI, Anmeldung. Fünfzehn Minuten."),
("Пятнадцать минут. Понадобится телефон и любой ИИ, с которым ты уже разговариваешь.", "Quinze minutos. Precisa do telemóvel e de qualquer IA com que já fale.",
 "Fifteen minutes. You need a phone and any AI you already talk to.", "Quince minutos. Necesitas el móvil y cualquier IA con la que ya hables.",
 "Fünfzehn Minuten. Du brauchst ein Handy und irgendeine KI, mit der du schon sprichst."),
("Если тебе написал <b>Аватар Игоря</b> — это ИИ-представитель Игоря Картузова, не сам Игорь. Он всегда говорит об этом в первой строке. Игорь видит переписку и все решения принимает сам. Твой Аватар будет работать так же.",
 "Se lhe escreveu o <b>Avatar do Igor</b>, é o representante de IA de Igor Kartuzov, não o próprio Igor. Diz-o sempre na primeira linha. O Igor vê a conversa e toma todas as decisões ele mesmo. O seu Avatar vai funcionar da mesma forma.",
 "If <b>Igor’s Avatar</b> has written to you, it’s Igor Kartuzov’s AI representative, not Igor himself. It always says so in the first line. Igor sees the conversation and makes every decision himself. Your Avatar will work the same way.",
 "Si te ha escrito el <b>Avatar de Igor</b>, es el representante de IA de Igor Kartuzov, no Igor en persona. Siempre lo dice en la primera línea. Igor ve la conversación y toma todas las decisiones él mismo. Tu Avatar funcionará igual.",
 "Wenn dir <b>Igors Avatar</b> geschrieben hat: Das ist der KI-Vertreter von Igor Kartuzov, nicht Igor selbst. Das sagt er immer in der ersten Zeile. Igor sieht den Austausch und trifft alle Entscheidungen selbst. Dein Avatar wird genauso arbeiten."),
("Поставь свою полку<span", "Monte a sua estante<span", "Put up your shelf<span", "Monta tu estantería<span", "Stell dein Regal auf<span"),
(">5 минут<", ">5 minutos<", ">5 minutes<", ">5 minutos<", ">5 Minuten<"),
(">7 минут<", ">7 minutos<", ">7 minutes<", ">7 minutos<", ">7 Minuten<"),
(">3 минуты<", ">3 minutos<", ">3 minutes<", ">3 minutos<", ">3 Minuten<"),
("Пять книг, фильмов и курсов, которые тебя сделали. По ним Аватар поймёт, на какой ты волне.",
 "Cinco livros, filmes e cursos que o formaram. Por eles o Avatar percebe em que onda está.",
 "Five books, films and courses that shaped you. From them the Avatar gets your wavelength.",
 "Cinco libros, películas y cursos que te formaron. Por ellos el Avatar entenderá en qué onda estás.",
 "Fünf Bücher, Filme und Kurse, die dich geprägt haben. Daran erkennt der Avatar deine Wellenlänge."),
("Пример полки в Библиотеке: стопка книг и фильмов с подписями", "Exemplo de estante na Biblioteca: pilha de livros e filmes com legendas",
 "Example of a shelf in the Library: a stack of books and films with captions", "Ejemplo de estantería en la Biblioteca: pila de libros y películas con rótulos",
 "Beispiel für ein Regal in der Bibliothek: ein Stapel Bücher und Filme mit Beschriftungen"),
("<li>Открой Библиотеку.</li><li>Нажми «Моя» и добавь первые пять названий.</li><li>К каждому — одна мысль, которую ты взял в дело.</li>",
 "<li>Abra a Biblioteca.</li><li>Comece a sua estante e adicione os primeiros cinco títulos.</li><li>A cada um, junte uma ideia que pôs em prática.</li>",
 "<li>Open the Library.</li><li>Start your shelf and add the first five titles.</li><li>For each one, add one idea you put to use.</li>",
 "<li>Abre la Biblioteca.</li><li>Empieza tu estantería y añade los primeros cinco títulos.</li><li>A cada uno, añade una idea que pusiste en práctica.</li>",
 "<li>Öffne die Bibliothek.</li><li>Leg dein Regal an und füge die ersten fünf Titel hinzu.</li><li>Zu jedem einen Gedanken, den du umgesetzt hast.</li>"),
(">Открыть Библиотеку</a>", ">Abrir a Biblioteca</a>", ">Open the Library</a>", ">Abrir la Biblioteca</a>", ">Bibliothek öffnen</a>"),
("Дай своему ИИ задание<span", "Dê uma tarefa à sua IA<span", "Give your AI a task<span", "Dale una tarea a tu IA<span", "Gib deiner KI einen Auftrag<span"),
("Подойдёт Claude, ChatGPT или любой другой. Он сам задаст пять вопросов, тебе останется отвечать, хоть голосом.",
 "Serve o Claude, o ChatGPT ou qualquer outra. Ela própria faz cinco perguntas; só tem de responder, até por voz.",
 "Claude, ChatGPT or any other will do. It asks five questions itself; you just answer, even by voice.",
 "Vale Claude, ChatGPT o cualquier otra. Ella misma hará cinco preguntas; tú solo respondes, incluso por voz.",
 "Claude, ChatGPT oder eine andere. Sie stellt selbst fünf Fragen, du antwortest nur — auch per Sprache."),
("Карточка «Свой Аватар за три шага» с готовым заданием и кнопкой «Скопировать задание»",
 "Cartão «O seu Avatar em três passos» com a tarefa pronta e o botão «Copiar a tarefa»",
 "The “Your Avatar in three steps” card with the ready task and the “Copy the task” button",
 "Tarjeta «Tu Avatar en tres pasos» con la tarea lista y el botón «Copiar la tarea»",
 "Karte „Dein Avatar in drei Schritten“ mit fertigem Auftrag und der Schaltfläche „Auftrag kopieren“"),
("<li>Нажми «Скопировать задание».</li><li>Вставь его в чат со своим ИИ.</li><li>Ответь на вопросы. В конце ИИ соберёт визитку из трёх блоков: «Мне интересно», «Я ищу», «Я могу дать».</li>",
 "<li>Toque em «Copiar a tarefa».</li><li>Cole-a no chat com a sua IA.</li><li>Responda às perguntas. No fim, a IA monta o cartão de visita com três blocos: «Interessa-me», «Procuro», «Posso dar».</li>",
 "<li>Tap “Copy the task”.</li><li>Paste it into the chat with your AI.</li><li>Answer the questions. At the end the AI puts together a card in three blocks: “I’m interested in”, “I’m looking for”, “I can offer”.</li>",
 "<li>Toca «Copiar la tarea».</li><li>Pégala en el chat con tu IA.</li><li>Responde a las preguntas. Al final la IA creará una tarjeta con tres bloques: «Me interesa», «Busco», «Puedo aportar».</li>",
 "<li>Tipp auf „Auftrag kopieren“.</li><li>Füg ihn in den Chat mit deiner KI ein.</li><li>Beantworte die Fragen. Am Ende stellt die KI eine Visitenkarte aus drei Blöcken zusammen: „Mich interessiert“, „Ich suche“, „Ich kann bieten“.</li>"),
(">Взять задание</a>", ">Obter a tarefa</a>", ">Get the task</a>", ">Obtener la tarea</a>", ">Auftrag holen</a>"),
("Отметься<span", "Registe-se<span", "Check in<span", "Regístrate<span", "Melde dich an<span"),
("Имя, почта и пять тем кнопками. После этого Аватар Игоря познакомится с твоим: одна повестка, по три вопроса в каждую сторону.",
 "Nome, e-mail e cinco temas com botões. Depois, o Avatar do Igor conhece o seu: uma agenda, três perguntas para cada lado.",
 "Name, email and five topics as buttons. Then Igor’s Avatar meets yours: one agenda, three questions each way.",
 "Nombre, correo y cinco temas con botones. Después, el Avatar de Igor conocerá al tuyo: un orden del día, tres preguntas en cada sentido.",
 "Name, E-Mail und fünf Themen per Knopfdruck. Danach lernt Igors Avatar deinen kennen: eine Agenda, drei Fragen in jede Richtung."),
("Форма отметки: имя, почта и темы, выбранные кнопками", "Formulário de registo: nome, e-mail e temas escolhidos com botões",
 "Check-in form: name, email and topics picked with buttons", "Formulario de registro: nombre, correo y temas elegidos con botones",
 "Anmeldeformular: Name, E-Mail und per Knopf gewählte Themen"),
(">Перейти к отметке</a>", ">Ir para o registo</a>", ">Go to check-in</a>", ">Ir al registro</a>", ">Zur Anmeldung</a>"),
("Поставь Avatar на экран телефона", "Ponha o Avatar no ecrã do telemóvel", "Put Avatar on your phone’s home screen",
 "Pon Avatar en la pantalla del móvil", "Leg Avatar auf den Startbildschirm deines Handys"),
("Тогда он открывается одним нажатием, как приложение.", "Assim abre com um toque, como uma aplicação.", "Then it opens with one tap, like an app.",
 "Así se abre con un toque, como una aplicación.", "Dann öffnet er sich mit einem Tipp, wie eine App."),
(">Установить приложение</button>", ">Instalar a aplicação</button>", ">Install the app</button>", ">Instalar la aplicación</button>", ">App installieren</button>"),
("<b>iPhone:</b> кнопка «Поделиться» внизу → «На экран „Домой“».", "<b>iPhone:</b> botão «Partilhar» em baixo → «Adicionar ao ecrã principal».",
 "<b>iPhone:</b> the Share button at the bottom → “Add to Home Screen”.", "<b>iPhone:</b> botón «Compartir» abajo → «Añadir a pantalla de inicio».",
 "<b>iPhone:</b> Teilen-Taste unten → „Zum Home-Bildschirm“."),
("<b>Android:</b> три точки вверху → «Установить приложение» или «Добавить на главный экран».",
 "<b>Android:</b> três pontos em cima → «Instalar aplicação» ou «Adicionar ao ecrã principal».",
 "<b>Android:</b> three dots at the top → “Install app” or “Add to Home screen”.",
 "<b>Android:</b> tres puntos arriba → «Instalar aplicación» o «Añadir a pantalla de inicio».",
 "<b>Android:</b> drei Punkte oben → „App installieren“ oder „Zum Startbildschirm hinzufügen“."),
("Вопросы по дороге можно задать письмом: <b>avatar@seedwave.pt</b>. Ответит Аватар Игоря и так и подпишется.",
 "Dúvidas pelo caminho? Escreva para <b>avatar@seedwave.pt</b>. Responde o Avatar do Igor, e assina como tal.",
 "Questions along the way? Email <b>avatar@seedwave.pt</b>. Igor’s Avatar will reply and sign as such.",
 "¿Dudas por el camino? Escribe a <b>avatar@seedwave.pt</b>. Responderá el Avatar de Igor y firmará como tal.",
 "Fragen unterwegs? Schreib an <b>avatar@seedwave.pt</b>. Igors Avatar antwortet und unterschreibt auch so."),
(">← На страницу Avatar</a>", ">← Voltar à página Avatar</a>", ">← Back to the Avatar page</a>", ">← Volver a la página de Avatar</a>", ">← Zur Avatar-Seite</a>"),
]

BAD = ("помочь", "ajudar", "help", "ayudar", "helfen")  # слово «помочь» и аналоги не ставим


def langtools(lang, path):
    menu = "".join(f'<a href="/avatar/{l}/{path}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""}>{NAMES[l]} <small>{l.upper()}</small></a>'
                   for l in LANGS)
    return (f'  <button class="rb" id="langb" type="button" aria-haspopup="true" aria-expanded="false" aria-label="{LANG_LAB[lang]}">{lang.upper()}</button>\n'
            f'  <button class="rb" id="themeb" type="button" aria-label="Тема: день или ночь">☾</button>\n'
            f'  <div class="menu" id="langm" hidden>{menu}</div>')


def hreflang(path):
    return "\n".join([f'<link rel="alternate" hreflang="{l}" href="https://seedwave.pt/avatar/{l}/{path}">' for l in LANGS]
                     + [f'<link rel="alternate" hreflang="x-default" href="https://seedwave.pt/avatar/{path}">' if path == ""
                        else f'<link rel="alternate" hreflang="x-default" href="https://seedwave.pt/avatar/pt/{path}">'])


def check_rows():
    for r in ROWS:
        assert len(r) == 5, r[0][:40]
        for t in r[1:]:
            low = t.lower()
            assert not any(b in low for b in BAD), ("запретное слово", t[:60])
            if r[0].startswith("'"):  # строки внутри JS в одинарных кавычках
                assert t.startswith("'") and t.endswith("'") and "'" not in t[1:-1], t
            elif "'" in t and not r[0].startswith("?'") and not r[0].startswith("='") and not r[0].startswith("+'"):
                raise AssertionError(("прямой апостроф в переводе", t[:60]))
            assert '"' not in t, ("прямая кавычка в переводе", t[:60])


def render(tpl, lang, used, path):
    out = tpl
    if lang != "ru":
        rows = sorted(ROWS, key=lambda r: -len(r[0]))
        k = {"pt": 1, "en": 2, "es": 3, "de": 4}[lang]
        for r in rows:
            if r[0] in out:
                out = out.replace(r[0], r[k])
                used.add(r[0])
    rep = {"lang": lang, "locale": LOCALE[lang], "bl": BL[lang],
           "hreflang": hreflang(""), "hreflang_g": hreflang("guia/"),
           "langtools": langtools(lang, ""), "langtools_g": langtools(lang, "guia/"),
           "shots_note": "" if lang == "ru" else f' <p class="mute" style="font-size:14.5px">{SHOTS[lang]}</p>\n'}
    for key, v in rep.items():
        out = out.replace("{{" + key + "}}", v)
    if lang != "ru":
        th = dict(zip(["pt", "en", "es", "de"], ["Tema: dia ou noite", "Theme: day or night", "Tema: día o noche", "Thema: Tag oder Nacht"]))
        out = out.replace('aria-label="Тема: день или ночь"', f'aria-label="{th[lang]}"')
    assert "{{" not in out, (lang, path, out[out.index("{{"):out.index("{{") + 40])
    return out


check_rows()
TPL = {"about/": (SRC / "index.tpl.html").read_text(encoding="utf-8"), "guia/": (SRC / "guia.tpl.html").read_text(encoding="utf-8")}
used = set()
for lang in LANGS:
    for path, tpl in TPL.items():
        out = render(tpl, lang, used, path)
        dest = ROOT / lang / path / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")
        cyr = sum(1 for ch in out if "а" <= ch.lower() <= "я" or ch in "ёЁ")
        print("ok", lang, path or "index", len(out), "кириллица:", cyr)
    man = {"id": f"/avatar/{lang}/about/", "name": "Avatar · SeedWave", "short_name": "Avatar", "description": MAN[lang], "lang": lang,
           "start_url": f"/avatar/{lang}/about/", "scope": "/avatar/", "display": "standalone", "background_color": "#FBFAF7", "theme_color": "#FDEEE4",
           "icons": [{"src": "/avatar/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/avatar/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/avatar/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m" / f"avatar-{lang}.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

missing = [r[0][:50] for r in ROWS if r[0] not in used]
assert not missing, ("строки словаря не нашлись в шаблонах", missing)

# /avatar/ — выбор языка: сохранённый → язык браузера → PT
(ROOT / "index.html").write_text("""<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><title>Avatar · SeedWave.pt</title><meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="/avatar/avatar-icon.svg">
<meta property="og:site_name" content="Avatar · SeedWave.pt">
<meta property="og:title" content="Ты — о главном. Аватар — обо всём остальном">
<meta property="og:description" content="Рутину Аватар заберёт. Важное не пропустит.">
<meta property="og:image" content="https://seedwave.pt/avatar/preview/avatar-vertical.jpg">
<meta property="og:image:width" content="720"><meta property="og:image:height" content="1280">
<meta property="og:video" content="https://seedwave.pt/avatar/preview/avatar-vertical.mp4"><meta property="og:video:secure_url" content="https://seedwave.pt/avatar/preview/avatar-vertical.mp4"><meta property="og:video:type" content="video/mp4"><meta property="og:video:width" content="720"><meta property="og:video:height" content="1280">
<!-- 08.12.2026 решение Игоря: основные получатели короткой ссылки — русскоязычные в Telegram → превью RU вертикальное -->
<meta property="og:url" content="https://seedwave.pt/avatar/">
<meta name="twitter:card" content="summary_large_image">
<script>(function(){var L=['pt','en','ru','es','de'],l=null;try{l=localStorage.getItem('avatar.lang')}catch(e){}
if(L.indexOf(l)<0){l=(navigator.language||'pt').slice(0,2).toLowerCase();if(L.indexOf(l)<0)l='pt'}
location.replace('/avatar/'+l+'/'+location.search+location.hash)})();</script></head>
<body><a href="/avatar/pt/">Avatar · SeedWave</a></body></html>
""", encoding="utf-8")
print("ok /avatar/ (выбор языка)")
