#!/usr/bin/env python3
"""seedwave.pt/futuro — фирменный хук Игоря (оформление «Рассвет + разговор с Аватаром», решение Игоря 29.12.2026, 15:24): ролик с островом → три клика (идея → Аватар → Хаб) (решение Игоря 29.12.2026).
Шаг 1 из трёх; шаг 2 «Лестница» и шаг 3 «Ведёт Аватар» — в Досье Аватара. Сделано из ideia/_src/build.py.
Запуск из корня репозитория: python3 futuro/_src/build.py
Сменить ролик: заменить futuro-{язык}.mp4 и poster-{язык}.jpg, поднять V."""
import html, json, pathlib
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parents[1]; REPO = R.parent; V = "20261229c"
L = ["pt", "en", "ru", "es", "de"]; LOC = dict(pt="pt_PT", en="en_GB", ru="ru_RU", es="es_ES", de="de_DE")
VID = dict(pt="pt", en="en", ru="ru", es="es", de="de")
B = "https://seedwave.pt/futuro/"; url = lambda l: B if l == "pt" else f"{B}{l}/"
come = lambda l: "https://seedwave.pt/comeco/" + ("" if l == "pt" else l + "/")
pain = lambda l: "https://painel.seedwave.pt/" + ("" if l == "pt" else l + "/")
estante = lambda l: "https://seedwave.pt/biblioteca/igor/" + ("" if l == "pt" else l + "/")
T = {
"pt": dict(t="Viver muito. Pensar com clareza.", d="Um filme de 16 segundos: a Madeira, cérebro saudável, um Avatar ao lado e a ligação entre o cérebro e a IA sem gadgets.", h="Viver muito. Pensar com clareza.", q="Começamos na Madeira.",
  lead="O Igor Kartuzov escreve e constrói um futuro em que a IA acelera o pensamento humano. Começou pela Madeira e por si próprio. Três passos para ver como.", hint="Três passos. Comece pelo primeiro.",
  a=("A ideia: dez vezes mais cérebro", "Primeiro um cérebro saudável, depois a ligação à IA. Com um comentário do Claude. 2 minutos."), b=("Falar com o Avatar do Igor", "A cópia digital já trabalha: responde logo, na sua língua."), c=("O que já está construído", "Hub SeedWave: guias e serviços para quem vive e trabalha na ilha."),
  ph="Onde estamos", p1=("Funciona", "o Avatar, a Biblioteca, o Hub com guias, serviços e o Painel de apoios."), p2=("Em construção", "a cópia digital de uma pessoa, verificada por ela própria; os Contos e o Livro sobre o futuro da ilha."), p3=("Horizonte", "a ligação entre o cérebro e a IA sem cirurgia e sem gadgets; um dia, a continuação da pessoa na sua cópia digital. É um horizonte, não uma promessa."),
  ih="Vê aqui o seu lugar?", ip="Escreva. Responde o Avatar (IA); o Igor entra na conversa quando é preciso.", iw="Olá! Vi a página sobre neurotecnologia na Madeira. Gostava de falar sobre: ",
  snd="Com som", sh="Reencaminhar", sht="Viver muito. Pensar com clareza. Começamos na Madeira.", cp="Link copiado", ai="Animação criada com IA."),
"en": dict(t="Live long. Think clearly.", d="A 16-second film: Madeira, a healthy brain, an Avatar by your side and a link between brain and AI with no gadgets.", h="Live long. Think clearly.", q="We start in Madeira.",
  lead="Igor Kartuzov writes and builds a future where AI speeds up human thought. He started with Madeira and with himself. Three steps to see how.", hint="Three steps. Start with the first.",
  a=("The idea: ten times more brain", "A healthy brain first, then the link to AI. With a comment by Claude. 2 minutes."), b=("Talk to Igor’s Avatar", "The digital copy is already at work: it answers right away, in your language."), c=("What is already built", "SeedWave Hub: guides and services for people who live and work on the island."),
  ph="Where we are", p1=("Working", "the Avatar, the Library, the Hub with guides, services and the grants board."), p2=("Being built", "a digital copy of a person, checked by that person; the Stories and the Book about the island’s future."), p3=("Horizon", "a link between brain and AI with no surgery and no gadgets; one day, a person continuing in their digital copy. It is a horizon, not a promise."),
  ih="See your place here?", ip="Write to us. The Avatar (AI) answers; Igor joins the conversation when needed.", iw="Hello! I saw the page about neurotech in Madeira. I would like to discuss: ",
  snd="Sound on", sh="Forward", sht="Live long. Think clearly. We start in Madeira.", cp="Link copied", ai="Animation made with AI."),
"ru": dict(t="Жить долго. Мыслить ясно.", d="Ролик на 16 секунд: Мадейра, здоровый мозг, Аватар рядом и связь мозга с ИИ без гаджетов.", h="Жить долго. Мыслить ясно.", q="Начинаем с Мадейры.",
  lead="Игорь Картузов пишет и строит будущее, в котором ИИ ускоряет мысль человека. Начал с Мадейры и с себя. Три шага, чтобы увидеть, как.", hint="Три шага. Начните с первого.",
  a=("Идея: в десять раз больше мозга", "Сначала здоровый мозг, потом связь с ИИ. С комментарием Claude. 2 минуты."), b=("Поговорить с Аватаром Игоря", "Цифровая копия уже в работе: отвечает сразу, на вашем языке."), c=("Что уже построено", "Хаб SeedWave: гиды и сервисы для тех, кто живёт и работает на острове."),
  ph="Где мы сейчас", p1=("Работает", "Аватар, Библиотека, Хаб с гидами, сервисами и Табло субсидий."), p2=("Строим", "цифровую копию человека, которую он сам проверил; Рассказы и Книгу о будущем острова."), p3=("Горизонт", "связь мозга и ИИ без операции и без гаджетов; однажды — продолжение человека в его цифровой копии. Это горизонт, а не обещание."),
  ih="Видите здесь своё место?", ip="Напишите. Отвечает Аватар (ИИ); Игорь подключается к разговору, когда нужно.", iw="Здравствуйте! Посмотрел страницу о нейротехе на Мадейре. Хочу обсудить: ",
  snd="Со звуком", sh="Переслать", sht="Жить долго. Мыслить ясно. Начинаем с Мадейры.", cp="Ссылка скопирована", ai="Анимация создана с ИИ."),
"es": dict(t="Vivir mucho. Pensar con claridad.", d="Un vídeo de 16 segundos: Madeira, cerebro sano, un Avatar a tu lado y la conexión entre el cerebro y la IA sin gadgets.", h="Vivir mucho. Pensar con claridad.", q="Empezamos en Madeira.",
  lead="Igor Kartuzov escribe y construye un futuro en el que la IA acelera el pensamiento humano. Empezó por Madeira y por sí mismo. Tres pasos para ver cómo.", hint="Tres pasos. Empieza por el primero.",
  a=("La idea: diez veces más cerebro", "Primero un cerebro sano, después la conexión con la IA. Con un comentario de Claude. 2 minutos."), b=("Hablar con el Avatar de Igor", "La copia digital ya trabaja: responde al momento, en tu idioma."), c=("Lo que ya está construido", "Hub SeedWave: guías y servicios para quien vive y trabaja en la isla."),
  ph="Dónde estamos", p1=("Funciona", "el Avatar, la Biblioteca, el Hub con guías, servicios y el Panel de ayudas."), p2=("En construcción", "la copia digital de una persona, verificada por ella misma; los Relatos y el Libro sobre el futuro de la isla."), p3=("Horizonte", "la conexión entre el cerebro y la IA sin cirugía y sin gadgets; algún día, la continuación de la persona en su copia digital. Es un horizonte, no una promesa."),
  ih="¿Ves aquí tu lugar?", ip="Escríbenos. Responde el Avatar (IA); Igor entra en la conversación cuando hace falta.", iw="¡Hola! He visto la página sobre neurotecnología en Madeira. Me gustaría hablar de: ",
  snd="Con sonido", sh="Reenviar", sht="Vivir mucho. Pensar con claridad. Empezamos en Madeira.", cp="Enlace copiado", ai="Animación creada con IA."),
"de": dict(t="Lange leben. Klar denken.", d="Ein Film von 16 Sekunden: Madeira, ein gesundes Gehirn, ein Avatar an der Seite und die Verbindung von Gehirn und KI ohne Gadgets.", h="Lange leben. Klar denken.", q="Wir beginnen auf Madeira.",
  lead="Igor Kartuzov schreibt und baut an einer Zukunft, in der KI das menschliche Denken beschleunigt. Begonnen hat er mit Madeira und mit sich selbst. Drei Schritte zeigen, wie.", hint="Drei Schritte. Beginnen Sie mit dem ersten.",
  a=("Die Idee: zehnmal mehr Gehirn", "Zuerst ein gesundes Gehirn, dann die Verbindung zur KI. Mit einem Kommentar von Claude. 2 Minuten."), b=("Mit Igors Avatar sprechen", "Die digitale Kopie arbeitet schon: Sie antwortet sofort, in Ihrer Sprache."), c=("Was schon gebaut ist", "SeedWave Hub: Guides und Services für alle, die auf der Insel leben und arbeiten."),
  ph="Wo wir stehen", p1=("Läuft", "der Avatar, die Bibliothek, der Hub mit Guides, Services und der Fördertafel."), p2=("Im Bau", "die digitale Kopie eines Menschen, von ihm selbst geprüft; die Erzählungen und das Buch über die Zukunft der Insel."), p3=("Horizont", "die Verbindung von Gehirn und KI ohne Operation und ohne Gadgets; eines Tages das Weiterleben eines Menschen in seiner digitalen Kopie. Das ist ein Horizont, kein Versprechen."),
  ih="Sehen Sie hier Ihren Platz?", ip="Schreiben Sie uns. Es antwortet der Avatar (KI); Igor kommt ins Gespräch, wenn es nötig ist.", iw="Hallo! Ich habe die Seite über Neurotech auf Madeira gesehen. Ich möchte sprechen über: ",
  snd="Mit Ton", sh="Weiterleiten", sht="Lange leben. Klar denken. Wir beginnen auf Madeira.", cp="Link kopiert", ai="Animation mit KI erstellt."),
}
N = {
"pt": dict(lead2="Construímos um futuro em que a IA acelera o pensamento humano.", w="Ver o filme", ws="16 segundos, com som", s=("A ideia", "Conversa com o Avatar", "O que já está construído"), nav="Três passos",
  ah="Pergunte ao Avatar", ap="A cópia digital já trabalha. Escolha por onde começar.", al="O Avatar responde", ac="Continuar a conversa", an="Responde logo, na sua língua.", ip2="Escreva. Responde o Avatar (IA).", cl="Fechar",
  q=[("Qual é a ideia?", "Primeiro um cérebro saudável, depois a ligação à IA. Dez vezes mais cérebro: a IA acelera o pensamento humano."), ("O que já funciona?", "O Avatar, a Biblioteca, o Hub com guias e serviços e o Painel de apoios."), ("O que estão a construir?", "A cópia digital de uma pessoa, verificada por ela própria. Os Contos e o Livro sobre o futuro da ilha."), ("Qual é o horizonte?", "A ligação entre o cérebro e a IA sem cirurgia e sem gadgets. É um horizonte, não uma promessa.")]),
"en": dict(lead2="We are building a future where AI speeds up human thought.", w="Watch the film", ws="16 seconds, with sound", s=("The idea", "Talk to the Avatar", "What is already built"), nav="Three steps",
  ah="Ask the Avatar", ap="The digital copy is already at work. Choose where to start.", al="The Avatar answers", ac="Continue the conversation", an="It answers right away, in your language.", ip2="Write to us. The Avatar (AI) answers.", cl="Close",
  q=[("What is the idea?", "A healthy brain first, then the link to AI. Ten times more brain: AI speeds up human thought."), ("What already works?", "The Avatar, the Library, the Hub with guides and services, and the grants board."), ("What are you building?", "A digital copy of a person, checked by that person. The Stories and the Book about the island’s future."), ("What is the horizon?", "A link between brain and AI with no surgery and no gadgets. It is a horizon, not a promise.")]),
"ru": dict(lead2="Строим будущее, в котором ИИ ускоряет мысль человека.", w="Смотреть ролик", ws="16 секунд, со звуком", s=("Идея", "Разговор с Аватаром", "Что уже построено"), nav="Три шага",
  ah="Спросите Аватара", ap="Цифровая копия уже в работе. Выберите, с чего начать.", al="Аватар отвечает", ac="Продолжить разговор", an="Отвечает сразу, на вашем языке.", ip2="Напишите. Отвечает Аватар (ИИ).", cl="Закрыть",
  q=[("В чём идея?", "Сначала здоровый мозг, потом связь с ИИ. В десять раз больше мозга: ИИ ускоряет мысль человека."), ("Что уже работает?", "Аватар, Библиотека, Хаб с гидами и сервисами и Табло субсидий."), ("Что строите?", "Цифровую копию человека, которую он сам проверил. Рассказы и Книгу о будущем острова."), ("Какой горизонт?", "Связь мозга и ИИ без операции и без гаджетов. Это горизонт, а не обещание.")]),
"es": dict(lead2="Construimos un futuro en el que la IA acelera el pensamiento humano.", w="Ver el vídeo", ws="16 segundos, con sonido", s=("La idea", "Hablar con el Avatar", "Lo que ya está construido"), nav="Tres pasos",
  ah="Pregunta al Avatar", ap="La copia digital ya trabaja. Elige por dónde empezar.", al="El Avatar responde", ac="Seguir la conversación", an="Responde al momento, en tu idioma.", ip2="Escríbenos. Responde el Avatar (IA).", cl="Cerrar",
  q=[("¿Cuál es la idea?", "Primero un cerebro sano, después la conexión con la IA. Diez veces más cerebro: la IA acelera el pensamiento humano."), ("¿Qué funciona ya?", "El Avatar, la Biblioteca, el Hub con guías y servicios y el Panel de ayudas."), ("¿Qué estáis construyendo?", "La copia digital de una persona, verificada por ella misma. Los Relatos y el Libro sobre el futuro de la isla."), ("¿Cuál es el horizonte?", "La conexión entre el cerebro y la IA sin cirugía y sin gadgets. Es un horizonte, no una promesa.")]),
"de": dict(lead2="Wir bauen an einer Zukunft, in der KI das menschliche Denken beschleunigt.", w="Film ansehen", ws="16 Sekunden, mit Ton", s=("Die Idee", "Gespräch mit dem Avatar", "Was schon gebaut ist"), nav="Drei Schritte",
  ah="Fragen Sie den Avatar", ap="Die digitale Kopie arbeitet schon. Wählen Sie, womit Sie beginnen.", al="Der Avatar antwortet", ac="Gespräch fortsetzen", an="Er antwortet sofort, in Ihrer Sprache.", ip2="Schreiben Sie uns. Es antwortet der Avatar (KI).", cl="Schließen",
  q=[("Was ist die Idee?", "Zuerst ein gesundes Gehirn, dann die Verbindung zur KI. Zehnmal mehr Gehirn: KI beschleunigt das menschliche Denken."), ("Was läuft schon?", "Der Avatar, die Bibliothek, der Hub mit Guides und Services und die Fördertafel."), ("Woran bauen Sie?", "An der digitalen Kopie eines Menschen, von ihm selbst geprüft. An den Erzählungen und dem Buch über die Zukunft der Insel."), ("Was ist der Horizont?", "Die Verbindung von Gehirn und KI ohne Operation und ohne Gadgets. Das ist ein Horizont, kein Versprechen.")]),
}
hubu = lambda l: "https://seedwave.pt/hub/?lang=" + l
WA, TG = '351923106494', 'SeedWaveMadeira'
CSS = """:root,.hero{--bg:#06141b;--ink:#eaf2f4;--ink-soft:#a9c2c9;--soft:#c4d6dc;--line:rgba(149,196,202,.16);--line2:rgba(149,196,202,.3);--card:rgba(255,255,255,.04);--accent:#5fe0cf;--on:#06141b;--surface:#0b2230;--glow:#0e3442}
:root{--sand:#f4e3c1;--coral:#ff7a59;--pad:clamp(24px,5.5vw,80px)}
[data-theme=light]{--bg:#eef5f6;--ink:#0c2a33;--ink-soft:#557079;--soft:#3f5a63;--line:rgba(14,90,110,.18);--line2:rgba(14,90,110,.32);--card:rgba(10,45,55,.045);--accent:#0a7389;--on:#fff;--surface:#fff;--glow:#d3e8ec}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:300 17px/1.5 Geologica,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:inherit;text-decoration:none}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.hero{position:relative;overflow:hidden;min-height:max(680px,min(100svh,900px));display:flex;flex-direction:column;padding:28px var(--pad) 48px;background:#071427;color:var(--ink)}
.sc{position:absolute;inset:0;width:100%;height:100%}.mob{display:none}
.top{position:relative;display:flex;align-items:center;justify-content:space-between}.tools{display:flex;gap:8px}.brand{display:flex;gap:10px;align-items:center;height:44px;font-weight:700}
.rb{width:44px;height:44px;border-radius:50%;border:1px solid rgba(234,242,244,.35);background:transparent;font-size:13px;font-weight:600}
.menu{position:absolute;right:52px;top:52px;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:6px;display:none;z-index:5;box-shadow:0 10px 30px rgba(0,0,0,.25)}.menu.open{display:block}
.menu a{display:block;padding:10px 18px;border-radius:9px;font-weight:600}.menu a[aria-current]{background:rgba(95,224,207,.16);color:var(--accent)}
h1{position:relative;margin:clamp(24px,6.5vw,76px) 0 0;font-weight:600;font-size:clamp(38px,6.1vw,88px);line-height:1.04;letter-spacing:-.025em}h1 span{display:block;font-weight:300}
.bot{position:relative;margin-top:auto;padding-top:40px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px}
.lead{position:relative;margin:20px 0 0;max-width:560px;font-size:19px;color:#d3e2e7}.wr{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}.wr small{font-size:15px;color:var(--ink-soft)}
.watch{display:inline-flex;align-items:center;gap:12px;height:58px;padding:0 28px 0 22px;border:0;border-radius:999px;background:var(--sand);color:#06141b;font-weight:600}
.steps{display:flex;flex-wrap:wrap;gap:10px 14px}.l{display:flex;align-items:center;gap:12px;min-height:52px;padding:6px 20px 6px 8px;border:1px solid rgba(234,242,244,.28);border-radius:999px;font-weight:400;font-size:16px;background:rgba(6,20,27,.35)}
.l i{flex:none;width:36px;height:36px;border-radius:50%;background:rgba(95,224,207,.16);color:var(--accent);display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:600}.l:hover{border-color:var(--sand)}.l.on i{background:var(--accent);color:var(--on)}
.ask{padding:96px var(--pad);background:radial-gradient(900px 620px at 76% 30%,var(--glow) 0%,var(--bg) 70%);display:flex;flex-wrap:wrap;align-items:center;gap:56px 80px}.ask>div{flex:1 1 380px;min-width:0}
h2{margin:0;font-weight:600;font-size:clamp(28px,3.6vw,52px);line-height:1.08;letter-spacing:-.025em}.sub{margin:22px 0 26px;font-size:19px;color:var(--soft)}
.qs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.q{min-height:60px;padding:8px 18px;text-align:left;border-radius:16px;border:1px solid var(--line2);background:var(--card);font-size:17px;font-weight:600}.q[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.orb{position:relative;width:180px;height:180px;margin-bottom:22px}.orb b,.orb u{position:absolute;inset:0;border-radius:50%;border:1px solid var(--accent);animation:wave 3.2s ease-out infinite}.orb u{border-color:var(--coral);animation-delay:1.6s}
.orb s{position:absolute;inset:26px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#f4e3c1 0%,#5fe0cf 26%,#0e8fa8 55%,#0b2230 100%);box-shadow:0 0 70px rgba(95,224,207,.45);animation:breathe 3.2s ease-in-out infinite alternate}
.al{font-size:15px;font-weight:600;color:var(--accent)}.ans{margin:14px 0 22px;min-height:118px;font-size:clamp(21px,2.1vw,28px);line-height:1.4}.ans[hidden]{display:none}
.go{display:inline-flex;align-items:center;height:58px;padding:0 30px;border-radius:999px;background:var(--accent);color:var(--on);font-weight:700}.an{margin:16px 0 0;font-size:15px;color:var(--ink-soft)}
.now{padding:88px var(--pad);background:var(--surface)}.cols{display:flex;flex-wrap:wrap;gap:36px 48px;margin-top:40px}.cols div{flex:1 1 260px;border-top:2px solid var(--accent);padding-top:20px}.cols div:nth-child(2){border-color:var(--sand)}.cols div:nth-child(3){border-color:var(--coral)}
h3{margin:0 0 10px;font-size:20px;font-weight:600}.cols p{margin:0;color:var(--soft)}
.say{padding:88px var(--pad) 72px}.say p{margin:22px 0;font-size:19px;color:var(--soft)}.ms{display:flex;flex-wrap:wrap;gap:12px}.ms a,.ms button{display:inline-flex;align-items:center;height:56px;padding:0 28px;border-radius:999px;background:var(--ink);color:var(--bg);font-weight:600;border:0}.ms button{background:transparent;color:var(--ink);border:1px solid var(--line2)}
footer{text-align:center;padding:32px 24px 64px;border-top:1px solid var(--line);font-size:15px;color:var(--ink-soft)}.ai{margin:0 0 14px}footer a{display:inline-block;padding:11px 3px;text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:5px;color:var(--ink)}.fl{display:block}.fy{display:block}.entity-card{margin:12px auto 0;max-width:560px;font-size:14px;line-height:1.5}
dialog{width:min(94vw,150svh,1100px);padding:0;border:0;border-radius:20px;background:#071427;overflow:visible}dialog::backdrop{background:rgba(3,10,16,.86)}dialog video{display:block;width:100%;aspect-ratio:16/9;border-radius:20px}
.x{position:absolute;right:0;top:-56px;height:44px;padding:0 18px;border-radius:999px;border:1px solid rgba(234,242,244,.4);background:transparent;color:#eaf2f4;font-weight:600}
.toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,20px);background:var(--ink);color:var(--bg);padding:11px 18px;border-radius:12px;font-weight:600;opacity:0;pointer-events:none;transition:.25s}.toast.on{opacity:1;transform:translate(-50%,0)}
@keyframes tw{from{opacity:.25}to{opacity:1}}@keyframes draw{from{stroke-dashoffset:2200}to{stroke-dashoffset:0}}@keyframes ring{from{r:7;opacity:.9}to{r:26;opacity:0}}@keyframes breathe{from{transform:scale(.94)}to{transform:scale(1.04)}}@keyframes wave{from{transform:scale(.7);opacity:.7}to{transform:scale(1.5);opacity:0}}
.li circle{animation:tw 1.8s ease-in-out infinite alternate}.li circle:nth-child(3n){animation-delay:.6s}.li circle:nth-child(3n+1){animation-delay:1.2s}.curve{stroke-dasharray:2200;animation:draw 5s ease-out both}.ring{animation:ring 2.2s ease-out infinite}
@media(max-width:700px){.desk{display:none}.mob{display:block}.hero{min-height:max(740px,100svh);padding-bottom:32px}.steps{width:100%}.l{flex:1 1 auto}.ask{padding:72px var(--pad)}.q{font-size:15px;padding:8px 12px}.watch{flex:1 1 100%;justify-content:center}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}"""
SCENE = """<svg aria-hidden="true" width="0" height="0" style="position:absolute"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#071427"/><stop offset=".48" stop-color="#0e2742"/><stop offset=".7" stop-color="#2f3f63"/><stop offset=".87" stop-color="#a85e5a"/><stop offset="1" stop-color="#f0a878"/></linearGradient><linearGradient id="se" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e3d4e"/><stop offset="1" stop-color="#06141b"/></linearGradient><radialGradient id="sun"><stop offset="0" stop-color="#ffe3b0" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb37a" stop-opacity=".45"/><stop offset="1" stop-color="#ffb37a" stop-opacity="0"/></radialGradient></defs></svg>
<svg class="sc desk" aria-hidden="true" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMax slice"><defs><clipPath id="sky"><rect width="1440" height="630"/></clipPath></defs>
<rect width="1440" height="630" fill="url(#sk)"/><rect y="630" width="1440" height="270" fill="url(#se)"/>
<g fill="#eaf2f4"><circle cx="210" cy="70" r="1.4"/><circle cx="520" cy="120" r="1.1"/><circle cx="760" cy="60" r="1.6"/><circle cx="990" cy="140" r="1.2"/><circle cx="1180" cy="80" r="1.4"/><circle cx="1350" cy="210" r="1.1"/><circle cx="1090" cy="250" r="1"/><circle cx="640" cy="230" r="1"/></g>
<g clip-path="url(#sky)"><circle cx="1150" cy="630" r="260" fill="url(#sun)"/><circle cx="1150" cy="636" r="44" fill="#ffe9c4"/></g>
<path d="M150 630 L260 604 L350 580 L430 590 L520 540 L600 556 L690 486 L770 520 L850 500 L930 546 L1020 560 L1110 596 L1240 630 Z" fill="#1c3f58"/><path d="M240 630 L330 610 L410 592 L480 562 L530 574 L590 526 L645 544 L705 504 L765 532 L825 512 L885 550 L955 562 L1015 592 L1095 608 L1190 630 Z" fill="#0a2233"/><path d="M240 630 L330 646 L480 662 L705 690 L955 664 L1095 648 L1190 630 Z" fill="#0a2233" opacity=".45"/>
<g class="li" fill="#ffd27a"><circle cx="420" cy="612" r="3"/><circle cx="468" cy="596" r="3.4"/><circle cx="505" cy="606" r="2.6"/><circle cx="540" cy="582" r="3"/><circle cx="576" cy="562" r="3.6"/><circle cx="602" cy="592" r="2.8"/><circle cx="636" cy="568" r="3.2"/><circle cx="668" cy="548" r="3"/><circle cx="702" cy="576" r="3.8"/><circle cx="735" cy="554" r="2.8"/><circle cx="770" cy="572" r="3.2"/><circle cx="802" cy="546" r="3"/><circle cx="842" cy="578" r="3.4"/><circle cx="882" cy="592" r="2.8"/><circle cx="930" cy="588" r="3"/><circle cx="982" cy="608" r="2.6"/><circle cx="560" cy="614" r="3"/><circle cx="722" cy="608" r="3.2"/><circle cx="862" cy="614" r="2.8"/><circle cx="1042" cy="618" r="2.6"/></g>
<g fill="#ffd27a" opacity=".22"><circle cx="576" cy="562" r="12"/><circle cx="702" cy="576" r="14"/><circle cx="842" cy="578" r="12"/><circle cx="468" cy="596" r="11"/></g>
<path class="curve" d="M228 650 C330 644 392 602 480 566 S 610 520 705 500 S 890 548 1020 506 S 1210 372 1310 150" fill="none" stroke="#5fe0cf" stroke-width="3" stroke-linecap="round"/><circle class="ring" cx="1310" cy="150" r="7" fill="none" stroke="#5fe0cf" stroke-width="2"/><circle cx="1310" cy="150" r="7" fill="#5fe0cf"/></svg>
<svg class="sc mob" aria-hidden="true" viewBox="0 0 390 844" preserveAspectRatio="xMidYMax slice"><defs><clipPath id="skyp"><rect width="390" height="523"/></clipPath></defs>
<rect width="390" height="523" fill="url(#sk)"/><rect y="523" width="390" height="321" fill="url(#se)"/><g clip-path="url(#skyp)"><circle cx="318" cy="523" r="110" fill="url(#sun)"/><circle cx="318" cy="526" r="20" fill="#ffe9c4"/></g>
<path d="M0 523 L40 508 L78 496 L112 500 L150 474 L184 482 L222 448 L256 464 L290 456 L322 478 L356 490 L390 506 L390 523 Z" fill="#1c3f58"/><path d="M24 523 L62 512 L96 502 L126 486 L148 492 L174 468 L198 478 L224 458 L250 472 L276 462 L302 482 L332 490 L356 508 L384 523 Z" fill="#0a2233"/>
<g class="li" fill="#ffd27a"><circle cx="104" cy="512" r="2"/><circle cx="128" cy="500" r="2.3"/><circle cx="150" cy="506" r="1.8"/><circle cx="172" cy="486" r="2.2"/><circle cx="196" cy="494" r="2"/><circle cx="222" cy="476" r="2.6"/><circle cx="246" cy="488" r="2"/><circle cx="272" cy="480" r="2.2"/><circle cx="296" cy="498" r="2"/><circle cx="322" cy="506" r="1.8"/><circle cx="208" cy="512" r="2"/><circle cx="262" cy="512" r="2"/></g>
<path class="curve" d="M0 532 C40 528 80 506 126 484 S 190 462 224 454 S 290 470 322 440 S 362 380 372 318" fill="none" stroke="#5fe0cf" stroke-width="2.5" stroke-linecap="round"/><circle cx="372" cy="318" r="5" fill="#5fe0cf"/></svg>"""
JS = """(function(){var $=function(s){return document.querySelector(s)},K='futuro.',q=new URLSearchParams(location.search),D=document.documentElement;
function get(k){try{return localStorage.getItem(K+k)}catch(e){return null}}function set(k,v){try{localStorage.setItem(K+k,v)}catch(e){}}function tr(n,p){try{window.swTrack&&swTrack(n,p||{})}catch(e){}}
function th(){$('#themeBtn').textContent=D.dataset.theme==='dark'?'☀':'☾'}th();$('#themeBtn').onclick=function(){D.dataset.theme=D.dataset.theme==='dark'?'light':'dark';set('theme',D.dataset.theme);th()};
$('#langBtn').onclick=function(e){e.stopPropagation();var o=$('#langMenu').classList.toggle('open');this.setAttribute('aria-expanded',o)};document.addEventListener('click',function(){$('#langMenu').classList.remove('open')});
document.querySelectorAll('#langMenu a').forEach(function(a){a.addEventListener('click',function(){set('lang',a.hreflang);a.href=a.getAttribute('href').split('?')[0]+location.search})});
var from=q.get('utm_source')||'';document.querySelectorAll('[data-door]').forEach(function(a){try{var u=new URL(a.href);if(from)u.searchParams.set('utm_content',from.slice(0,40));a.href=u}catch(e){}});
var v=$('#film'),dg=$('#vd'),seen=0;
$('#watch').onclick=function(){if(dg.showModal)dg.showModal();else dg.setAttribute('open','');v.muted=false;v.currentTime=0;var p=v.play();p&&p.catch(function(){});tr('futuro_sound',{from:from})};
function shut(){v.pause();if(dg.close&&dg.open)dg.close();else dg.removeAttribute('open')}$('#vx').onclick=shut;dg.addEventListener('close',function(){v.pause()});dg.addEventListener('click',function(e){if(e.target===dg)shut()});
v.addEventListener('timeupdate',function(){if(!seen&&v.currentTime>14){seen=1;tr('futuro_watched',{from:from})}});
var ls=[].slice.call(document.querySelectorAll('.l')),on=(get('on')||'').split(',').filter(Boolean);
function paint(){ls.forEach(function(a){a.classList.toggle('on',on.indexOf(a.dataset.door)>=0)})}paint();
document.querySelectorAll('[data-door]').forEach(function(a){a.addEventListener('click',function(){if(on.indexOf(a.dataset.door)<0)on.push(a.dataset.door);set('on',on.join(','));paint();tr('futuro_door',{door:a.dataset.door,from:from})})});
addEventListener('pageshow',function(){on=(get('on')||'').split(',').filter(Boolean);paint()});
var qs=[].slice.call(document.querySelectorAll('.q')),as=[].slice.call(document.querySelectorAll('.ans'));
qs.forEach(function(b){b.onclick=function(){qs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});as.forEach(function(x){x.hidden=x.dataset.i!==b.dataset.i});tr('futuro_ask',{q:b.dataset.i,from:from})}});
document.querySelectorAll('[data-idea]').forEach(function(a){a.addEventListener('click',function(){tr('futuro_idea',{topic:a.dataset.idea,from:from})})});
$('#share').onclick=function(){var u=D.dataset.url+'?utm_source=share&utm_medium=friend',t=this.dataset.t;tr('futuro_share',{from:from});if(navigator.share){navigator.share({title:document.title,text:t,url:u}).catch(function(){})}else{navigator.clipboard.writeText(t+' '+u).then(function(){var x=$('#toast');x.classList.add('on');setTimeout(function(){x.classList.remove('on')},1800)})}};
$('#year').textContent=new Date().getFullYear()})();"""
REDIR = """<script>(()=>{try{var L=["en","ru","es","de"],n=navigator,q=new URLSearchParams(location.search);if(n.webdriver||/bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp|telegram|linkedin|lighthouse/i.test(n.userAgent||""))return;var ql=q.get("lang");if(ql==="pt"||(document.referrer||"").indexOf(location.host+"/futuro")>=0)return;var s=null;try{s=localStorage.getItem("futuro.lang")}catch(_){}var w=L.indexOf(ql)>=0?ql:s||((n.languages||[n.language||"pt"]).map(x=>String(x).slice(0,2).toLowerCase()).filter(x=>x==="pt"||L.indexOf(x)>=0)[0]);if(L.indexOf(w)>=0){q.delete("lang");var z=q.toString();location.replace("/futuro/"+w+"/"+(z?"?"+z:"")+location.hash)}}catch(e){}})();</script>"""
e = lambda s: html.escape(s, quote=True)
cap = lambda x: x[:1].upper() + x[1:]
for l in L:
    t = {**T[l], **N[l]}; v = VID[l]; ent = json.loads((REPO / "hub" / f"ui.{l}.json").read_text("utf-8"))["entity"]
    utm = "utm_source=futuro&amp;utm_medium=door"
    av = f"https://seedwave.pt/avatar/{l}/?room=hub&amp;{utm}"
    hrefs = (estante(l) + "?" + (("lang=pt&amp;") if l == "pt" else "") + utm + "#ideia", av, hubu(l) + "&amp;" + utm)
    steps = "".join(f'<a class="l" data-door="{k}" href="{h}"><i>{i + 1}</i>{e(x)}</a>' for i, (k, h, x) in enumerate(zip(("ideia", "avatar", "hub"), hrefs, t["s"])))
    qs = "".join(f'<button class="q" type="button" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{e(x[0])}</button>' for i, x in enumerate(t["q"]))
    ans = "".join(f'<p class="ans" data-i="{i}"{"" if i == 0 else " hidden"}>{e(x[1])}</p>' for i, x in enumerate(t["q"]))
    cols = "".join(f'<div><h3>{e(x[0])}</h3><p>{e(cap(x[1]))}</p></div>' for x in (t["p1"], t["p2"], t["p3"]))
    alt = "\n".join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">' for x in L) + f'\n<link rel="alternate" hreflang="x-default" href="{B}">'
    menu = "".join(f'<a href="{url(x).replace("https://seedwave.pt","")}" hreflang="{x}"{" aria-current=true" if x == l else ""}>{x.upper()}</a>' for x in L)
    ld = json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": t["t"], "description": t["d"], "inLanguage": v, "uploadDate": "2026-12-29T10:30:00+00:00", "duration": "PT16S", "thumbnailUrl": f"{B}og-{l}.jpg", "contentUrl": f"{B}futuro-{v}.mp4", "author": {"@type": "Person", "name": "Igor Kartuzov", "url": "https://www.linkedin.com/in/igor-kartuzov/"}}, ensure_ascii=False)
    page = f"""<!doctype html>
<html lang="{l}" data-theme="dark" data-url="{url(l)}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{REDIR if l == "pt" else ""}
<title>{e(t["t"])} · SeedWave.pt</title>
<meta name="description" content="{e(t["d"])}">
<link rel="canonical" href="{url(l)}">
{alt}
<link rel="icon" type="image/svg+xml" href="/hub/icon.svg">
<meta name="theme-color" content="#071427">
<meta property="og:site_name" content="SeedWave.pt"><meta property="og:type" content="website"><meta property="og:title" content="{e(t["t"])}"><meta property="og:description" content="{e(t["d"])}">
<meta property="og:url" content="{url(l)}"><meta property="og:locale" content="{LOC[l]}"><meta property="og:image" content="{B}og-{l}.jpg?v={V}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(t["t"])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Geologica:wght@300;400;600;700&amp;display=swap" rel="stylesheet">
<script>try{{document.documentElement.dataset.theme=new URLSearchParams(location.search).get('theme')||localStorage.getItem('futuro.theme')||'dark'}}catch(e){{}}</script>
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="hero">
{SCENE}
<div class="top"><a class="brand" href="https://seedwave.pt/hub/?lang={l}"><img src="/hub/icon.svg" alt="" width="36" height="36"><span>SeedWave</span></a>
<div class="tools"><button class="rb" id="langBtn" type="button" aria-haspopup="true" aria-expanded="false">{l.upper()}</button><button class="rb" id="themeBtn" type="button" aria-label="theme">☾</button><nav class="menu" id="langMenu">{menu}</nav></div></div>
<h1>{e(t["h"]).replace(". ", ".<br>")}<span>{e(T[l]["q"])}</span></h1>
<p class="lead">{e(t["lead2"])}</p>
<div class="bot"><div>
<div class="wr"><button class="watch" id="watch" type="button"><svg aria-hidden="true" viewBox="0 0 20 20" width="18" height="18"><path d="M5 3 L17 10 L5 17 Z" fill="#06141b"/></svg>{e(t["w"])}</button><small>{e(t["ws"])}</small></div></div>
<nav class="steps" aria-label="{e(t["nav"])}">{steps}</nav></div>
</header>
<main>
<section class="ask" id="avatar"><div><h2>{e(t["ah"])}</h2><p class="sub">{e(t["ap"])}</p><div class="qs">{qs}</div></div>
<div><div class="orb" aria-hidden="true"><b></b><u></u><s></s></div><div class="al">{e(t["al"])}</div><div aria-live="polite">{ans}</div>
<a class="go" data-door="avatar" href="{av}">{e(t["ac"])}</a><p class="an">{e(t["an"])}</p></div></section>
<section class="now"><h2>{e(t["ph"])}</h2><div class="cols">{cols}</div></section>
<section class="say"><h2>{e(t["ih"])}</h2><p>{e(t["ip2"])}</p>
<div class="ms"><a data-idea="whatsapp" href="https://wa.me/{WA}?text={quote(t["iw"])}" target="_blank" rel="noopener">WhatsApp</a><a data-idea="telegram" href="https://t.me/{TG}?text={quote(t["iw"])}" target="_blank" rel="noopener">Telegram</a><button id="share" type="button" data-t="{e(t["sht"])}">{e(t["sh"])}</button></div></section>
</main>
<footer><p class="ai">{e(t["ai"])}</p><span class="fl"><a href="https://seedwave.pt/hub/?lang={l}">SeedWave.pt</a> · <a data-mad href="https://seedwave.pt/madeira/?lang={l}&amp;utm_source=futuro&amp;utm_medium=footer">Madeira</a> · <a href="https://www.linkedin.com/in/igor-kartuzov/" target="_blank" rel="noopener">Igor Kartuzov</a></span><span class="fy">© <span id="year">2026</span></span>
<p class="entity-card">{e(ent)}</p>
</footer>
<dialog id="vd" aria-label="{e(t["w"])}"><button class="x" id="vx" type="button">{e(t["cl"])}</button><video id="film" playsinline controls preload="none" poster="/futuro/poster-{v}.jpg?v={V}" src="/futuro/futuro-{v}.mp4?v={V}"></video></dialog>
<div class="toast" id="toast" role="status">{e(t["cp"])}</div>
<script>{JS}</script>
<script defer src="https://seedwave.pt/nav/sw.js"></script>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "8a509477310442638b80e4b22319b89b"}}'></script>
</body></html>
"""
    d = R if l == "pt" else R / l; d.mkdir(exist_ok=True); (d / "index.html").write_text(page, "utf-8")
sm = REPO / "sitemap.xml"; s = sm.read_text("utf-8"); new = "".join(f"  <url><loc>{url(l)}</loc></url>\n" for l in L if f"<loc>{url(l)}</loc>" not in s)
if new: sm.write_text(s.replace("</urlset>", new + "</urlset>"), "utf-8")
print("ok", len(new.splitlines()), "адресов добавлено в карту сайта")
