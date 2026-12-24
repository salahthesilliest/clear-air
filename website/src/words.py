import re
# every sentence on the site, in plain words: English, French, Spanish, Arabic
T='''title|Nimbo: wait a little longer|Nimbo : attends un peu plus|Nimbo: espera un poco más|نيمبو: انتظر قليلاً أكثر
desc|Nimbo counts your vapes, tells you when to wait, and helps when a craving hits. One small step at a time.|Nimbo compte tes vapes, te dit quand attendre et t’aide quand l’envie arrive. Un petit pas à la fois.|Nimbo cuenta tus vapeos, te dice cuándo esperar y te ayuda cuando llegan las ganas. Paso a paso.|نيمبو يحسب مرات الفيب، ويخبرك متى تنتظر، ويساعدك وقت الرغبة. خطوة صغيرة كل مرة.
n1|How it works|Comment ça marche|Cómo funciona|كيف يعمل
n2|Widgets|Widgets|Widgets|الأدوات
n3|Buddies|Binômes|Compañeros|الأصدقاء
n4|Price|Prix|Precio|السعر
open|Open Nimbo|Ouvrir Nimbo|Abrir Nimbo|افتح نيمبو
h1|Wait a little longer.|Attends un peu plus.|Espera un poco más.|انتظر قليلاً أكثر.
sub|Nimbo is a small cloud that helps you vape less, until you stop. It counts, tells you when to wait, and stays with you when it’s hard.|Nimbo est un petit nuage qui t’aide à vapoter moins, jusqu’à arrêter. Il compte, te dit quand attendre et reste avec toi quand c’est dur.|Nimbo es una nube pequeña que te ayuda a vapear menos, hasta dejarlo. Cuenta, te dice cuándo esperar y se queda contigo cuando cuesta.|نيمبو غيمة صغيرة تساعدك على تقليل الفيب حتى تتوقف. يحسب، ويخبرك متى تنتظر، ويبقى معك وقت الصعوبة.
soon|Works in your browser today. The iPhone app is coming soon.|Marche dans ton navigateur dès aujourd’hui. L’app iPhone arrive bientôt.|Funciona hoy en tu navegador. La app de iPhone llega pronto.|يعمل اليوم في متصفحك. تطبيق الآيفون قريباً.
hw|You don’t have to stop today.|Tu n’as pas à arrêter aujourd’hui.|No tienes que dejarlo hoy.|لست مضطراً للتوقف اليوم.
s1t|Tap when you vape|Appuie quand tu vapotes|Toca cuando vapees|اضغط عندما تدخن
s1|That’s your whole job. One second, and Nimbo remembers the rest.|C’est tout ce que tu as à faire. Une seconde, et Nimbo retient le reste.|Es lo único que tienes que hacer. Un segundo, y Nimbo recuerda lo demás.|هذا كل ما عليك. ثانية واحدة، ونيمبو يتذكر الباقي.
s2t|Nimbo starts the clock|Nimbo lance le minuteur|Nimbo pone el reloj|نيمبو يبدأ العد
s2|It tells you when the next one is fine. The first wait is easy, because it starts from how you vape now.|Il te dit quand la prochaine est possible. La première attente est facile, car elle part de ta façon de vapoter.|Te dice cuándo puedes volver a vapear. La primera espera es fácil, porque parte de cómo vapeas ahora.|يخبرك متى يمكنك المرة التالية. الانتظار الأول سهل لأنه يبدأ من عادتك الحالية.
s3t|The wait grows with you|L’attente grandit avec toi|La espera crece contigo|الانتظار يكبر معك
s3|When it feels easy, Nimbo adds a little. Sleep never counts.|Quand c’est devenu facile, Nimbo en ajoute un peu. Le sommeil ne compte jamais.|Cuando ya es fácil, Nimbo añade un poco. El sueño nunca cuenta.|عندما يصبح سهلاً، يضيف نيمبو القليل. النوم لا يُحسب أبداً.
wh|Your day, without opening the app.|Ta journée, sans ouvrir l’app.|Tu día, sin abrir la app.|يومك دون فتح التطبيق.
w|Your Lock Screen shows when your next window opens. On your Home Screen, one tap on the plus is one puff. Try it here.|Ton écran verrouillé montre ton prochain créneau. Sur ton écran d’accueil, un appui sur le plus, c’est une bouffée. Essaie ici.|Tu pantalla bloqueada muestra tu próximo turno. En la de inicio, un toque en el más es una calada. Pruébalo aquí.|شاشة القفل تعرض موعدك التالي. وعلى الشاشة الرئيسية، كل لمسة على زر الزائد سحبة واحدة. جرّبه هنا.
wn|Widgets come with the iPhone app.|Les widgets arrivent avec l’app iPhone.|Los widgets llegan con la app de iPhone.|الأدوات تأتي مع تطبيق الآيفون.
wnext|Next window in|Prochain créneau dans|Próximo turno en|الوقت المتبقي
wof|{n} of 8 today|{n} sur 8 aujourd’hui|{n} de 8 hoy|{n} من 8 اليوم
wp|{n} puffs|{n} bouffées|{n} caladas|{n} سحبة
wmg|{n} mg of nic|{n} mg de nico|{n} mg de nico|{n} ملغ
wat|Next window|Prochain créneau|Próximo turno|موعدك التالي
t1|1h 12m|1h 12min|1h 12min|1س 12د
t2|2h 0m|2h 0min|2h 0min|2س 0د
w1|1 puff|1 bouffée|1 calada|سحبة واحدة
wc|I’m craving|J’ai une envie|Tengo ganas|لدي رغبة
wd|Wednesday, December 16|Mercredi 16 décembre|Miércoles, 16 de diciembre|الأربعاء 16 ديسمبر
ch|When it’s hard, breathe with Nimbo.|Quand c’est dur, respire avec Nimbo.|Cuando cueste, respira con Nimbo.|وقت الصعوبة، تنفس مع نيمبو.
c|Most cravings pass in a few minutes. Nimbo stays for three, with breathing, a small game and the reasons you wrote for yourself.|La plupart des envies passent en quelques minutes. Nimbo reste trois minutes avec toi : respiration, petit jeu et les raisons que tu as écrites.|La mayoría de las ganas pasan en unos minutos. Nimbo se queda tres, con respiración, un juego y las razones que escribiste.|معظم الرغبات تمر خلال دقائق. يبقى نيمبو معك ثلاث دقائق مع التنفس ولعبة صغيرة والأسباب التي كتبتها لنفسك.
cb|Take one breath|Prends une respiration|Haz una respiración|خذ نفساً واحداً
cin|Breathe in|Inspire|Inspira|شهيق
cout|And slowly out|Et doucement, expire|Y suelta despacio|زفير ببطء
cd|That’s it. You can do this.|Voilà. Tu peux y arriver.|Eso es. Tú puedes.|أحسنت. يمكنك فعلها.
cf|Always free|Toujours gratuit|Siempre gratis|مجاني دائماً
gh|Watch it go down.|Regarde ça baisser.|Mira cómo baja.|شاهده ينخفض.
g1t|Your puffs|Tes bouffées|Tus caladas|سحباتك
g1|By day, week, month or year, said in words too.|Par jour, semaine, mois ou année, avec des mots aussi.|Por día, semana, mes o año, también con palabras.|باليوم والأسبوع والشهر والسنة، وبالكلمات أيضاً.
g2t|Your nicotine|Ta nicotine|Tu nicotina|النيكوتين
g2|How much you take in each day, worked out from your own vape.|Combien tu en prends chaque jour, calculé avec ta propre vape.|Cuánta tomas cada día, calculada con tu propio vape.|كم تستهلك كل يوم، محسوباً من جهازك.
g3t|Your body|Ton corps|Tu cuerpo|جسمك
g3|What changes hour by hour. Every health fact shows its source.|Ce qui change heure par heure. Chaque info santé montre sa source.|Lo que cambia hora a hora. Cada dato de salud muestra su fuente.|ما يتغير ساعة بعد ساعة. كل معلومة صحية معها مصدرها.
bh|Don’t do it alone.|Ne le fais pas tout seul.|No lo hagas solo.|لا تفعلها وحدك.
b|Invite a friend who wants to cut down too. Each day you both check in, your bridge grows from both sides.|Invite un ami qui veut réduire aussi. Chaque jour où vous êtes là tous les deux, votre pont grandit des deux côtés.|Invita a un amigo que también quiera reducir. Cada día que aparecéis los dos, vuestro puente crece por ambos lados.|ادعُ صديقاً يريد التقليل أيضاً. كل يوم تسجلان فيه معاً، يكبر جسركما من الجهتين.
b1|Text each other when it’s hard|Écrivez-vous quand c’est dur|Escribíos cuando cueste|تراسلا وقت الصعوبة
b2|Call your friend to breathe with you|Appelle ton ami pour respirer avec toi|Llama a tu amigo para respirar contigo|ادعُ صديقك ليتنفس معك
b3|They never see when you vape|Il ne voit jamais quand tu vapotes|Nunca ve cuándo vapeas|لا يرى أبداً متى تدخن
dh|Dress Nimbo with your patience.|Habille Nimbo avec ta patience.|Viste a Nimbo con tu paciencia.|ألبس نيمبو بصبرك.
d|You earn points by waiting, never by vaping. Tap something and Nimbo tries it on.|Tu gagnes des points en attendant, jamais en vapotant. Touche un objet, Nimbo l’essaie.|Ganas puntos esperando, nunca vapeando. Toca algo y Nimbo se lo prueba.|تكسب النقاط بالانتظار، وليس بالتدخين أبداً. اضغط على شيء ليجربه نيمبو.
dr|Surprise me|Surprends-moi|Sorpréndeme|فاجئني
di|And pick the icon you like.|Et choisis l’icône que tu aimes.|Y elige el icono que te guste.|واختر الأيقونة التي تعجبك.
lh|7 days, 7 tools.|7 jours, 7 outils.|7 días, 7 herramientas.|7 أيام، 7 أدوات.
l|A short course to start with. About 4 minutes a day, and you keep one tool each time.|Un petit cours pour commencer. Environ 4 minutes par jour, et tu gardes un outil à chaque fois.|Un curso corto para empezar. Unos 4 minutos al día, y cada vez te quedas con una herramienta.|دورة قصيرة للبداية. حوالي 4 دقائق في اليوم، وتبقى لك أداة كل مرة.
l1|Find your real reason|Trouve ta vraie raison|Encuentra tu verdadera razón|اعرف سببك الحقيقي
l2|Spot what sets it off|Repère ce qui déclenche l’envie|Descubre qué lo provoca|اكتشف ما يثير الرغبة
l3|Get past a craving|Passe une envie|Supera unas ganas|تجاوز رغبة
l4|Make the wait longer|Allonge l’attente|Alarga la espera|أطل الانتظار
l5|Move for two minutes|Bouge deux minutes|Muévete dos minutos|تحرك دقيقتين
l6|Lower your nicotine gently|Baisse ta nicotine en douceur|Baja tu nicotina poco a poco|خفف النيكوتين تدريجياً
l7|Get back up after a bad day|Relève-toi après un mauvais jour|Levántate tras un mal día|انهض بعد يوم سيئ
ph|Start free. Stay free if you like.|Commence gratuitement. Reste gratuit si tu veux.|Empieza gratis. Sigue gratis si quieres.|ابدأ مجاناً. وابقَ مجاناً إن أردت.
p|Everything is open to everyone until the iPhone app is out.|Tout est ouvert à tous jusqu’à la sortie de l’app iPhone.|Todo está abierto para todos hasta que salga la app de iPhone.|كل شيء مفتوح للجميع حتى صدور تطبيق الآيفون.
pf|Free|Gratuit|Gratis|مجاني
pp|Nimbo Plus|Nimbo Plus|Nimbo Plus|نيمبو بلس
pr|$4.99 a month or $29.99 a year, first week free|4,99 $ par mois ou 29,99 $ par an, première semaine gratuite|4,99 $ al mes o 29,99 $ al año, primera semana gratis|4.99$ في الشهر أو 29.99$ في السنة، والأسبوع الأول مجاني
r1|Logging, timer, daily limit|Notes, minuteur, limite du jour|Registro, contador, límite diario|التسجيل والمؤقت وحد اليوم
r2|Widgets|Widgets|Widgets|الأدوات المصغرة
r3|Help with cravings and health info|Aide pendant l’envie et infos santé|Ayuda con las ganas e información de salud|المساعدة وقت الرغبة ومعلومات الصحة
r4|Quit buddies|Binômes|Compañeros|أصدقاء الإقلاع
r5|Graphs|Graphiques|Gráficos|الرسوم البيانية
r6|7-day course|Cours de 7 jours|Curso de 7 días|دورة 7 أيام
r7|Pets, outfits and places|Animaux, tenues et lieux|Mascotas, conjuntos y lugares|الحيوانات والملابس والأماكن
r8|App icons|Icônes de l’app|Iconos de la app|أيقونات التطبيق
v1|1|1|1|1
v2|As many as you want|Autant que tu veux|Los que quieras|أي عدد تريده
v3|This week|Cette semaine|Esta semana|هذا الأسبوع
v4|Everything|Tout|Todo|كل شيء
v5|First 2 days|2 premiers jours|Los 2 primeros días|أول يومين
v6|All 7 days|Les 7 jours|Los 7 días|الأيام السبعة
v7|A few|Quelques-uns|Algunos|بعضها
v8|3|3|3|3
v9|All 12|Les 12|Los 12|كلها (12)
yes|Included|Inclus|Incluido|متاح
yh|Your log is yours.|Ton journal est à toi.|Tu registro es tuyo.|سجلك ملكك.
y1|No ads, no ad tracking, no selling your data|Pas de pub, pas de suivi publicitaire, pas de vente de données|Sin anuncios, sin rastreo publicitario, sin vender tus datos|لا إعلانات، ولا تتبع إعلاني، ولا بيع لبياناتك
y2|New phone, same log|Nouveau téléphone, même journal|Móvil nuevo, mismo registro|هاتف جديد وسجلك نفسه
y3|Delete everything in two taps|Efface tout en deux gestes|Bórralo todo en dos toques|احذف كل شيء بلمستين
qh|Questions|Questions|Preguntas|أسئلة
q1|Do I have to quit right away?|Dois-je arrêter tout de suite ?|¿Tengo que dejarlo ya?|هل يجب أن أتوقف فوراً؟
a1|No. Nimbo starts from how you vape now and makes the wait a little longer, at a pace you choose. If you’re ready to stop completely, there’s a mode for that too.|Non. Nimbo part de ta façon de vapoter et allonge un peu l’attente, à ton rythme. Si tu veux tout arrêter, il y a aussi un mode pour ça.|No. Nimbo parte de cómo vapeas ahora y alarga un poco la espera, a tu ritmo. Si quieres dejarlo del todo, también hay un modo para eso.|لا. يبدأ نيمبو من عادتك الحالية ويطيل الانتظار قليلاً بالسرعة التي تختارها. وإذا كنت مستعداً للتوقف تماماً، فهناك وضع لذلك أيضاً.
q2|What if I go over my limit?|Et si je dépasse ma limite ?|¿Y si me paso del límite?|ماذا لو تجاوزت حدي؟
a2|Nothing is lost. Your points and badges stay. Log it, and the next wait starts from there.|Rien n’est perdu. Tes points et tes badges restent. Note-la, et la prochaine attente repart de là.|No pierdes nada. Tus puntos e insignias se quedan. Anótalo y la siguiente espera empieza desde ahí.|لا تخسر شيئاً. تبقى نقاطك وأوسمتك. سجّلها، ويبدأ الانتظار التالي من هناك.
q3|Which vapes does it work with?|Avec quelles vapes ça marche ?|¿Con qué vapes funciona?|مع أي أجهزة يعمل؟
a3|All of them: disposables, pods, refillable pods and tanks. You can add the nicotine strength, the liquid and what you paid.|Toutes : jetables, pods, pods rechargeables et réservoirs. Tu peux ajouter la dose de nicotine, le liquide et le prix.|Con todos: desechables, pods, pods recargables y tanques. Puedes añadir la nicotina, el líquido y lo que pagaste.|كلها: ذات الاستخدام الواحد، والبودات، والقابلة للتعبئة، والخزانات. يمكنك إضافة نسبة النيكوتين والسائل والسعر.
q4|What stays free?|Qu’est-ce qui reste gratuit ?|¿Qué sigue siendo gratis?|ما الذي يبقى مجانياً؟
a4|Logging, the timer, widgets and all the help with cravings. If you join before the iPhone app is out, you also keep Plus free for a year.|Noter, le minuteur, les widgets et toute l’aide pendant une envie. Si tu arrives avant la sortie de l’app iPhone, tu gardes aussi Plus gratuit pendant un an.|El registro, el contador, los widgets y toda la ayuda con las ganas. Si entras antes de que salga la app de iPhone, también tienes Plus gratis un año.|التسجيل والمؤقت والأدوات وكل المساعدة وقت الرغبة. وإذا انضممت قبل صدور تطبيق الآيفون، يبقى بلس مجانياً لك لمدة سنة.
q5|Is it medical advice?|Est-ce un avis médical ?|¿Es consejo médico?|هل هذه نصيحة طبية؟
a5|No. Nimbo helps with the habit. For help with nicotine, talk to a doctor, a pharmacist or a stop-smoking service near you.|Non. Nimbo aide avec l’habitude. Pour la nicotine, parle à un médecin, un pharmacien ou un service d’aide près de chez toi.|No. Nimbo ayuda con el hábito. Para la nicotina, habla con un médico, un farmacéutico o un servicio para dejar de fumar.|لا. يساعدك نيمبو في العادة فقط. للمساعدة بشأن النيكوتين، تحدث مع طبيب أو صيدلي أو خدمة إقلاع قريبة منك.
eh|Start with one less.|Commence par une de moins.|Empieza con una menos.|ابدأ بواحدة أقل.
fp|Privacy|Confidentialité|Privacidad|الخصوصية
fs|Support|Aide|Ayuda|الدعم
fd|Delete your account|Supprimer ton compte|Eliminar tu cuenta|حذف حسابك
fn|Nimbo is for people who already vape and want to cut down or stop. It doesn’t sell or promote nicotine. The screens show sample data.|Nimbo est fait pour les gens qui vapotent déjà et veulent réduire ou arrêter. Il ne vend pas de nicotine et n’en fait pas la promotion. Les écrans montrent des données d’exemple.|Nimbo es para personas que ya vapean y quieren reducir o dejarlo. No vende ni promociona nicotina. Las pantallas muestran datos de ejemplo.|نيمبو مخصص لمن يدخنون الفيب ويريدون التقليل أو التوقف. لا يبيع النيكوتين ولا يروّج له. الشاشات تعرض بيانات تجريبية.
sh|How can we help?|Comment t’aider ?|¿Cómo te ayudamos?|كيف نساعدك؟
sp|The fastest way is inside the app: open Me, then Talk to Nimbo. You can report a problem, add a screenshot, and we answer you there.|Le plus rapide est dans l’app : ouvre Moi, puis Parler à Nimbo. Tu peux signaler un problème, ajouter une capture, et on te répond là.|Lo más rápido es dentro de la app: abre Yo y luego Hablar con Nimbo. Puedes contar un problema, añadir una captura y te respondemos ahí.|أسرع طريقة من داخل التطبيق: افتح حسابي، ثم تواصل مع نيمبو. يمكنك الإبلاغ عن مشكلة وإضافة صورة، وسنرد عليك هناك.
s4t|I lost my log|J’ai perdu mon journal|He perdido mi registro|فقدت سجلي
s4|Open Nimbo, tap “I already use Nimbo”, and sign in with the same Google account. Your log comes back.|Ouvre Nimbo, touche « J’utilise déjà Nimbo » et connecte-toi avec le même compte Google. Ton journal revient.|Abre Nimbo, toca «Ya uso Nimbo» y entra con la misma cuenta de Google. Tu registro vuelve.|افتح نيمبو، واضغط على «لدي حساب»، وسجل الدخول بحساب جوجل نفسه. سيعود سجلك.
s5t|I need help right now|J’ai besoin d’aide maintenant|Necesito ayuda ahora|أحتاج إلى المساعدة الآن
s5|Nimbo can’t replace a person. If you’re in danger, call your local emergency number. For help with nicotine, ask a doctor or a pharmacist.|Nimbo ne remplace pas une personne. En cas de danger, appelle les urgences. Pour la nicotine, demande à un médecin ou un pharmacien.|Nimbo no sustituye a una persona. Si estás en peligro, llama a emergencias. Para la nicotina, pregunta a un médico o farmacéutico.|لا يمكن لنيمبو أن يحل محل إنسان. إذا كنت في خطر، اتصل برقم الطوارئ. وللمساعدة بشأن النيكوتين، اسأل طبيباً أو صيدلياً.
xh|Delete your account|Supprimer ton compte|Eliminar tu cuenta|حذف حسابك
xp|You can erase your account and everything in it yourself, at any time.|Tu peux effacer ton compte et tout ce qu’il contient, quand tu veux.|Puedes borrar tu cuenta y todo lo que contiene cuando quieras.|يمكنك حذف حسابك وكل ما فيه بنفسك في أي وقت.
x1|Open Nimbo and sign in|Ouvre Nimbo et connecte-toi|Abre Nimbo y entra|افتح نيمبو وسجل الدخول
x2|Go to Me, then Account and privacy|Va dans Moi, puis Compte et confidentialité|Ve a Yo y luego Cuenta y privacidad|اذهب إلى حسابي، ثم الحساب والخصوصية
x3|Tap Delete everything and confirm|Touche Tout supprimer et confirme|Toca Borrar todo y confirma|اضغط على حذف كل شيء ثم أكد
xw|What is deleted: your log, points, photos, promise, messages with buddies and the link to your Google account. It can’t be undone.|Ce qui est supprimé : ton journal, tes points, tes photos, ta promesse, tes messages et le lien avec ton compte Google. C’est définitif.|Se elimina: tu registro, puntos, fotos, promesa, mensajes y el enlace con tu cuenta de Google. No se puede deshacer.|ما يتم حذفه: سجلك ونقاطك وصورك ووعدك ورسائلك مع أصدقائك والربط مع حساب جوجل. لا يمكن التراجع عن ذلك.'''
L=['en','fr','es','ar'];S={l:{} for l in L}
for ln in T.split('\n'):
    p=ln.split('|');assert len(p)==5,ln[:80]
    for l,v in zip(L,p[1:]):S[l][p[0]]=re.sub(r' ([?!:»])','\u00a0\\1',v).replace('« ','«\u00a0') if l=='fr' else v
