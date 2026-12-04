import json,re
B='/home/claude/'
src=open(B+'seedwave-catalog/avatar/_src/a2a-worker.js',encoding='utf-8').read()
rules=re.search(r"const SYSTEM = `(.*?)`;",src,re.S).group(1)
rules=rules.replace("в окне разговора на странице seedwave.pt/avatar","в окне разговора (артефакт Claude, ведёт гость на своём Claude)")
rules=re.sub(r"- В первом ответе разговора представься:.*?\n","",rules)
rules=re.sub(r"- Когда совпадение видно, предложи оставить контакт.*?\n","",rules)
rules=rules.replace("Задай не больше трёх вопросов за весь разговор","Задай не больше трёх вопросов о госте за весь разговор (просьба назвать книги для полки не считается)")
rules=rules.replace("и дай ссылку на инструкцию: seedwave.pt/avatar/ru/guia/","и дай ссылку на инструкцию: https://seedwave.pt/avatar/ru/guia/")
rules=rules.replace("Коротко: до 90 слов","Коротко: до 90 слов (ссылки не считаются)")
rules=rules.replace("ты здесь только для знакомства с Игорем","ты здесь, чтобы показать, как работает аватар")
rules=rules.replace("«этого я не знаю, могу передать вопрос Игорю» и предложи отметку.","«этого я не знаю» — и предложи передать вопрос автору через галочку «Хочу познакомиться», только если гостю это важно.")
rules=re.sub(r'(?<![А-Яа-яЁё])аватар','Аватар',rules)  # аватар_cap: с большой буквы (Игорь 04.12)
sh=json.load(open(B+'seedwave-catalog/biblioteca/igor/shelf.json',encoding='utf-8'))
items=[{"t":i["title"],"orig":i.get("original_title") if i.get("original_title")!=i["title"] else None,"type":i["type"],
        "gave":", ".join(i.get("what_it_gave",[])),"why":(i.get("why_ru") or "")[:260],"url":i.get("url"),
        "learn":"обучение" in (i.get("author") or "")} for i in sh["items"] if i["status"]!="planned"]
learn=[{"t":l["title_ru"],"t_en":l.get("title_en"),"who":l.get("speaker"),"date":l.get("date"),"url":l.get("source")} for l in sh["learning"]]
pg=open(B+'seedwave-catalog/biblioteca/_src/page.html',encoding='utf-8').read()
N=json.loads(re.search(r"^const NEWS=(\{.*\});$",pg,re.M).group(1))
news=[{"id":n["id"],"t":n["t"]["ru"],"gist":(n.get("gist",{}).get("ru") or "")[:160]} for n in N["items"]]
data=json.dumps({"rules":rules,"shelf":items,"learn":learn,"news":news},ensure_ascii=False).replace("<","\\u003c")
t=open(B+'avatar-artifact/page.tpl.html',encoding='utf-8').read().replace("__DATA__",data)
open(B+'avatar-artifact/index.html','w',encoding='utf-8').write(t)
print('built',len(t))
