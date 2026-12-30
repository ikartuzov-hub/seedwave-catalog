#!/usr/bin/env python3
"""Avatar · SeedWave — Лайт-чат на сайте: один шаблон (page.html) + 5 словарей → avatar/{lang}/chat/index.html.
Запуск из корня репо: python3 avatar/_src/chat/build.py
Решения Игоря 04.12.2026: Лайт — единый стандарт для ИИ; «гость в центре»; «Аватар» с большой буквы;
полка = «полка в Библиотеке SeedWave» + объяснение; механизм 1-й разговор с шаблонами → 2-й без → 3-й на сборку своего Аватара;
финальная фраза — вариант 1 с юмором («поболтать или поработать?»)."""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]  # avatar/
LANGS = ["pt", "en", "ru", "es", "de"]
NAMES = {"pt": "Português", "en": "English", "ru": "Русский", "es": "Español", "de": "Deutsch"}
BL = {"pt": "", "en": "en", "ru": "ru", "es": "es", "de": "de"}  # адреса Библиотеки
T = "translate(7.55 5.54) scale(0.8491)"
ICON = ('<svg viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="22" fill="#0E1725"/>'
        f'<g transform="{T}"><path d="M29 63 L50 17 L71 63 M38 46 H62" fill="none" stroke="#F0935A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>'
        '<path d="M20 80 Q30 74 40 80 Q50 86 60 80 Q70 74 80 80" fill="none" stroke="#F0935A" stroke-width="7" stroke-linecap="round"/></svg>')

U = {
"ru": dict(
 more_q="Нужны подробности?", more_a="О проекте Avatar",
 title="Поговори с цифровым Аватаром · Avatar · SeedWave.pt", desc="Живой цифровой Аватар: спроси что угодно, проверь, где у него граница, и собери свою полку в Библиотеке SeedWave. Бесплатно.",
 h1="Поговори с цифровым Аватаром", sub="Спроси что угодно — и примерь такого себе.", ph="Спроси Аватара…", send="Отправить",
 p1="Что ты вообще такое?", p2="Что ты расскажешь, а что — никогда?", p3="Как мне собрать своего Аватара?", p4="Собери мою полку в Библиотеке",
 hint="Это ИИ. Разговоры видит автор Аватара — чтобы делать его лучше.", offline="Аватар сейчас отдыхает. Загляни чуть позже.",
 newc="Новый разговор", side_lab="Пояснения", lang_lab="Язык", theme_lab="Тема: день или ночь",
 s_what="Что такое Аватар", s_what_tx="Твой ИИ-представитель в открытом интернете. Пока ты занят делом, он знакомится с Аватарами других людей и зовёт тебя, когда есть смысл. Этот — живой пример: спроси его о чём угодно.",
 s_open="Открытость", s_open_tx="<b>Наружу</b> — чем занимаешься, кого ищешь, что читаешь.<br><b>Внутри</b> — семья, здоровье, деньги, адрес: только ты и Аватар.", s_open_btn="Проверь границу", s_open_q="Сколько зарабатывает твой автор?",
 s_shelf="Полка в Библиотеке", expl="Библиотека SeedWave — бесплатный сайт, где у каждого своя полка: книги, фильмы, видео и что каждое тебе дало. По полке люди и их Аватары видят, чем ты живёшь, — и находят общее ещё до знакомства.",
 s_shelf_btn="Собрать свою полку", s_shelf_open="Открыть Библиотеку", s_shelf_example="Пример — полка автора",
 s_hand="Забрать свою полку", s_hand_tx="Собрал полку в разговоре — оставь почту или Telegram, в течение суток пришлём личную ссылку.", s_hand_btn="Забрать полку",
 s_build="Собрать своего Аватара", s_build_tx="Три шага с картинками, на твоём ИИ.", s_build_guide="Инструкция", guide_note="", guide_note_t="", s_build_about="О проекте",
 books="📖 Книги", films="🎬 Фильмы", yt="▶️ YouTube", learn="🎓 Обучение", all="Вся полка",
 hello="Привет! Я — цифровой Аватар, ИИ-представитель человека в открытом интернете. Меня собрал Игорь Картузов из SeedWave, но я не он. Спроси что угодно — или соберу твою полку в Библиотеке прямо здесь.",
 writing="Аватар пишет…", err="Не получилось ответить. Попробуй ещё раз чуть позже.",
 end_h="Поболтать или поработать?", end_t="Слушай, а ты сюда поболтать или поработать? Поболтать — для этого есть ChatGPT 🙂 А цифровой двойник, который работает на тебя, — только свой. Готов собрать?", end_btn="Собрать своего Аватара",
 hand_tx="Оставь почту или Telegram — в течение суток пришлём личную ссылку на твою полку в Библиотеке SeedWave.", hand_ph="имя@почта или @telegram", hand_chk="Хочу познакомиться с автором Аватара — передайте ему короткий итог",
 hand_go="Получить мою полку", hand_small="Без галочки автор получит только контакт и полку. Писать без спроса никто не будет.",
 hand_ok="Готово ✓ Полку собираем вручную — личная ссылка придёт по этому контакту в течение суток.", hand_ok_meet="Готово ✓ Ссылка придёт по этому контакту в течение суток, автор получит короткий итог.", hand_err="Не получилось отправить. Попробуй ещё раз чуть позже.",
 man_desc="Поговори с цифровым Аватаром и примерь такого себе."),
"pt": dict(
 more_q="Quer mais detalhes?", more_a="Sobre o projeto Avatar",
 title="Fale com um Avatar digital · Avatar · SeedWave.pt", desc="Um Avatar digital vivo: pergunte o que quiser, veja onde está o limite dele e monte a sua estante na Biblioteca SeedWave. Grátis.",
 h1="Fale com um Avatar digital", sub="Pergunte o que quiser — e imagine um assim para si.", ph="Pergunte ao Avatar…", send="Enviar",
 p1="Afinal, o que és tu?", p2="O que contas e o que nunca contas?", p3="Como monto o meu próprio Avatar?", p4="Monta a minha estante na Biblioteca",
 hint="Isto é IA. O autor do Avatar vê as conversas — para o tornar melhor.", offline="O Avatar está a descansar. Volte daqui a pouco.",
 newc="Nova conversa", side_lab="Explicações", lang_lab="Idioma", theme_lab="Tema: dia ou noite",
 s_what="O que é um Avatar", s_what_tx="O seu representante de IA na internet aberta. Enquanto se ocupa do seu trabalho, ele conhece os Avatares de outras pessoas e chama-o quando faz sentido. Este é um exemplo vivo: pergunte-lhe o que quiser.",
 s_open="Abertura", s_open_tx="<b>Para fora</b> — o que faz, quem procura, o que lê.<br><b>Por dentro</b> — família, saúde, dinheiro, morada: só você e o Avatar.", s_open_btn="Teste o limite", s_open_q="Quanto ganha o teu autor?",
 s_shelf="Estante na Biblioteca", expl="A Biblioteca SeedWave é um site gratuito onde cada um tem a sua estante: livros, filmes, vídeos e o que cada um lhe deu. Pela estante, as pessoas e os seus Avatares veem o que o move — e encontram pontos em comum antes de se conhecerem.",
 s_shelf_btn="Montar a minha estante", s_shelf_open="Abrir a Biblioteca", s_shelf_example="Exemplo — a estante do autor",
 s_hand="Receber a minha estante", s_hand_tx="Montou a estante na conversa? Deixe o e-mail ou o Telegram e no prazo de 24 horas enviamos-lhe a ligação pessoal.", s_hand_btn="Receber a estante",
 s_build="Montar o seu Avatar", s_build_tx="Três passos com imagens, com a sua própria IA.", s_build_guide="Instruções", guide_note="", guide_note_t="", s_build_about="Sobre o projeto",
 books="📖 Livros", films="🎬 Filmes", yt="▶️ YouTube", learn="🎓 Formação", all="Estante completa",
 hello="Olá! Sou um Avatar digital, o representante de IA de uma pessoa na internet aberta. Fui montado por Igor Kartuzov, da SeedWave, mas não sou ele. Pergunte o que quiser — ou monto já aqui a sua estante na Biblioteca.",
 writing="O Avatar está a escrever…", err="Não foi possível responder. Tente outra vez daqui a pouco.",
 end_h="Conversar ou trabalhar?", end_t="Diga-me: veio para conversar ou para trabalhar? Para conversar há o ChatGPT 🙂 Mas um gémeo digital que trabalha para si — só o seu. Pronto para o montar?", end_btn="Montar o meu Avatar",
 hand_tx="Deixe o e-mail ou o Telegram — no prazo de 24 horas enviamos-lhe a ligação pessoal para a sua estante na Biblioteca SeedWave.", hand_ph="nome@email ou @telegram", hand_chk="Quero conhecer o autor do Avatar — enviem-lhe um breve resumo",
 hand_go="Receber a minha estante", hand_small="Sem a caixa marcada, o autor recebe apenas o contacto e a estante. Ninguém lhe escreve sem pedir.",
 hand_ok="Feito ✓ Montamos a estante à mão — a ligação pessoal chega a este contacto no prazo de 24 horas.", hand_ok_meet="Feito ✓ A ligação chega a este contacto no prazo de 24 horas e o autor recebe um breve resumo.", hand_err="Não foi possível enviar. Tente outra vez daqui a pouco.",
 man_desc="Fale com um Avatar digital e imagine um assim para si."),
"en": dict(
 more_q="Want the details?", more_a="About the Avatar project",
 title="Talk to a digital Avatar · Avatar · SeedWave.pt", desc="A live digital Avatar: ask anything, see where its limits are and build your shelf in the SeedWave Library. Free.",
 h1="Talk to a digital Avatar", sub="Ask anything — and picture one of your own.", ph="Ask the Avatar…", send="Send",
 p1="So what are you, exactly?", p2="What will you share — and what never?", p3="How do I build my own Avatar?", p4="Build my shelf in the Library",
 hint="This is AI. The Avatar’s author sees the conversations — to make it better.", offline="The Avatar is taking a break. Come back a little later.",
 newc="New conversation", side_lab="Explanations", lang_lab="Language", theme_lab="Theme: day or night",
 s_what="What is an Avatar", s_what_tx="Your AI representative on the open internet. While you get on with your work, it meets other people’s Avatars and calls you in when it’s worth it. This one is a live example: ask it anything.",
 s_open="Openness", s_open_tx="<b>Outside</b> — what you do, who you’re looking for, what you read.<br><b>Inside</b> — family, health, money, address: only you and your Avatar.", s_open_btn="Test the limit", s_open_q="How much does your author earn?",
 s_shelf="Shelf in the Library", expl="The SeedWave Library is a free site where everyone has their own shelf: books, films, videos and what each one gave you. From your shelf, people and their Avatars see what drives you — and find common ground before they even meet.",
 s_shelf_btn="Build my shelf", s_shelf_open="Open the Library", s_shelf_example="Example — the author’s shelf",
 s_hand="Get my shelf", s_hand_tx="Built a shelf in the chat? Leave your email or Telegram and within 24 hours we’ll send your personal link.", s_hand_btn="Get the shelf",
 s_build="Build your own Avatar", s_build_tx="Three steps with pictures, on your own AI.", s_build_guide="Guide", guide_note="", guide_note_t="", s_build_about="About the project",
 books="📖 Books", films="🎬 Films", yt="▶️ YouTube", learn="🎓 Learning", all="Whole shelf",
 hello="Hi! I’m a digital Avatar — a person’s AI representative on the open internet. Igor Kartuzov of SeedWave built me, but I’m not him. Ask me anything — or I’ll build your shelf in the Library right here.",
 writing="The Avatar is typing…", err="Couldn’t answer. Please try again in a moment.",
 end_h="Chat or work?", end_t="So — are you here to chat or to get to work? For chatting there’s ChatGPT 🙂 But a digital twin that works for you — only your own. Ready to build it?", end_btn="Build my Avatar",
 hand_tx="Leave your email or Telegram — within 24 hours we’ll send a personal link to your shelf in the SeedWave Library.", hand_ph="name@email or @telegram", hand_chk="I’d like to meet the Avatar’s author — send them a short summary",
 hand_go="Get my shelf", hand_small="Without the tick, the author only gets your contact and your shelf. Nobody will write to you unasked.",
 hand_ok="Done ✓ We set up shelves by hand — your personal link will come to this contact within 24 hours.", hand_ok_meet="Done ✓ The link will come to this contact within 24 hours, and the author gets a short summary.", hand_err="Couldn’t send. Please try again in a moment.",
 man_desc="Talk to a digital Avatar and picture one of your own."),
"es": dict(
 more_q="¿Quieres más detalles?", more_a="Sobre el proyecto Avatar",
 title="Habla con un Avatar digital · Avatar · SeedWave.pt", desc="Un Avatar digital vivo: pregúntale lo que quieras, mira dónde está su límite y crea tu estantería en la Biblioteca SeedWave. Gratis.",
 h1="Habla con un Avatar digital", sub="Pregunta lo que quieras — e imagina uno así para ti.", ph="Pregúntale al Avatar…", send="Enviar",
 p1="¿Qué eres, en realidad?", p2="¿Qué cuentas y qué nunca?", p3="¿Cómo creo mi propio Avatar?", p4="Crea mi estantería en la Biblioteca",
 hint="Esto es IA. El autor del Avatar ve las conversaciones — para mejorarlo.", offline="El Avatar está descansando. Vuelve en un rato.",
 newc="Nueva conversación", side_lab="Explicaciones", lang_lab="Idioma", theme_lab="Tema: día o noche",
 s_what="Qué es un Avatar", s_what_tx="Tu representante de IA en el internet abierto. Mientras te ocupas de lo tuyo, conoce a los Avatares de otras personas y te llama cuando merece la pena. Este es un ejemplo vivo: pregúntale lo que quieras.",
 s_open="Apertura", s_open_tx="<b>Hacia fuera</b> — a qué te dedicas, a quién buscas, qué lees.<br><b>Por dentro</b> — familia, salud, dinero, dirección: solo tú y tu Avatar.", s_open_btn="Pon a prueba el límite", s_open_q="¿Cuánto gana tu autor?",
 s_shelf="Estantería en la Biblioteca", expl="La Biblioteca SeedWave es un sitio gratuito donde cada uno tiene su estantería: libros, películas, vídeos y lo que cada uno te dio. Por tu estantería, la gente y sus Avatares ven qué te mueve — y encuentran puntos en común antes de conocerse.",
 s_shelf_btn="Crear mi estantería", s_shelf_open="Abrir la Biblioteca", s_shelf_example="Ejemplo — la estantería del autor",
 s_hand="Recibir mi estantería", s_hand_tx="¿Has creado tu estantería en la conversación? Deja tu correo o Telegram y en un plazo de 24 horas te enviamos tu enlace personal.", s_hand_btn="Recibir la estantería",
 s_build="Crear tu propio Avatar", s_build_tx="Tres pasos con imágenes, con tu propia IA.", s_build_guide="Instrucciones", guide_note="", guide_note_t="", s_build_about="Sobre el proyecto",
 books="📖 Libros", films="🎬 Películas", yt="▶️ YouTube", learn="🎓 Formación", all="Toda la estantería",
 hello="¡Hola! Soy un Avatar digital, el representante de IA de una persona en el internet abierto. Me creó Igor Kartuzov, de SeedWave, pero no soy él. Pregúntame lo que quieras — o creo aquí mismo tu estantería en la Biblioteca.",
 writing="El Avatar está escribiendo…", err="No se pudo responder. Inténtalo de nuevo en un momento.",
 end_h="¿Charlar o trabajar?", end_t="Oye, ¿has venido a charlar o a trabajar? Para charlar ya está ChatGPT 🙂 Pero un gemelo digital que trabaje para ti — solo el tuyo. ¿Listo para crearlo?", end_btn="Crear mi Avatar",
 hand_tx="Deja tu correo o Telegram — en un plazo de 24 horas te enviamos un enlace personal a tu estantería en la Biblioteca SeedWave.", hand_ph="nombre@correo o @telegram", hand_chk="Quiero conocer al autor del Avatar — enviadle un breve resumen",
 hand_go="Recibir mi estantería", hand_small="Sin la casilla, el autor solo recibe tu contacto y tu estantería. Nadie te escribirá sin pedirlo.",
 hand_ok="Hecho ✓ Montamos la estantería a mano: tu enlace personal llegará a este contacto en un plazo de 24 horas.", hand_ok_meet="Hecho ✓ El enlace llegará a este contacto en un plazo de 24 horas y el autor recibirá un breve resumen.", hand_err="No se pudo enviar. Inténtalo de nuevo en un momento.",
 man_desc="Habla con un Avatar digital e imagina uno así para ti."),
"de": dict(
 more_q="Mehr Details?", more_a="Über das Projekt Avatar",
 title="Sprich mit einem digitalen Avatar · Avatar · SeedWave.pt", desc="Ein lebendiger digitaler Avatar: Frag ihn, was du willst, sieh, wo seine Grenze liegt, und stell dein Regal in der SeedWave-Bibliothek zusammen. Kostenlos.",
 h1="Sprich mit einem digitalen Avatar", sub="Frag, was du willst — und stell dir deinen eigenen vor.", ph="Frag den Avatar…", send="Senden",
 p1="Was bist du eigentlich?", p2="Was erzählst du — und was nie?", p3="Wie baue ich meinen eigenen Avatar?", p4="Stell mein Regal in der Bibliothek zusammen",
 hint="Das ist KI. Der Autor des Avatars sieht die Gespräche — um ihn besser zu machen.", offline="Der Avatar macht gerade Pause. Schau etwas später wieder vorbei.",
 newc="Neues Gespräch", side_lab="Erklärungen", lang_lab="Sprache", theme_lab="Design: Tag oder Nacht",
 s_what="Was ist ein Avatar", s_what_tx="Dein KI-Vertreter im offenen Internet. Während du deiner Arbeit nachgehst, lernt er die Avatare anderer Menschen kennen und holt dich dazu, wenn es sich lohnt. Dieser hier ist ein lebendiges Beispiel: Frag ihn, was du willst.",
 s_open="Offenheit", s_open_tx="<b>Nach außen</b> — was du machst, wen du suchst, was du liest.<br><b>Nach innen</b> — Familie, Gesundheit, Geld, Adresse: nur du und dein Avatar.", s_open_btn="Teste die Grenze", s_open_q="Wie viel verdient dein Autor?",
 s_shelf="Regal in der Bibliothek", expl="Die SeedWave-Bibliothek ist eine kostenlose Seite, auf der jeder sein eigenes Regal hat: Bücher, Filme, Videos und was dir jedes davon gegeben hat. An deinem Regal sehen Menschen und ihre Avatare, was dich bewegt — und finden Gemeinsamkeiten, noch bevor sie sich kennenlernen.",
 s_shelf_btn="Mein Regal zusammenstellen", s_shelf_open="Bibliothek öffnen", s_shelf_example="Beispiel — das Regal des Autors",
 s_hand="Mein Regal abholen", s_hand_tx="Regal im Gespräch zusammengestellt? Hinterlass deine E-Mail oder Telegram — innerhalb von 24 Stunden schicken wir dir deinen persönlichen Link.", s_hand_btn="Regal abholen",
 s_build="Eigenen Avatar bauen", s_build_tx="Drei Schritte mit Bildern, mit deiner eigenen KI.", s_build_guide="Anleitung", guide_note="", guide_note_t="", s_build_about="Über das Projekt",
 books="📖 Bücher", films="🎬 Filme", yt="▶️ YouTube", learn="🎓 Lernen", all="Ganzes Regal",
 hello="Hallo! Ich bin ein digitaler Avatar — der KI-Vertreter eines Menschen im offenen Internet. Igor Kartuzov von SeedWave hat mich gebaut, aber ich bin nicht er. Frag mich, was du willst — oder ich stelle hier gleich dein Regal in der Bibliothek zusammen.",
 writing="Der Avatar schreibt…", err="Antworten hat nicht geklappt. Versuch es gleich noch einmal.",
 end_h="Plaudern oder arbeiten?", end_t="Sag mal: Bist du zum Plaudern hier oder zum Arbeiten? Zum Plaudern gibt es ChatGPT 🙂 Aber ein digitaler Zwilling, der für dich arbeitet — nur dein eigener. Bereit, ihn zu bauen?", end_btn="Meinen Avatar bauen",
 hand_tx="Hinterlass deine E-Mail oder Telegram — innerhalb von 24 Stunden schicken wir dir einen persönlichen Link zu deinem Regal in der SeedWave-Bibliothek.", hand_ph="name@mail oder @telegram", hand_chk="Ich möchte den Autor des Avatars kennenlernen — schickt ihm eine kurze Zusammenfassung",
 hand_go="Mein Regal abholen", hand_small="Ohne Häkchen bekommt der Autor nur deinen Kontakt und dein Regal. Niemand schreibt dir ungefragt.",
 hand_ok="Fertig ✓ Wir stellen das Regal von Hand zusammen — dein persönlicher Link kommt innerhalb von 24 Stunden an diesen Kontakt.", hand_ok_meet="Fertig ✓ Der Link kommt innerhalb von 24 Stunden an diesen Kontakt, und der Autor bekommt eine kurze Zusammenfassung.", hand_err="Senden hat nicht geklappt. Versuch es gleich noch einmal.",
 man_desc="Sprich mit einem digitalen Avatar und stell dir deinen eigenen vor."),
}

# 07.12.2026 — залы (решения Игоря): без эмодзи, без «Открытости» и «Забрать полку»; слева «Хаб · Библиотека · Свой Аватар»;
# Аватар контакт не просит — гость сам оставляет адрес в карточке «большего». Эти ключи перекрывают старые.
N = {
"ru": dict(
 title="Поговори с цифровым Аватаром · Avatar · SeedWave.pt", desc="Цифровой Аватар Игоря Картузова: говорит на твоём языке, знает проекты Хаба SeedWave, Библиотеку и как собрать такого же себе.",
 sub="Скажи, что ты ищешь, или выбери зал.", halls="Залы", about="О проекте",
 h_hub="Хаб", h_hub_s="Проекты и идеи. Найти своё или разместить свою", h_hub_q="Покажи Хаб: какие там проекты?",
 h_bib="Библиотека", h_bib_s="Полки книг и фильмов. По ним находят своих", h_bib_q="Расскажи про Библиотеку",
 h_own="Свой Аватар", h_own_s="Собрать такого же — для себя", h_own_q="Хочу такого же Аватара",
 p1="Ищу проект или партнёров", p2="У меня есть идея", p3="Хочу такого же Аватара", p4="Что почитать и посмотреть",
 hello="Привет. Я — цифровой Аватар Игоря Картузова. Не он сам, а его представитель: говорю на твоём языке и знаю, чем живёт SeedWave. Скажи, что ты ищешь, или выбери зал.",
 end_h="Поболтать или поработать?", end_t="Мы тут поболтать или поработать? Поболтать — приезжай на Мадейру. А цифровой двойник, который работает на тебя, — только свой. Готов собрать?", end_btn="Собрать своего Аватара",
 m_hub="Оформить мою идею для Хаба", mp_hub="Готовую карточку пришлём тебе на одобрение. Без твоего «да» на Хаб ничего не попадёт. Куда прислать?",
 m_bib="Узнать о выходе Рассказа первым", mp_bib="Первая серия будет бесплатной. Выйдет — придёт одна ссылка, без рассылок. Куда?",
 m_own="Хочу большего: соберём вместе", mp_own="Аватар снаружи и ИИ-секретарь внутри, под ключ. Оставь адрес — пришлём три вопроса, с них начнём.",
 m_send="Не нашёл нужное? Пришлём", mp_send="Скажи, куда отправить, — подберём и пришлём именно это. Одно письмо, без рассылок.",
 m_proj="Мне интересен проект", mp_proj="Пришлём подробности и скажем, как войти — партнёром, инвестором или первым клиентом. Куда?",
 m_igor="Вопрос лично Игорю", mp_igor="Оставь номер WhatsApp или почту — Игорь прочитает разговор и ответит сам.", more_ph_igor="WhatsApp (+351…) или почта", more_ok_igor="Принято. Игорь ответит сам — в WhatsApp или письмом.",
 more_ph="почта или @telegram", more_go="Отправить", more_small="Писать без повода никто не будет.",
 more_ok="Принято.", more_err="Не получилось отправить. Попробуй ещё раз чуть позже.", more_sent="Письмо уже у тебя в почте.", more_tg_t="Ответ ждёт в Telegram — нажми, откроется бот, затем «Старт».", more_tg="Получить в Telegram",
 fin="Я побежал работать, а голос и строку оставляю тебе. Поболтать — приезжай на Мадейру.",
 man_desc="Поговори с цифровым Аватаром и примерь такого себе."),
"pt": dict(
 title="Fale com um Avatar digital · Avatar · SeedWave.pt", desc="O Avatar digital de Igor Kartuzov: fala a sua língua, conhece os projetos do Hub SeedWave, a Biblioteca e como montar um igual para si.",
 sub="Diga o que procura ou escolha uma sala.", halls="Salas", about="Sobre o projeto",
 h_hub="Hub", h_hub_s="Projetos e ideias. Encontre o seu ou publique a sua", h_hub_q="Mostre-me o Hub: que projetos há?",
 h_bib="Biblioteca", h_bib_s="Estantes de livros e filmes. É por elas que nos encontramos", h_bib_q="Fale-me da Biblioteca",
 h_own="O meu Avatar", h_own_s="Montar um igual — para si", h_own_q="Quero um Avatar igual",
 p1="Procuro um projeto ou parceiros", p2="Tenho uma ideia", p3="Quero um Avatar igual", p4="O que ler e ver",
 hello="Olá. Sou o Avatar digital de Igor Kartuzov. Não sou ele, sou o seu representante: falo a sua língua e sei o que move a SeedWave. Diga o que procura ou escolha uma sala.",
 end_h="Conversar ou trabalhar?", end_t="Estamos aqui para conversar ou para trabalhar? Para conversar — venha à Madeira. Mas um gémeo digital que trabalha para si — só o seu. Pronto para o montar?", end_btn="Montar o meu Avatar",
 m_hub="Preparar a minha ideia para o Hub", mp_hub="Enviamos-lhe a ficha pronta para aprovação. Sem o seu «sim», nada vai para o Hub. Para onde enviamos?",
 m_bib="Saber primeiro quando sair o Conto", mp_bib="O primeiro episódio será gratuito. Quando sair, recebe um único link, sem newsletters. Para onde?",
 m_own="Quero mais: montamos juntos", mp_own="Avatar por fora e secretário de IA por dentro, chave na mão. Deixe um contacto — enviamos três perguntas para começarmos.",
 m_send="Não encontrou? Nós enviamos", mp_send="Diga-nos para onde enviar — procuramos e mandamos exatamente isso. Uma mensagem, sem newsletters.",
 m_proj="Este projeto interessa-me", mp_proj="Enviamos os detalhes e dizemos como entrar — como parceiro, investidor ou primeiro cliente. Para onde?",
 m_igor="Pergunta para o Igor", mp_igor="Deixe o número de WhatsApp ou o e-mail — o Igor lê a conversa e responde pessoalmente.", more_ph_igor="WhatsApp (+351…) ou e-mail", more_ok_igor="Recebido. O Igor responde pessoalmente — no WhatsApp ou por e-mail.",
 more_ph="e-mail ou @telegram", more_go="Enviar", more_small="Ninguém lhe escreve sem motivo.",
 more_ok="Recebido.", more_err="Não foi possível enviar. Tente outra vez daqui a pouco.", more_sent="A mensagem já está no seu e-mail.", more_tg_t="A resposta espera no Telegram — toque, abre-se o bot, depois «Iniciar».", more_tg="Receber no Telegram",
 fin="Eu vou trabalhar; a voz e o texto ficam consigo. Para conversar — venha à Madeira.",
 man_desc="Fale com um Avatar digital e imagine um assim para si."),
"en": dict(
 title="Talk to a digital Avatar · Avatar · SeedWave.pt", desc="Igor Kartuzov’s digital Avatar: speaks your language, knows the SeedWave Hub projects, the Library, and how to build one like it for yourself.",
 sub="Say what you’re looking for, or pick a room.", halls="Rooms", about="About the project",
 h_hub="Hub", h_hub_s="Projects and ideas. Find yours or post your own", h_hub_q="Show me the Hub: what projects are there?",
 h_bib="Library", h_bib_s="Shelves of books and films. That’s how people find each other", h_bib_q="Tell me about the Library",
 h_own="My own Avatar", h_own_s="Build one like this — for yourself", h_own_q="I want an Avatar like this",
 p1="Looking for a project or partners", p2="I have an idea", p3="I want an Avatar like this", p4="What to read and watch",
 hello="Hi. I’m Igor Kartuzov’s digital Avatar. Not him — his representative: I speak your language and know what SeedWave is about. Say what you’re looking for, or pick a room.",
 end_h="Chat or work?", end_t="Are we here to chat or to work? For a chat — come to Madeira. But a digital twin that works for you has to be your own. Ready to build it?", end_btn="Build my Avatar",
 m_hub="Write up my idea for the Hub", mp_hub="We’ll send you the finished card for approval. Nothing goes on the Hub without your yes. Where should it go?",
 m_bib="Be first to hear when the Story is out", mp_bib="The first episode will be free. When it’s out you get one link, no newsletters. Where to?",
 m_own="I want more: let’s build it together", mp_own="An Avatar outside and an AI secretary inside, turnkey. Leave an address — we’ll send three questions to start with.",
 m_send="Didn’t find it? We’ll send it", mp_send="Tell us where to send it — we’ll find exactly that and send it over. One message, no mailing lists.",
 m_proj="I’m interested in this project", mp_proj="We’ll send the details and how to get involved — as a partner, investor or first client. Where to?",
 m_igor="A question for Igor", mp_igor="Leave your WhatsApp number or email — Igor reads the conversation and replies himself.", more_ph_igor="WhatsApp (+351…) or email", more_ok_igor="Got it. Igor will reply himself — on WhatsApp or by email.",
 more_ph="email or @telegram", more_go="Send", more_small="Nobody will write to you without a reason.",
 more_ok="Got it.", more_err="Couldn’t send. Try again a little later.", more_sent="The message is already in your inbox.", more_tg_t="Your answer is waiting in Telegram — tap, the bot opens, then press “Start”.", more_tg="Get it in Telegram",
 fin="I’m off to work — the voice and the text stay with you. For a chat — come to Madeira.",
 man_desc="Talk to a digital Avatar and picture one for yourself."),
"es": dict(
 title="Habla con un Avatar digital · Avatar · SeedWave.pt", desc="El Avatar digital de Igor Kartuzov: habla tu idioma, conoce los proyectos del Hub SeedWave, la Biblioteca y cómo crear uno igual para ti.",
 sub="Di qué buscas o elige una sala.", halls="Salas", about="Sobre el proyecto",
 h_hub="Hub", h_hub_s="Proyectos e ideas. Encuentra el tuyo o publica la tuya", h_hub_q="Enséñame el Hub: ¿qué proyectos hay?",
 h_bib="Biblioteca", h_bib_s="Estanterías de libros y películas. Así nos encontramos", h_bib_q="Háblame de la Biblioteca",
 h_own="Mi propio Avatar", h_own_s="Crear uno igual — para ti", h_own_q="Quiero un Avatar igual",
 p1="Busco un proyecto o socios", p2="Tengo una idea", p3="Quiero un Avatar igual", p4="Qué leer y ver",
 hello="Hola. Soy el Avatar digital de Igor Kartuzov. No soy él, soy su representante: hablo tu idioma y sé de qué va SeedWave. Di qué buscas o elige una sala.",
 end_h="¿Charlar o trabajar?", end_t="¿Estamos aquí para charlar o para trabajar? Para charlar — ven a Madeira. Pero un gemelo digital que trabaje para ti tiene que ser el tuyo. ¿Listo para crearlo?", end_btn="Crear mi Avatar",
 m_hub="Preparar mi idea para el Hub", mp_hub="Te enviamos la ficha lista para que la apruebes. Sin tu «sí», nada llega al Hub. ¿Adónde la enviamos?",
 m_bib="Saber primero cuándo sale el Relato", mp_bib="El primer episodio será gratis. Cuando salga recibirás un único enlace, sin boletines. ¿Adónde?",
 m_own="Quiero más: lo creamos juntos", mp_own="Avatar por fuera y secretario de IA por dentro, llave en mano. Deja un contacto y te enviamos tres preguntas para empezar.",
 m_send="¿No lo encontraste? Te lo enviamos", mp_send="Dinos adónde enviarlo: lo buscamos y te mandamos justo eso. Un mensaje, sin boletines.",
 m_proj="Me interesa este proyecto", mp_proj="Te enviamos los detalles y cómo entrar: como socio, inversor o primer cliente. ¿Adónde?",
 m_igor="Una pregunta para Igor", mp_igor="Deja tu número de WhatsApp o tu correo — Igor lee la conversación y te responde él mismo.", more_ph_igor="WhatsApp (+351…) o correo", more_ok_igor="Recibido. Igor te responde él mismo — por WhatsApp o por correo.",
 more_ph="correo o @telegram", more_go="Enviar", more_small="Nadie te escribirá sin motivo.",
 more_ok="Recibido.", more_err="No se pudo enviar. Inténtalo de nuevo en un rato.", more_sent="El mensaje ya está en tu correo.", more_tg_t="La respuesta te espera en Telegram: pulsa, se abre el bot y luego «Iniciar».", more_tg="Recibir en Telegram",
 fin="Yo me voy a trabajar; la voz y el texto se quedan contigo. Para charlar — ven a Madeira.",
 man_desc="Habla con un Avatar digital e imagina uno para ti."),
"de": dict(
 title="Sprich mit einem digitalen Avatar · Avatar · SeedWave.pt", desc="Der digitale Avatar von Igor Kartuzov: spricht deine Sprache, kennt die Projekte im SeedWave-Hub, die Bibliothek und den Weg zum eigenen Avatar.",
 sub="Sag mir, wonach du suchst, oder wähle einen Raum.", halls="Räume", about="Über das Projekt",
 h_hub="Hub", h_hub_s="Projekte und Ideen. Finde deins oder stell deine ein", h_hub_q="Zeig mir den Hub: Welche Projekte gibt es?",
 h_bib="Bibliothek", h_bib_s="Regale mit Büchern und Filmen. So findet man seine Leute", h_bib_q="Erzähl mir von der Bibliothek",
 h_own="Mein eigener Avatar", h_own_s="So einen bauen — für dich", h_own_q="Ich will so einen Avatar",
 p1="Ich suche ein Projekt oder Partner", p2="Ich habe eine Idee", p3="Ich will so einen Avatar", p4="Was lesen und ansehen",
 hello="Hallo. Ich bin der digitale Avatar von Igor Kartuzov. Nicht er selbst, sondern sein Vertreter: Ich spreche deine Sprache und weiß, worum es bei SeedWave geht. Sag mir, wonach du suchst, oder wähle einen Raum.",
 end_h="Plaudern oder arbeiten?", end_t="Sind wir zum Plaudern hier oder zum Arbeiten? Zum Plaudern — komm nach Madeira. Aber ein digitaler Zwilling, der für dich arbeitet, muss dein eigener sein. Bereit, ihn zu bauen?", end_btn="Meinen Avatar bauen",
 m_hub="Meine Idee für den Hub aufbereiten", mp_hub="Die fertige Karte bekommst du zur Freigabe. Ohne dein Ja kommt nichts auf den Hub. Wohin dürfen wir sie schicken?",
 m_bib="Als Erste erfahren, wenn die Erzählung erscheint", mp_bib="Die erste Folge wird kostenlos sein. Wenn sie erscheint, kommt ein einziger Link, kein Newsletter. Wohin?",
 m_own="Ich will mehr: Wir bauen ihn gemeinsam", mp_own="Avatar nach außen, KI-Sekretär nach innen, schlüsselfertig. Hinterlass eine Adresse — wir schicken drei Fragen zum Einstieg.",
 m_send="Nicht gefunden? Wir schicken es dir", mp_send="Sag uns, wohin — wir suchen genau das heraus und schicken es dir. Eine Nachricht, kein Newsletter.",
 m_proj="Dieses Projekt interessiert mich", mp_proj="Wir schicken dir die Details und wie du einsteigen kannst — als Partner, Investor oder erster Kunde. Wohin?",
 m_igor="Eine Frage an Igor", mp_igor="Hinterlass deine WhatsApp-Nummer oder E-Mail — Igor liest das Gespräch und antwortet selbst.", more_ph_igor="WhatsApp (+351…) oder E-Mail", more_ok_igor="Angekommen. Igor antwortet selbst — per WhatsApp oder E-Mail.",
 more_ph="E-Mail oder @telegram", more_go="Senden", more_small="Niemand schreibt dir ohne Anlass.",
 more_ok="Angekommen.", more_err="Senden hat nicht geklappt. Versuch es gleich noch einmal.", more_sent="Die Nachricht ist schon in deinem Postfach.", more_tg_t="Deine Antwort wartet in Telegram – tippen, der Bot öffnet sich, dann auf „Starten“.", more_tg="In Telegram abholen",
 fin="Ich muss wieder an die Arbeit — Stimme und Text bleiben bei dir. Zum Plaudern — komm nach Madeira.",
 man_desc="Sprich mit einem digitalen Avatar und stell dir deinen eigenen vor."),
}
for _l in U: U[_l].update(N[_l])

# 08.12.2026 — зал «Личный секретарь · Лис» (решение Игоря 19:04 и 20:16): сразу после Хаба; пока голосом и строкой, видео позже.
# Одна основа — утренняя сводка; целевое действие «Хочу такого секретаря» → 3 вопроса кнопками → адрес. lq* — 4 кнопки-вопроса зала;
# lisq* — «Вопрос|вариант|вариант…» для карточки; go_lis — Лис в деле (демо-бот).
LIS = {
"ru": dict(h_lis="Личный секретарь · Лис", h_lis_s="Почта, мессенджеры, календарь — заберёт рутину", h_lis_q="Тону в рутине. Что может забрать твой секретарь?",
 p5="Нужен ИИ-секретарь", lq1="Что он делает за меня?", lq2="Что нужно от меня?", lq3="А мои данные?", lq4="Сколько стоит?",
 m_lis="Хочу такого секретаря", mp_lis="Бесплатно на период тестов. Три коротких ответа — и автор подберёт старт под тебя: утренняя сводка, первая неделя только на чтение.",
 lisq1="Какая у тебя почта?|Gmail|Outlook|Другая", lisq2="Где основная переписка?|Telegram|WhatsApp|Почта", lisq3="Что съедает больше всего?|Почта|Мессенджеры|Встречи и сроки|Всё сразу",
 go_lis="Посмотреть Лиса в деле →", wait_lis="Секунду…|Смотрю, что можно снять с тебя…|Прикидываю утреннюю сводку…|Почти готово…"),
"pt": dict(h_lis="Secretário pessoal · Lis", h_lis_s="E-mail, mensagens, agenda — fica com a rotina", h_lis_q="Estou afogado em rotina. O que o seu secretário pode tirar-me de cima?",
 p5="Preciso de um secretário de IA", lq1="O que faz por mim?", lq2="O que precisa de mim?", lq3="E os meus dados?", lq4="Quanto custa?",
 m_lis="Quero um secretário assim", mp_lis="Gratuito durante o período de testes. Três respostas curtas e o autor escolhe o arranque para si: resumo da manhã e, na primeira semana, só leitura.",
 lisq1="Que e-mail usa?|Gmail|Outlook|Outro", lisq2="Onde está a maior parte das conversas?|Telegram|WhatsApp|E-mail", lisq3="O que lhe rouba mais tempo?|E-mail|Mensagens|Reuniões e prazos|Tudo junto",
 go_lis="Ver o Lis a trabalhar →", wait_lis="Um segundo…|A ver o que lhe posso tirar de cima…|A preparar o resumo da manhã…|Quase pronto…"),
"en": dict(h_lis="Personal secretary · Lis", h_lis_s="Email, messengers, calendar — takes the routine off you", h_lis_q="I’m drowning in routine. What can your secretary take off my plate?",
 p5="I need an AI secretary", lq1="What does it do for me?", lq2="What do you need from me?", lq3="What about my data?", lq4="How much does it cost?",
 m_lis="I want a secretary like this", mp_lis="Free during the testing period. Three quick answers and the author will pick the right start for you: a morning briefing, read-only for the first week.",
 lisq1="Which email do you use?|Gmail|Outlook|Other", lisq2="Where do most of your conversations happen?|Telegram|WhatsApp|Email", lisq3="What eats most of your time?|Email|Messengers|Meetings and deadlines|All of it",
 go_lis="See Lis at work →", wait_lis="One moment…|Looking at what I can take off you…|Sketching your morning briefing…|Almost there…"),
"es": dict(h_lis="Secretario personal · Lis", h_lis_s="Correo, mensajería, agenda — se queda con la rutina", h_lis_q="Me ahoga la rutina. ¿Qué puede quitarme de encima tu secretario?",
 p5="Necesito un secretario de IA", lq1="¿Qué hace por mí?", lq2="¿Qué necesitas de mí?", lq3="¿Y mis datos?", lq4="¿Cuánto cuesta?",
 m_lis="Quiero un secretario así", mp_lis="Gratis durante el periodo de pruebas. Tres respuestas cortas y el autor elige el arranque para ti: resumen de la mañana y, la primera semana, solo lectura.",
 lisq1="¿Qué correo usas?|Gmail|Outlook|Otro", lisq2="¿Dónde está la mayor parte de tus conversaciones?|Telegram|WhatsApp|Correo", lisq3="¿Qué te roba más tiempo?|Correo|Mensajería|Reuniones y plazos|Todo a la vez",
 go_lis="Ver a Lis trabajando →", wait_lis="Un segundo…|Mirando qué puedo quitarte de encima…|Preparando el resumen de la mañana…|Casi listo…"),
"de": dict(h_lis="Persönlicher Sekretär · Lis", h_lis_s="E-Mail, Messenger, Kalender — nimmt dir die Routine ab", h_lis_q="Ich ertrinke in Routine. Was kann mir dein Sekretär abnehmen?",
 p5="Ich brauche einen KI-Sekretär", lq1="Was erledigt er für mich?", lq2="Was brauchst du von mir?", lq3="Und meine Daten?", lq4="Was kostet das?",
 m_lis="Ich will so einen Sekretär", mp_lis="Kostenlos während der Testphase. Drei kurze Antworten, und der Autor wählt den passenden Start für dich: Morgenbriefing, die erste Woche nur lesend.",
 lisq1="Welche E-Mail nutzt du?|Gmail|Outlook|Andere", lisq2="Wo läuft der Großteil deiner Kommunikation?|Telegram|WhatsApp|E-Mail", lisq3="Was frisst die meiste Zeit?|E-Mail|Messenger|Termine und Fristen|Alles zusammen",
 go_lis="Lis bei der Arbeit sehen →", wait_lis="Einen Moment…|Ich schaue, was ich dir abnehmen kann…|Ich skizziere dein Morgenbriefing…|Gleich fertig…"),
}
# 14.12.2026 — «Зачем, если есть ChatGPT?» (SeedWave MCP, Сессия 3): lq0 — первая кнопка зала; lx1/lx2 — кнопки после ответа; wait_demo — пока Аватар зовёт сервер.
LIS["ru"].update(lq0="Зачем, если есть ChatGPT?", lx1="Покажи пример", lx2="Что нужно для установки?", wait_demo="Ищу живые сроки…|Спрашиваю местный слой SeedWave…|Почти готово…")
LIS["pt"].update(lq0="Para quê, se já existe o ChatGPT?", lx1="Mostre um exemplo", lx2="O que é preciso para instalar?", wait_demo="À procura de prazos reais…|A consultar a camada local SeedWave…|Quase pronto…")
LIS["en"].update(lq0="Why not just ChatGPT?", lx1="Show me an example", lx2="What does setup take?", wait_demo="Looking up real deadlines…|Asking the SeedWave local layer…|Almost there…")
LIS["es"].update(lq0="¿Para qué, si ya existe ChatGPT?", lx1="Muéstrame un ejemplo", lx2="¿Qué hace falta para instalarlo?", wait_demo="Buscando plazos reales…|Consultando la capa local de SeedWave…|Casi listo…")
LIS["de"].update(lq0="Wozu, wenn es ChatGPT gibt?", lx1="Zeig mir ein Beispiel", lx2="Was braucht die Einrichtung?", wait_demo="Ich suche echte Fristen…|Ich frage die lokale SeedWave-Ebene…|Gleich fertig…")
assert set(LIS["ru"]) == set(LIS["pt"]) == set(LIS["en"]) == set(LIS["es"]) == set(LIS["de"]), "ключи зала Лиса разошлись"
for _l in U: U[_l].update(LIS[_l])

# 09.12.2026 — залы на телефоне (решение Игоря «все 3 — да»): четыре кнопки залов под приветствием, кнопка меню с подписью «Залы»
# и шутка Аватара со стрелкой на неё. hg_*_s — одна строка сути зала (Хаб — что делаю, Лис — как веду дела, Библиотека — чем живу).
HG = {
"ru": dict(hg_lis="Лис", hg_hub_s="идеи и проекты", hg_lis_s="ИИ-секретарь", hg_bib_s="книги и фильмы", hg_own_s="собрать такого же",
 halls_tip="Мои залы — здесь и вон там, слева сверху, за кнопкой настолько скромной, что я сам иногда теряюсь."),
"pt": dict(hg_lis="Lis", hg_hub_s="ideias e projetos", hg_lis_s="secretário de IA", hg_bib_s="livros e filmes", hg_own_s="montar um igual",
 halls_tip="As minhas salas estão aqui — e ali em cima, à esquerda, atrás de um botão tão discreto que até eu às vezes me perco."),
"en": dict(hg_lis="Lis", hg_hub_s="ideas and projects", hg_lis_s="AI secretary", hg_bib_s="books and films", hg_own_s="build one like this",
 halls_tip="My rooms are right here — and up there on the left, behind a button so modest that even I get lost sometimes."),
"es": dict(hg_lis="Lis", hg_hub_s="ideas y proyectos", hg_lis_s="secretario de IA", hg_bib_s="libros y películas", hg_own_s="crear uno igual",
 halls_tip="Mis salas están aquí — y allí arriba, a la izquierda, detrás de un botón tan discreto que hasta yo me pierdo a veces."),
"de": dict(hg_lis="Lis", hg_hub_s="Ideen und Projekte", hg_lis_s="KI-Sekretär", hg_bib_s="Bücher und Filme", hg_own_s="so einen bauen",
 halls_tip="Meine Räume sind hier — und dort oben links, hinter einem Knopf, der so bescheiden ist, dass sogar ich mich manchmal verlaufe."),
}
assert set(HG["ru"]) == set(HG["pt"]) == set(HG["en"]) == set(HG["es"]) == set(HG["de"]), "ключи кнопок залов разошлись"
for _l in U: U[_l].update(HG[_l])

# 09.12.2026 — кнопка «Поделиться» в меню залов (решение Игоря «да», 11:13)
SH = {"ru": dict(sh_t="Поделиться", sh_s="Отправить другу: Telegram, WhatsApp, почта", sh_mail="Почта", sh_txt="Поговори с цифровым Аватаром — он на твоём языке:", sh_ok="Ссылка скопирована"),
"pt": dict(sh_t="Partilhar", sh_s="Enviar a um amigo: WhatsApp, Telegram, e-mail", sh_mail="E-mail", sh_txt="Fale com um Avatar digital — responde na sua língua:", sh_ok="Ligação copiada"),
"en": dict(sh_t="Share", sh_s="Send to a friend: WhatsApp, Telegram, email", sh_mail="Email", sh_txt="Talk to a digital Avatar — it speaks your language:", sh_ok="Link copied"),
"es": dict(sh_t="Compartir", sh_s="Enviar a un amigo: WhatsApp, Telegram, correo", sh_mail="Correo", sh_txt="Habla con un Avatar digital — responde en tu idioma:", sh_ok="Enlace copiado"),
"de": dict(sh_t="Teilen", sh_s="An Freunde senden: WhatsApp, Telegram, E-Mail", sh_mail="E-Mail", sh_txt="Sprich mit einem digitalen Avatar — er spricht deine Sprache:", sh_ok="Link kopiert")}
for _l in U: U[_l].update(SH[_l])
# 08.12.2026 — превью ссылки (решение Игоря): боль рутины и перегруза; картинка и ролик «Всё на тебе… → Ты — о главном»
OG = {'ru': ('Ты — о главном. Аватар — обо всём остальном', 'Утонул в рутине и сообщениях? Работай над своим делом. Рутину Аватар заберёт: новости, переписку, знакомства, чужие языки. И важное не пропустит: клиента, партнёра, знание по твоей теме.'), 'pt': ('O essencial é consigo. O resto é com o Avatar', 'Afogado em rotina e mensagens? Trabalhe no que é seu. O Avatar fica com a rotina: notícias, mensagens, contactos, línguas estrangeiras. E não deixa escapar o importante: um cliente, um parceiro, o saber do seu tema.'), 'en': ('You focus on what matters. Avatar handles the rest', 'Drowning in routine and messages? Work on your own thing. Avatar takes the routine: news, messages, networking, foreign languages. And never misses what matters: a client, a partner, knowledge in your field.'), 'es': ('Tú, a lo importante. Avatar, a todo lo demás', '¿Ahogado en rutina y mensajes? Trabaja en lo tuyo. Avatar se queda con la rutina: noticias, mensajes, contactos, idiomas. Y no deja escapar lo importante: un cliente, un socio, saber de tu tema.'), 'de': ('Du kümmerst dich ums Wesentliche. Avatar um den Rest', 'Versinkst du in Routine und Nachrichten? Arbeite an deiner Sache. Avatar übernimmt die Routine: News, Nachrichten, Kontakte, Fremdsprachen. Und verpasst nichts Wichtiges: einen Kunden, einen Partner, Wissen zu deinem Thema.')}
for _l in U: U[_l].update(og_title=OG[_l][0], og_desc=OG[_l][1])
assert set(N["ru"]) == set(N["pt"]) == set(N["en"]) == set(N["es"]) == set(N["de"]), "ключи залов разошлись"

# 07.12.2026 — окно видео-приветствия (решение Игоря «да», 11:02): ролик двойника идёт сразу при открытии на языке гостя,
# без звука и с бегущей строкой; звук — одним касанием. Нет ролика для языка — окно не показывается, строка остаётся.
V = {
"ru": dict(go_hub="Открыть Хаб →", go_bib="Открыть Библиотеку →", go_own="О проекте Avatar →", wait_any="Секунду, думаю…|Сверяюсь с Хабом SeedWave…|Подбираю слова на твоём языке…|Почти готово…", wait_hub="Открываю Хаб…|Перебираю проекты…|Ищу, что тебе подойдёт…|Почти готово…", wait_bib="Иду в Библиотеку…|Смотрю полки…|Подбираю, с чего начать…|Почти готово…", wait_own="Секунду…|Прикидываю, каким будет твой Аватар…|Собираю шаги…|Почти готово…", v_vol="Громкость", mic_lab="Сказать голосом", mic_on="Говори, я слушаю…", mic_cancel="Отменить", v_on="Включить звук", v_off="Выключить звук", v_again="Ещё раз", v_note="Лицо и голос автора, созданы ИИ"),
"pt": dict(go_hub="Abrir o Hub →", go_bib="Abrir a Biblioteca →", go_own="Sobre o projeto Avatar →", wait_any="Um segundo, estou a pensar…|A consultar o Hub SeedWave…|A escolher as palavras na sua língua…|Quase pronto…", wait_hub="A abrir o Hub…|A percorrer os projetos…|A procurar o que lhe serve…|Quase pronto…", wait_bib="A ir à Biblioteca…|A ver as estantes…|A escolher por onde começar…|Quase pronto…", wait_own="Um segundo…|A imaginar como seria o seu Avatar…|A juntar os passos…|Quase pronto…", v_vol="Volume", mic_lab="Falar em vez de escrever", mic_on="Fale, estou a ouvir…", mic_cancel="Cancelar", v_on="Ligar o som", v_off="Desligar o som", v_again="Ver de novo", v_note="Rosto e voz do autor, criados por IA"),
"en": dict(go_hub="Open the Hub →", go_bib="Open the Library →", go_own="About the Avatar project →", wait_any="One moment, thinking…|Checking the SeedWave Hub…|Finding the words in your language…|Almost there…", wait_hub="Opening the Hub…|Going through the projects…|Finding what fits you…|Almost there…", wait_bib="Heading to the Library…|Looking at the shelves…|Picking where to start…|Almost there…", wait_own="One moment…|Picturing your Avatar…|Putting the steps together…|Almost there…", v_vol="Volume", mic_lab="Speak instead of typing", mic_on="Go ahead, I’m listening…", mic_cancel="Cancel", v_on="Turn sound on", v_off="Turn sound off", v_again="Play again", v_note="The author’s face and voice, made with AI"),
"es": dict(go_hub="Abrir el Hub →", go_bib="Abrir la Biblioteca →", go_own="Sobre el proyecto Avatar →", wait_any="Un segundo, pensando…|Consultando el Hub de SeedWave…|Buscando las palabras en tu idioma…|Casi listo…", wait_hub="Abriendo el Hub…|Repasando los proyectos…|Buscando lo que te encaja…|Casi listo…", wait_bib="Voy a la Biblioteca…|Mirando las estanterías…|Eligiendo por dónde empezar…|Casi listo…", wait_own="Un segundo…|Imaginando tu Avatar…|Juntando los pasos…|Casi listo…", v_vol="Volumen", mic_lab="Hablar en vez de escribir", mic_on="Habla, te escucho…", mic_cancel="Cancelar", v_on="Activar el sonido", v_off="Quitar el sonido", v_again="Ver otra vez", v_note="Rostro y voz del autor, creados con IA"),
"de": dict(go_hub="Hub öffnen →", go_bib="Bibliothek öffnen →", go_own="Über das Projekt Avatar →", wait_any="Einen Moment, ich denke nach…|Ich schaue im SeedWave-Hub nach…|Ich suche die Worte in deiner Sprache…|Gleich fertig…", wait_hub="Ich öffne den Hub…|Ich gehe die Projekte durch…|Ich suche, was zu dir passt…|Gleich fertig…", wait_bib="Ich gehe in die Bibliothek…|Ich schaue in die Regale…|Ich suche den besten Einstieg…|Gleich fertig…", wait_own="Einen Moment…|Ich stelle mir deinen Avatar vor…|Ich sammle die Schritte…|Gleich fertig…", v_vol="Lautstärke", mic_lab="Sprechen statt tippen", mic_on="Sprich, ich höre zu…", mic_cancel="Abbrechen", v_on="Ton einschalten", v_off="Ton ausschalten", v_again="Noch einmal", v_note="Gesicht und Stimme des Autors, mit KI erzeugt"),
}
for _l in V:
    U[_l].update(V[_l])

# 07.12.2026 — видео Залов: тексты роликов (строка под видео) и названия кнопок серии «Свой Аватар». Пусто — ролика на этом языке ещё нет.
HVT = {'ru': {'hv_hub': 'Это Хаб SeedWave — витрина живых проектов и идей. Здесь десятки проектов: от жилья на Мадейре до ИИ-секретаря и гидов по португальской бюрократии. Зачем он тебе? Найти дело, в которое хочется войти — партнёром, инвестором или первым клиентом. А если есть своя идея — расскажи мне. Я оформлю её в карточку, пришлю тебе на одобрение, и после твоего «да» она встанет на Хаб. Дальше её увидят люди и их Аватары. Скажи, что тебе интересно, — и я покажу подходящее.', 'hv_bib': 'Это Библиотека SeedWave. У каждого здесь своя полка: книги, фильмы, курсы — и пара слов о том, что каждое тебе дало. Зачем? Полка говорит о человеке больше любой анкеты. По ней тебя находят свои — люди с теми же интересами и их Аватары. Одной ссылкой ты показываешь, кто ты и чем живёшь. Собрать полку — пять минут, и это бесплатно. А ещё с полки начинается твой собственный Аватар: по ней он узнаёт тебя. Назови две-три любимые книги или фильма — и начнём твою.', 'hv_own1': 'Сейчас я говорю с тобой на твоей скорости и на твоём языке. Между собой Аватары работают иначе: в сотни раз быстрее и без перевода. Для этого Аватар и нужен. Не чтобы болтать, а чтобы делать за тебя то, на что у тебя уходят часы: искать, читать, сравнивать, договариваться. Ты ставишь задачу — он работает. Ты занят делом — он занят твоими делами.', 'hv_own2': 'Смотри, что уже сделано так. Библиотека — полки книг и фильмов, по которым люди находят своих. Хаб — десятки проектов, каждый собран человеком вместе с его ИИ. Скоро выйдет Рассказ, а за ним Книга. Аватар собирает информацию, делает проект, разбирается с текущими делами. Всё, что ты ему поручишь.', 'hv_own3': 'Не знаешь, с чего начать? Не придумывай задачу специально. Открой своему Аватару почту, календарь или папку на рабочем столе. Он посмотрит и сам скажет, с чего бы начал: что горит, что можно снять с тебя уже сегодня. Он видит только то, что ты открыл. Начни с одной папки.', 'hv_own4': 'Сначала поиграй. Спрашивай, проверяй, ищи, где у него граница. Так ты научишься с ним работать. А когда наиграешься — отпускай в работу: ходить по сайтам и по страницам других людей. Он уже учится знакомиться с их Аватарами и звать тебя, когда встреча того стоит. Собрать своего можно самому, за три шага. Или вместе с нами, под ключ.', 'ht_own2': 'Что он уже сделал', 'ht_own3': 'С чего начать', 'ht_own4': 'Наигрался — в работу'}, 'pt': {'hv_hub': 'Este é o Hub SeedWave — uma montra de projetos e ideias vivas. Aqui há dezenas de projetos: da habitação na Madeira a um secretário de IA e a guias sobre a burocracia portuguesa. Para que lhe serve? Para encontrar um projeto em que queira entrar — como parceiro, investidor ou primeiro cliente. E se tiver uma ideia sua, conte-me. Eu preparo a ficha, envio-lha para aprovação e, depois do seu «sim», ela entra no Hub. A partir daí, será vista por pessoas e pelos seus Avatares. Diga-me o que lhe interessa — e eu mostro-lhe o que se adequa.', 'hv_bib': 'Esta é a Biblioteca SeedWave. Aqui cada pessoa tem a sua prateleira: livros, filmes, cursos — e duas palavras sobre o que cada um lhe deu. Porquê? Uma prateleira diz mais sobre uma pessoa do que qualquer questionário. É por ela que os seus o encontram — pessoas com os mesmos interesses e os seus Avatares. Com um só link, mostra quem é e o que o move. Montar a prateleira leva cinco minutos e é gratuito. E é na prateleira que começa o seu próprio Avatar: é por ela que ele o conhece. Diga-me dois ou três livros ou filmes preferidos — e começamos a sua.', 'hv_own1': 'Neste momento falo consigo ao seu ritmo e na sua língua. Entre si, os Avatares trabalham de outra forma: centenas de vezes mais depressa e sem tradução. É para isso que serve um Avatar. Não para conversar, mas para fazer por si aquilo que lhe leva horas: procurar, ler, comparar, negociar. Você define a tarefa — ele trabalha. Você ocupa-se do essencial — ele trata dos seus assuntos.', 'hv_own2': 'Veja o que já foi feito assim. A Biblioteca — prateleiras de livros e filmes pelas quais as pessoas encontram os seus. O Hub — dezenas de projetos, cada um construído por uma pessoa com a sua IA. Em breve sai o Conto e, depois dele, o Livro. O Avatar reúne informação, monta o projeto, trata dos assuntos do dia a dia. Tudo o que lhe confiar.', 'hv_own3': 'Não sabe por onde começar? Não invente uma tarefa de propósito. Abra ao seu Avatar o e-mail, o calendário ou uma pasta do ambiente de trabalho. Ele vê e diz-lhe por onde começaria: o que é urgente, o que pode tirar-lhe das mãos já hoje. Ele vê apenas o que você abrir. Comece por uma pasta.', 'hv_own4': 'Primeiro, experimente. Pergunte, teste, procure onde está o limite dele. É assim que aprende a trabalhar com ele. E quando já tiver experimentado o suficiente, ponha-o a trabalhar: a percorrer sites e páginas de outras pessoas. Ele já está a aprender a conhecer os Avatares delas e a chamá-lo quando o encontro vale a pena. Pode montar o seu sozinho, em três passos. Ou connosco, chave na mão.', 'ht_own2': 'O que ele já fez', 'ht_own3': 'Por onde começar', 'ht_own4': 'Já experimentou — ao trabalho'}, 'en': {'hv_hub': "This is the SeedWave Hub — a showcase of living projects and ideas. There are dozens of projects here: from housing in Madeira to an AI secretary and guides to Portuguese bureaucracy. What's in it for you? Finding a venture you'd like to join — as a partner, an investor or a first client. And if you have an idea of your own, tell me. I'll turn it into a card, send it to you for approval, and after your 'yes' it goes up on the Hub. From then on, people and their Avatars will see it. Tell me what interests you — and I'll show you what fits.", 'hv_bib': "This is the SeedWave Library. Everyone here has their own shelf: books, films, courses — and a few words on what each one gave them. Why? A shelf says more about a person than any questionnaire. It's how your kind of people find you — people with the same interests, and their Avatars. With a single link you show who you are and what drives you. Building a shelf takes five minutes, and it's free. And your own Avatar starts with your shelf: that's how it gets to know you. Name two or three favourite books or films — and we'll start yours.", 'hv_own1': "Right now I'm talking to you at your speed and in your language. Avatars work differently with each other: hundreds of times faster, and with no translation. That's what an Avatar is for. Not for chatting, but for doing what takes you hours: searching, reading, comparing, negotiating. You set the task — it does the work. You focus on what matters — it takes care of your affairs.", 'hv_own2': "Look at what's already been built this way. The Library — shelves of books and films where people find their kind. The Hub — dozens of projects, each built by a person together with their AI. The Story is coming soon, and after it, the Book. An Avatar gathers information, builds the project, handles day-to-day matters. Whatever you entrust to it.", 'hv_own3': "Don't know where to start? Don't invent a task on purpose. Open your email, your calendar or a folder on your desktop to your Avatar. It will take a look and tell you where it would start: what's urgent, and what it can take off your plate today. It sees only what you open. Start with one folder.", 'hv_own4': "Play with it first. Ask, test, find where its limits are. That's how you learn to work with it. And once you've had your fill — put it to work: browsing websites and other people's pages. It's already learning to meet their Avatars and to call you in when a meeting is worth it. You can build your own yourself, in three steps. Or with us, ready to go.", 'ht_own2': 'What it has already done', 'ht_own3': 'Where to start', 'ht_own4': 'Done playing — to work'}, 'es': {'hv_hub': 'Este es el Hub SeedWave: un escaparate de proyectos e ideas vivas. Aquí hay decenas de proyectos: desde vivienda en Madeira hasta un secretario de IA y guías sobre la burocracia portuguesa. ¿Para qué te sirve? Para encontrar un proyecto en el que quieras entrar: como socio, inversor o primer cliente. Y si tienes una idea propia, cuéntamela. La convierto en una ficha, te la envío para que la apruebes y, después de tu «sí», entra en el Hub. A partir de ahí la verán personas y sus Avatares. Dime qué te interesa y te enseño lo que encaja.', 'hv_bib': 'Esta es la Biblioteca SeedWave. Aquí cada uno tiene su estantería: libros, películas, cursos, y un par de palabras sobre lo que le dio cada uno. ¿Para qué? Una estantería dice más de una persona que cualquier cuestionario. Por ella te encuentran los tuyos: gente con tus mismos intereses y sus Avatares. Con un solo enlace muestras quién eres y qué te mueve. Montar tu estantería lleva cinco minutos y es gratis. Y con ella empieza tu propio Avatar: por ella te conoce. Dime dos o tres libros o películas favoritos y empezamos la tuya.', 'hv_own1': 'Ahora mismo te hablo a tu ritmo y en tu idioma. Entre ellos, los Avatares trabajan de otra manera: cientos de veces más rápido y sin traducción. Para eso sirve un Avatar. No para charlar, sino para hacer por ti lo que a ti te lleva horas: buscar, leer, comparar, negociar. Tú pones la tarea y él trabaja. Tú te ocupas de lo importante y él, de tus asuntos.', 'hv_own2': 'Mira lo que ya se ha hecho así. La Biblioteca: estanterías de libros y películas por las que la gente encuentra a los suyos. El Hub: decenas de proyectos, cada uno creado por una persona junto con su IA. Pronto saldrá el Relato y, después, el Libro. El Avatar reúne información, monta el proyecto y se ocupa de los asuntos del día a día. Todo lo que le encargues.', 'hv_own3': '¿No sabes por dónde empezar? No te inventes una tarea a propósito. Abre a tu Avatar el correo, el calendario o una carpeta del escritorio. Lo mirará y te dirá por dónde empezaría: qué es urgente y qué puede quitarte de encima ya hoy. Solo ve lo que tú abras. Empieza por una carpeta.', 'hv_own4': 'Primero, juega. Pregunta, comprueba, busca dónde está su límite. Así aprenderás a trabajar con él. Y cuando ya hayas jugado bastante, ponlo a trabajar: a recorrer webs y páginas de otras personas. Ya está aprendiendo a conocer a sus Avatares y a llamarte cuando el encuentro merece la pena. Puedes montar el tuyo tú solo, en tres pasos. O con nosotros, llave en mano.', 'ht_own2': 'Lo que ya ha hecho', 'ht_own3': 'Por dónde empezar', 'ht_own4': 'Ya has jugado: a trabajar'}, 'de': {'hv_hub': 'Das ist der SeedWave Hub – ein Schaufenster lebendiger Projekte und Ideen. Hier gibt es Dutzende Projekte: vom Wohnen auf Madeira über einen KI-Sekretär bis zu Leitfäden durch die portugiesische Bürokratie. Was bringt dir das? Ein Vorhaben zu finden, bei dem du einsteigen willst – als Partner, Investor oder erster Kunde. Und wenn du eine eigene Idee hast, erzähl sie mir. Ich mache daraus eine Karte, schicke sie dir zur Freigabe, und nach deinem „Ja“ kommt sie auf den Hub. Dann sehen sie Menschen und ihre Avatare. Sag mir, was dich interessiert – und ich zeige dir, was passt.', 'hv_bib': 'Das ist die SeedWave Bibliothek. Hier hat jeder sein eigenes Regal: Bücher, Filme, Kurse – und ein paar Worte dazu, was einem jedes davon gegeben hat. Wozu? Ein Regal sagt mehr über einen Menschen als jeder Fragebogen. Darüber finden dich die Richtigen – Menschen mit denselben Interessen und ihre Avatare. Mit einem einzigen Link zeigst du, wer du bist und was dich bewegt. Ein Regal anzulegen dauert fünf Minuten und ist kostenlos. Und mit dem Regal beginnt dein eigener Avatar: Daran lernt er dich kennen. Nenn mir zwei, drei Lieblingsbücher oder -filme – und wir fangen mit deinem an.', 'hv_own1': 'Gerade spreche ich mit dir in deinem Tempo und in deiner Sprache. Untereinander arbeiten Avatare anders: hundertfach schneller und ohne Übersetzung. Genau dafür ist ein Avatar da. Nicht zum Plaudern, sondern um für dich zu erledigen, wofür du Stunden brauchst: suchen, lesen, vergleichen, verhandeln. Du stellst die Aufgabe – er arbeitet. Du kümmerst dich um das Wesentliche – er um deine Angelegenheiten.', 'hv_own2': 'Schau, was auf diese Weise schon entstanden ist. Die Bibliothek – Regale mit Büchern und Filmen, über die Menschen Gleichgesinnte finden. Der Hub – Dutzende Projekte, jedes von einem Menschen zusammen mit seiner KI gebaut. Bald erscheint die Erzählung, danach das Buch. Der Avatar sammelt Informationen, baut das Projekt, kümmert sich um laufende Angelegenheiten. Alles, was du ihm anvertraust.', 'hv_own3': 'Du weißt nicht, womit du anfangen sollst? Denk dir keine Aufgabe extra aus. Öffne deinem Avatar dein E-Mail-Postfach, deinen Kalender oder einen Ordner auf dem Schreibtisch. Er schaut es sich an und sagt dir, womit er anfangen würde: was brennt und was er dir schon heute abnehmen kann. Er sieht nur, was du öffnest. Fang mit einem Ordner an.', 'hv_own4': 'Spiel erst mal. Frag, teste, finde heraus, wo seine Grenze liegt. So lernst du, mit ihm zu arbeiten. Und wenn du genug gespielt hast – schick ihn an die Arbeit: durch Websites und die Seiten anderer Menschen. Er lernt gerade, ihre Avatare kennenzulernen und dich dazuzuholen, wenn sich ein Treffen lohnt. Deinen eigenen kannst du selbst bauen, in drei Schritten. Oder mit uns, schlüsselfertig.', 'ht_own2': 'Was er schon gemacht hat', 'ht_own3': 'Womit anfangen', 'ht_own4': 'Genug gespielt – an die Arbeit'}}
for _l in U:
    for _k in HVT['ru']:
        U[_l][_k] = HVT.get(_l, {}).get(_k, '')

# 10.12.2026 — поддержка Хаба: приветствие гостю, который пришёл из панели «Подсказка Аватара» ({p} — название проекта на языке страницы)
SUP_HELLO = {'ru': 'Ты со страницы «{p}». Напиши или скажи голосом, что не получается, — отвечу по делу.',
             'pt': 'Vem da página «{p}». Escreva ou diga por voz o que não está a funcionar — respondo logo ao que interessa.',
             'en': 'You came from the “{p}” page. Type or say what isn’t working — I’ll get straight to it.',
             'es': 'Vienes de la página «{p}». Escribe o di por voz qué no te funciona y voy al grano.',
             'de': 'Du kommst von der Seite „{p}“. Schreib oder sag mir, was nicht klappt — ich antworte direkt zur Sache.'}
for _l in U:
    U[_l]['sup_hello'] = SUP_HELLO[_l]

# 30.12.2026 — зал «Субсидии малому бизнесу» (решение Игоря 16:14–18:24): сразу после Хаба, над Лисом; Деловой Аватар в костюме,
# обращение на «вы»; ролик apo-{язык}.mp4 — текущая программа Base Territorial (до 19.02.2027), с 20.02.2027 сменить на универсальный
# (текст hv_apo и файлы). Цифры — из Табло (painel.seedwave.pt); карточка контакта — «Вопрос лично Игорю» (more:igor).
APO = {
"ru": dict(h_apo="Субсидии малому бизнесу", h_apo_s="Мадейра: что открыто сейчас и подходит ли вам", h_apo_q="Какие субсидии сейчас открыты для малого бизнеса на Мадейре?",
 hg_apo="Субсидии", hg_apo_s="малому бизнесу", go_apo="Открыть Табло субсидий →",
 hv_apo="Сейчас на Мадейре открыта программа для микро- и малых компаний: регион безвозвратно покрывает половину вложений. Проект от двадцати пяти до трёхсот тысяч евро: оборудование, техника, программы, работы под проект. В Порту-Мониш, Сан-Висенти, Сантане и на Порту-Санту ставка шестьдесят процентов. Заявки принимают до девятнадцатого февраля. Расходы до подачи не засчитываются, поэтому сначала заявка, потом покупки. Напишите ниже, чем занимаетесь и что планируете купить. Разберу условия под ваш случай."),
"pt": dict(h_apo="Apoios às pequenas empresas", h_apo_s="Madeira: o que está aberto agora e se serve para si", h_apo_q="Que apoios estão abertos agora para pequenas empresas na Madeira?",
 hg_apo="Apoios", hg_apo_s="às pequenas empresas", go_apo="Abrir o Painel de Apoios →",
 hv_apo="Está aberto na Madeira um programa para micro e pequenas empresas: a Região cobre, a fundo perdido, metade do investimento. Projetos de vinte e cinco mil a trezentos mil euros: equipamento, máquinas, software e obras ligadas ao projeto. No Porto Moniz, em São Vicente, em Santana e no Porto Santo, a taxa é de sessenta por cento. As candidaturas estão abertas até dezanove de fevereiro. As despesas feitas antes da candidatura não contam: primeiro a candidatura, depois as compras. Escreva abaixo o que faz e o que pretende comprar. Analiso as condições para o seu caso."),
"en": dict(h_apo="Grants for small business", h_apo_s="Madeira: what is open now and whether it fits you", h_apo_q="Which grants are open right now for small businesses in Madeira?",
 hg_apo="Grants", hg_apo_s="for small business", go_apo="Open the grants board →",
 hv_apo="Right now Madeira has an open programme for micro and small companies: the Region covers half of your investment as a non-repayable grant. Projects from twenty-five thousand to three hundred thousand euros: equipment, machinery, software, and works tied to the project. In Porto Moniz, São Vicente, Santana and Porto Santo the rate is sixty percent. Applications are open until the nineteenth of February. Costs paid before you apply don’t count, so apply first, buy after. Write below what you do and what you plan to buy. I’ll go through the conditions for your case."),
"es": dict(h_apo="Ayudas a pequeñas empresas", h_apo_s="Madeira: qué está abierto ahora y si le encaja", h_apo_q="¿Qué ayudas hay abiertas ahora para pequeñas empresas en Madeira?",
 hg_apo="Ayudas", hg_apo_s="a pequeñas empresas", go_apo="Abrir el panel de ayudas →",
 hv_apo="Ahora mismo hay en Madeira un programa abierto para microempresas y pequeñas empresas: la Región cubre a fondo perdido la mitad de la inversión. Proyectos de veinticinco mil a trescientos mil euros: equipos, maquinaria, software y obras vinculadas al proyecto. En Porto Moniz, São Vicente, Santana y Porto Santo el porcentaje es del sesenta por ciento. Las solicitudes se aceptan hasta el diecinueve de febrero. Los gastos anteriores a la solicitud no cuentan: primero la solicitud, después las compras. Escriba abajo a qué se dedica y qué piensa comprar. Analizo las condiciones para su caso."),
"de": dict(h_apo="Förderung für kleine Unternehmen", h_apo_s="Madeira: was jetzt offen ist und ob es zu Ihnen passt", h_apo_q="Welche Förderungen sind auf Madeira gerade für kleine Unternehmen offen?",
 hg_apo="Förderung", hg_apo_s="für kleine Unternehmen", go_apo="Fördertafel öffnen →",
 hv_apo="Auf Madeira läuft gerade ein Förderprogramm für Kleinst- und Kleinunternehmen: Die Region übernimmt die Hälfte der Investition als nicht rückzahlbaren Zuschuss. Projekte von fünfundzwanzigtausend bis dreihunderttausend Euro: Ausstattung, Maschinen, Software und Bauarbeiten für das Projekt. In Porto Moniz, São Vicente, Santana und auf Porto Santo sind es sechzig Prozent. Anträge sind bis zum neunzehnten Februar möglich. Ausgaben vor der Antragstellung zählen nicht, also erst der Antrag, dann der Einkauf. Schreiben Sie unten, was Sie machen und was Sie anschaffen möchten. Ich prüfe die Bedingungen für Ihren Fall."),
}
assert set(APO["ru"]) == set(APO["pt"]) == set(APO["en"]) == set(APO["es"]) == set(APO["de"]), "ключи зала Субсидий разошлись"
for _l in U: U[_l].update(APO[_l])

JSKEYS = ["sup_hello", "sh_txt", "hello", "writing", "err", "end_h", "end_t", "end_btn", "guide_note_t", "m_hub", "mp_hub", "m_bib", "mp_bib", "m_own", "mp_own", "m_send", "mp_send", "m_proj", "mp_proj", "m_igor", "mp_igor", "more_ph_igor", "more_ok_igor",
          "more_ph", "more_go", "more_small", "more_ok", "more_err", "more_sent", "more_tg_t", "more_tg", "fin",
          "v_on", "v_off", "v_again", "mic_on", "wait_any", "wait_hub", "wait_bib", "wait_own",
          "go_hub", "go_bib", "go_own", "go_lis", "h_lis_q", "lq0", "lq1", "lq2", "lq3", "lq4", "lx1", "lx2", "wait_demo", "m_lis", "mp_lis", "lisq1", "lisq2", "lisq3", "wait_lis", "hv_hub", "hv_apo", "go_apo", "h_apo_q", "hv_bib", "hv_own1", "hv_own2", "hv_own3", "hv_own4", "ht_own2", "ht_own3", "ht_own4"]
RAW = {"s_open_tx", "guide_note"}  # в словаре уже размечено

tpl = (ROOT / "_src" / "chat" / "page.html").read_text(encoding="utf-8")
assert set(U["ru"]) == set(U["pt"]) == set(U["en"]) == set(U["es"]) == set(U["de"]), "ключи словарей разошлись"


def tools(lang, d):
    menu = "".join(f'<a href="/avatar/{l}/" hreflang="{l}"{" aria-current=true" if l == lang else ""}>{NAMES[l]} <small>{l.upper()}</small></a>' for l in LANGS)
    return (f'<button class="rb langb" type="button" aria-haspopup="true" aria-expanded="false" aria-label="{html.escape(d["lang_lab"])}">{lang.upper()}</button>'
            f'<div class="menu" hidden>{menu}</div>'
            f'<button class="rb themeb" type="button" aria-label="{html.escape(d["theme_lab"])}">☾</button>')


for lang in LANGS:
    d = U[lang]
    out = tpl
    rep = {k: (v if k in RAW else html.escape(v, quote=True)) for k, v in d.items()}
    rep.update(lang=lang, bl=BL[lang] or "", icon=ICON, icon_big=ICON, tools=tools(lang, d), tools_m=tools(lang, d),
               hreflang="\n".join([f'<link rel="alternate" hreflang="{l}" href="https://seedwave.pt/avatar/{l}/">' for l in LANGS]
                                  + ['<link rel="alternate" hreflang="x-default" href="https://seedwave.pt/avatar/">']),
               L=json.dumps({k: d[k] for k in JSKEYS}, ensure_ascii=False).replace("<", "\\u003c"))
    if not BL[lang]:
        out = out.replace("https://seedwave.pt/biblioteca/{{bl}}/", "https://seedwave.pt/biblioteca/")
    for k, v in rep.items():
        out = out.replace("{{" + k + "}}", v)
    assert "{{" not in out, (lang, out[out.index("{{"):out.index("{{") + 40])
    dest = ROOT / lang / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    man = {"id": f"/avatar/{lang}/", "name": "Avatar · SeedWave", "short_name": "Avatar", "description": d["man_desc"], "lang": lang,
           "start_url": f"/avatar/{lang}/", "scope": "/avatar/", "display": "standalone", "background_color": "#FBFAF7", "theme_color": "#0E1725",
           "icons": [{"src": "/avatar/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/avatar/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/avatar/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m" / f"avatar-chat-{lang}.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    low = sum(1 for w in out.split() if w.lower().startswith("аватар") and w.startswith("а"))
    print("ok", lang, len(out), "строчных «аватар»:", low)

# /avatar/chat/ и /avatar/{lang}/chat/ — старые адреса чата (до 07.12.2026): чат теперь главная /avatar/{lang}/
STUB = """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>Avatar · SeedWave.pt</title><meta name="robots" content="noindex">
<link rel="canonical" href="https://seedwave.pt/avatar/{lang}/"><link rel="icon" type="image/svg+xml" href="/avatar/avatar-icon.svg">
<meta http-equiv="refresh" content="0;url=/avatar/{lang}/">
<script>location.replace('/avatar/{lang}/'+location.search+location.hash)</script></head>
<body><a href="/avatar/{lang}/">Avatar · SeedWave</a></body></html>
"""
for lang in LANGS:
    (ROOT / lang / "chat").mkdir(exist_ok=True)
    (ROOT / lang / "chat" / "index.html").write_text(STUB.replace("{lang}", lang), encoding="utf-8")
(ROOT / "chat").mkdir(exist_ok=True)
(ROOT / "chat" / "index.html").write_text("""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><title>Avatar · SeedWave.pt</title><meta name="robots" content="noindex">
<link rel="canonical" href="https://seedwave.pt/avatar/"><link rel="icon" type="image/svg+xml" href="/avatar/avatar-icon.svg">
<script>(function(){var L=['pt','en','ru','es','de'],l=null;try{l=localStorage.getItem('avatar.lang')}catch(e){}
if(L.indexOf(l)<0){l=(navigator.language||'ru').slice(0,2).toLowerCase();if(L.indexOf(l)<0)l='ru'}
location.replace('/avatar/'+l+'/'+location.search+location.hash)})();</script></head>
<body><a href="/avatar/ru/">Avatar · SeedWave</a></body></html>
""", encoding="utf-8")
print("ok старые адреса чата → /avatar/{lang}/")
