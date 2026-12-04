import json,re,runpy
B='/home/claude/avatar-artifact/'
# правила и данные — как у основной версии
src=open(B+'build.py',encoding='utf-8').read()
g={}
exec(src.split("t=open(B+'avatar-artifact/page.tpl.html'")[0],g)
full=open(B+'page.tpl.html',encoding='utf-8').read()
extra=re.search(r"\+`\n\n(ПРИОРИТЕТ ЭТОГО ОКНА.*?)`;",full,re.S).group(1)
extra=extra.replace("в блоке „🎁 Забери свою полку в Библиотеке“ ниже: пришлём личную ссылку.","в карточке „🎁 Забрать свою полку“ — она сейчас появится прямо в чате: в течение суток пришлём личную ссылку.")
extra=extra.replace("тогда скажи про галочку «Хочу познакомиться с автором» в том же блоке","тогда скажи: в разделе слева «🎁 Забрать свою полку» есть галочка «Хочу познакомиться с автором»")
d=json.loads(g['data'].replace("\\u003c","<"))
d['extra']=extra
import importlib.util
spec=importlib.util.spec_from_file_location('chatb','/home/claude/seedwave-catalog/avatar/_src/chat/build.py')
src_chat=open('/home/claude/seedwave-catalog/avatar/_src/chat/build.py',encoding='utf-8').read().split('JSKEYS =')[0]
gg={'__file__':'/home/claude/seedwave-catalog/avatar/_src/chat/build.py'};exec(src_chat,gg)
ART={'ru':dict(hint_art='Это ИИ. Разговор идёт на твоём Claude — бесплатно, без регистраций.',off_art='Открой эту страницу в Claude, войдя в аккаунт, — тогда Аватар ответит.',hand_small_art='Без галочки автор получит только контакт и полку. Разговор целиком не сохраняется.'),
 'pt':dict(hint_art='Isto é IA. A conversa decorre no seu Claude — grátis, sem registos.',off_art='Abra esta página no Claude, com sessão iniciada — e o Avatar responde.',hand_small_art='Sem a caixa marcada, o autor recebe apenas o contacto e a estante. A conversa completa não é guardada.'),
 'en':dict(hint_art='This is AI. The conversation runs on your own Claude — free, no sign-ups.',off_art='Open this page in Claude, signed in to your account — then the Avatar will answer.',hand_small_art='Without the tick, the author only gets your contact and your shelf. The full conversation isn’t saved.'),
 'es':dict(hint_art='Esto es IA. La conversación va en tu propio Claude — gratis, sin registros.',off_art='Abre esta página en Claude con tu cuenta iniciada — y el Avatar responderá.',hand_small_art='Sin la casilla, el autor solo recibe tu contacto y tu estantería. La conversación completa no se guarda.'),
 'de':dict(hint_art='Das ist KI. Das Gespräch läuft auf deinem eigenen Claude — kostenlos, ohne Anmeldung.',off_art='Öffne diese Seite in Claude, angemeldet mit deinem Konto — dann antwortet der Avatar.',hand_small_art='Ohne Häkchen bekommt der Autor nur deinen Kontakt und dein Regal. Das ganze Gespräch wird nicht gespeichert.')}
d['ui']={l:{**gg['U'][l],**ART[l]} for l in gg['U']}
for l in d['learn']: pass
data=json.dumps(d,ensure_ascii=False).replace("<","\\u003c")
t=open(B+'lite.tpl.html',encoding='utf-8').read().replace("__DATA__",data)
open(B+'lite.html','w',encoding='utf-8').write(t)
print('lite built',len(t),'ПРИОРИТЕТ' in extra, 'ниже' in extra)
