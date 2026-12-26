import re,shutil
W='/tmp/gw/website/site/'
T='''It takes one second. Nimbo counts the rest and tells you when your next window opens.|Ça prend une seconde. Nimbo compte le reste et te dit quand s’ouvre ton prochain créneau.|Tardas un segundo. Nimbo cuenta lo demás y te dice cuándo llega tu próximo turno.|ثانية واحدة تكفي. نيمبو يحسب الباقي ويخبرك متى يحين موعدك التالي.
>It takes one second. Nimbo counts the rest and tells you until when to wait.|Ça prend une seconde. Nimbo compte le reste et te dit jusqu’à quand attendre.|Tardas un segundo. Nimbo cuenta lo demás y te dice hasta cuándo esperar.|ثانية واحدة تكفي. نيمبو يحسب الباقي ويخبرك إلى متى تنتظر.
until your next window|avant ton prochain créneau|hasta tu próximo turno|حتى موعدك التالي
>until your wait is over|avant la fin de ton attente|para terminar tu espera|حتى ينتهي انتظارك
Your next window, always in sight|Ton prochain créneau, toujours sous les yeux|Tu próximo turno, siempre a la vista|الوقت المتبقي أمامك دائماً
>Your wait, always in sight|Ton attente, toujours sous les yeux|Tu espera, siempre a la vista|وقت انتظارك أمامك دائماً
See your next window on your Lock Screen and your Apple Watch.|Vois ton prochain créneau sur l’écran verrouillé et l’Apple Watch.|Mira tu próximo turno en la de bloqueo y en el Apple Watch.|
>See your wait on your Lock Screen and your Apple Watch.|Vois ton attente sur l’écran verrouillé et l’Apple Watch.|Mira tu espera en la de bloqueo y en el Apple Watch.|
What if I vape before my window opens?|Et si je vapote avant l’ouverture de mon créneau ?|¿Y si vapeo antes de mi turno?|
>What if I vape before my wait is over?|Et si je vapote avant la fin de mon attente ?|¿Y si vapeo antes de terminar mi espera?|
Next window in|Prochain créneau dans|Próximo turno en|
>Time left|Temps restant|Tiempo restante|
Call someone|Appeler quelqu’un|Llamar a alguien|اتصل بشخص
>Call|Appel|Llamar|اتصال
Text a friend|Écrire à un ami|Escribir a un amigo|راسل صديقاً
>Text|Message|Mensaje|رسالة'''.split('\n')
import sys
D={'en':'index.html','fr':'fr/index.html','es':'es/index.html','ar':'ar/index.html'}
for i,(l,f) in enumerate(D.items()):
    s=open(W+f).read()
    for k in range(0,len(T),2):
        a=T[k].split('|')[i];b=T[k+1][1 if 1 else 0:].split('|')[i]
        if not a:continue
        n=0
        for x,y in((a,b),(a.replace('’',"'"),b),(a.replace(' ?','\u00a0?'),b.replace(' ?','\u00a0?'))):
            c=s.count(x);n+=c;s=s.replace(x,y)
        print(l,n,a[:40])
    for n,k in(('wait','wait'),('stats','stats'),('heart','health'),('rewards','rewards')):
        s=re.sub(r'(/img/d-%s-%s\.webp)(\?v=\d+)?'%(n,l),r'\1?v=11',s);shutil.copy(f'new/{k}-{l}.webp',W+f'img/d-{n}-{l}.webp')
    open(W+f,'w').write(s)
