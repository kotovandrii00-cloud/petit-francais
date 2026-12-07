"""Build the adapted course. Source PDFs stay outside the published repository."""
import json
from pathlib import Path

lessons = []
def L(title, ru, page, rule, pattern, rows):
    n = len(lessons) + 1
    examples = []
    for row in rows.strip().split('\n'):
        q, answer, translation = row.split('|')
        examples.append(dict(q=q, answers=answer.split(' / '), ru=translation))
    exercises = [dict(id=f'{n}-{i}', kind='gap', **e) for i, e in enumerate(examples)]
    for i, e in enumerate(examples[:2]):
        import re
        def full(a):
            s = re.sub(r'\s*\([^)]*\)', '', e['q'].replace('___', a))
            s = re.sub(r'\s+([.!?])', r'\1', s)
            return re.sub(r"([’'])\s+", r'\1', s).strip()
        exercises.append(dict(id=f'{n}-t{i}', kind='translate', q=e['ru'], answers=[full(a) for a in e['answers']], ru=e['ru']))
    # Common alternative wording for self-introduction is equally valid.
    if n == 1:
        exercises[-2]['answers'] += ['Je m’appelle Nicolas.']
    # This particular scan omits printed pp.104–105,118–121,148–149,152–153.
    pdf_page = page+2 if n <= 41 else (page if 43 <= n <= 46 else (page-4 if 49 <= n <= 59 else None))
    related_pdf_page = {42:106,47:146,48:146,60:144}.get(n)
    lessons.append(dict(id=n, title=title, ru=ru, page=page, pdfPage=pdf_page, relatedPdfPage=related_pdf_page, rule=rule, pattern=pattern, examples=examples[:3], exercises=exercises))

L('Se présenter', 'Знакомство и профессии', 8,
  'Во французском предложении нужен глагол. Чтобы представиться, используйте je suis или je m’appelle. Профессию после être обычно называют без артикля. Названия национальностей в роли прилагательных пишутся со строчной буквы.',
  'Je suis + имя / национальность / профессия', '''Je ___ Nicolas.|suis|Меня зовут Николя.
Je suis ___. (француз)|français|Я француз.
Je suis ___. (студентка)|étudiante|Я студентка.
Vous ___ italien ?|êtes|Вы итальянец?
Je m’___ Anna.|appelle|Меня зовут Анна.
Elle est ___. (врач)|médecin|Она врач.''')
L('Il est grand, elle est grande', 'Мужской и женский род прилагательных', 10,
  'Прилагательное согласуется с человеком или предметом. Часто женская форма получается добавлением -e: grand → grande. Если слово уже оканчивается на -e, форма обычно не меняется. Некоторые окончания особые: -ien → -ienne, -if → -ive.',
  'grand → grande · italien → italienne · actif → active', '''Marie est ___. (grand)|grande|Мари высокая.
Paul est ___. (petit)|petit|Поль невысокий.
Lucie est ___. (italien)|italienne|Люси итальянка.
Ma sœur est ___. (actif)|active|Моя сестра активная.
Elle est ___. (sympathique)|sympathique|Она приятная.
Il est ___. (français)|français|Он француз.''')
L('Ils sont grands', 'Множественное число прилагательных', 14,
  'Во множественном числе обычно добавляют -s. Для группы женщин используется женская форма + s; для смешанной группы — мужская. Прилагательные на -s или -x в мужском роде часто не меняются.',
  'grand → grands · grande → grandes', '''Les filles sont ___. (grand)|grandes|Девочки высокие.
Les garçons sont ___. (petit)|petits|Мальчики невысокие.
Elles sont ___. (italien)|italiennes|Они итальянки.
Ils sont ___. (français)|français|Они французы.
Mes amies sont ___. (actif)|actives|Мои подруги активные.
Ces livres sont ___. (nouveau)|nouveaux|Эти книги новые.''')
L('Être au présent', 'Глагол être: быть', 16,
  'Être — неправильный глагол: его формы нужно запомнить. Tu — обращение к одному близкому человеку, vous — вежливое обращение или несколько собеседников. On часто означает «мы», но требует формы est.',
  'je suis · tu es · il/elle/on est · nous sommes · vous êtes · ils/elles sont', '''Je ___ à Lyon.|suis|Я в Лионе.
Tu ___ prêt.|es|Ты готов.
Elle ___ professeure.|est|Она преподавательница.
Nous ___ ensemble.|sommes|Мы вместе.
Vous ___ ici.|êtes|Вы здесь.
Ils ___ contents.|sont|Они довольны.''')
L('Questions et négation', 'Вопросы и отрицание', 18,
  'Простой вопрос можно задать интонацией или оборотом est-ce que. В письменной речи отрицание окружает спрягаемый глагол: ne + глагол + pas. Перед гласной ne превращается в n’.',
  'Est-ce que + подлежащее + глагол ? · ne … pas', '''Je ne suis ___ fatigué.|pas|Я не устал.
Elle ___ est pas ici.|n’ / n'|Её здесь нет.
___ tu es français ?|Est-ce que|Ты француз?
Nous ___ sommes pas prêts.|ne|Мы не готовы.
Est-ce ___ vous êtes belge ?|que|Вы бельгиец?
Il n’est ___ médecin.|pas|Он не врач.''')
L('Parler, regarder, aimer', 'Значение глаголов на -er', 20,
  'Глаголы на -er описывают многие повседневные действия. После aimer можно поставить инфинитив другого глагола. Перед гласной je сокращается до j’. Для общего предпочтения используйте определённый артикль: aimer le café.',
  'J’aime + существительное / инфинитив', '''J’___ la musique. (aimer)|aime|Я люблю музыку.
Je ___ français. (parler)|parle|Я говорю по-французски.
Elle ___ un film. (regarder)|regarde|Она смотрит фильм.
J’aime ___. (танцевать)|danser|Я люблю танцевать.
Tu ___ à Paris. (habiter)|habites|Ты живёшь в Париже.
Nous aimons ___ café.|le|Мы любим кофе.''')
L('Les verbes en -er', 'Спряжение глаголов первой группы', 22,
  'У большинства глаголов на -er уберите -er и добавьте окончание лица. Формы je, tu, il и ils часто звучат одинаково, но пишутся по-разному. Aller не относится к этой модели.',
  'основа + e · es · e · ons · ez · ent', '''Je ___ le soir. (travailler)|travaille|Я работаю вечером.
Tu ___ une chanson. (écouter)|écoutes|Ты слушаешь песню.
Il ___ une table. (chercher)|cherche|Он ищет столик.
Nous ___ à Lyon. (habiter)|habitons|Мы живём в Лионе.
Vous ___ français. (parler)|parlez|Вы говорите по-французски.
Elles ___ ensemble. (danser)|dansent|Они танцуют вместе.''')
L('J’achète, nous achetons', 'Особенности глаголов на -er', 24,
  'У некоторых глаголов меняется основа: acheter → j’achète, appeler → j’appelle. У manger перед -ons сохраняется e, у commencer c превращается в ç. Это помогает сохранить произношение.',
  'acheter → achète / achetons · manger → mangeons', '''J’___ du pain. (acheter)|achète|Я покупаю хлеб.
Nous ___ tôt. (manger)|mangeons|Мы едим рано.
Nous ___ le cours. (commencer)|commençons|Мы начинаем урок.
Tu ___ ton ami. (appeler)|appelles|Ты звонишь другу.
Vous ___ la question. (répéter)|répétez|Вы повторяете вопрос.
Ils ___ du café. (acheter)|achètent|Они покупают кофе.''')
L('Je me lève', 'Возвратные глаголы', 26,
  'У возвратного глагола перед формой стоит местоимение me, te, se, nous, vous, se. Перед гласной me/te/se сокращаются. В отрицании ne стоит перед возвратным местоимением.',
  'je me · tu te · il se · nous nous · vous vous · ils se', '''Je ___ lave.|me|Я умываюсь.
Tu ___ couches tôt.|te|Ты ложишься рано.
Elle ___ habille.|s’ / s'|Она одевается.
Nous ___ levons.|nous|Мы встаём.
Vous ___ appelez comment ?|vous|Как вас зовут?
Ils ___ promènent.|se|Они гуляют.''')
L('Le nom et l’article', 'Существительные и род', 30,
  'Существительное лучше учить вместе с артиклем: un для мужского рода, une для женского. Окончание не всегда надёжно показывает род. Перед профессией с être артикль обычно не нужен, а при назывании предмета нужен.',
  'un livre · une table · un étudiant · une étudiante', '''C’est ___ livre.|un|Это книга.
C’est ___ table.|une|Это стол.
Il a ___ sœur.|une|У него есть сестра.
Elle a ___ frère.|un|У неё есть брат.
Voici ___ maison.|une|Вот дом.
C’est ___ problème.|un|Это проблема.''')
L('Des arbres, des fleurs', 'Множественное число существительных', 34,
  'Во множественном числе un/une заменяются на des. Обычно к существительному добавляется -s; -eau часто даёт -eaux, многие слова на -al — -aux. Слова на -s, -x, -z обычно не меняются.',
  'un livre → des livres · un journal → des journaux', '''Deux ___. (livre)|livres|Две книги.
Trois ___. (maison)|maisons|Три дома.
Des ___. (journal)|journaux|Газеты.
Des ___. (bateau)|bateaux|Лодки.
Deux ___. (pays)|pays|Две страны.
Des ___. (fleur)|fleurs|Цветы.''')
L('Un, une, des / le, la, les', 'Неопределённые и определённые артикли', 36,
  'Un/une/des вводят новый или неопределённый предмет. Le/la/les называют известный предмет или понятие вообще. Перед гласной le/la превращаются в l’. Во множественном числе определённый артикль — les для обоих родов.',
  'un café → le café · une école → l’école', '''J’ai ___ chien. (одну собаку)|un|У меня есть собака.
___ chien de Léa est petit.|Le|Собака Леа маленькая.
J’aime ___ musique.|la|Я люблю музыку.
___ enfants de Paul sont ici.|Les|Дети Поля здесь.
C’est ___ école. (одна школа)|une|Это школа.
J’aime ___ été.|l’ / l'|Я люблю лето.''')
L('Au, aux, du, des', 'Слияние предлогов и артиклей', 38,
  'À + le = au, à + les = aux; de + le = du, de + les = des. С la и l’ слияния нет: à la, à l’, de la, de l’. Эти формы обозначают, например, направление и происхождение.',
  'à + le → au · de + le → du · à + les → aux · de + les → des', '''Je vais ___ cinéma.|au|Я иду в кино.
Elle revient ___ marché.|du|Она возвращается с рынка.
Nous parlons ___ enfants. (à + les)|aux|Мы говорим с детьми.
Le sac ___ étudiants est ici. (de + les)|des|Сумка студентов здесь.
Il va ___ banque.|à la|Он идёт в банк.
Je reviens ___ école.|de l’ / de l'|Я возвращаюсь из школы.''')
L('Mon, ton, son', 'Притяжательные прилагательные', 40,
  'Притяжательное слово зависит от рода и числа предмета, которым владеют, а не от пола владельца. Mon/ma/mes — мой, ton/ta/tes — твой, son/sa/ses — его или её. Перед женским словом с гласной: mon amie.',
  'mon / ma / mes · notre / nos · votre / vos · leur / leurs', '''C’est ___ père. (мой)|mon|Это мой отец.
Voici ___ mère. (твоя)|ta|Вот твоя мать.
Ce sont ___ livres. (её)|ses|Это её книги.
C’est ___ amie. (моя)|mon|Это моя подруга.
Voilà ___ maison. (наша)|notre|Вот наш дом.
Ce sont ___ enfants. (их)|leurs|Это их дети.''')
L('Ce, cet, cette, ces', 'Указательные прилагательные', 42,
  'Ce ставится перед мужским существительным с согласной, cet — перед мужским с гласной или немым h. Cette — женская форма. Ces — множественное число для обоих родов.',
  'ce livre · cet homme · cette ville · ces livres', '''___ livre est intéressant.|Ce|Эта книга интересная.
___ maison est grande.|Cette|Этот дом большой.
___ homme est français.|Cet|Этот мужчина француз.
___ enfants sont calmes.|Ces|Эти дети спокойные.
___ école est près d’ici.|Cette|Эта школа недалеко отсюда.
___ appartement est petit.|Cet|Эта квартира маленькая.''')
L('Avoir et décrire un objet', 'Обладание и место прилагательного', 44,
  'Avoir + существительное выражает обладание. Большинство описательных прилагательных, особенно цвет и национальность, стоят после существительного. Частотные petit, grand, beau, bon обычно стоят перед ним.',
  'une petite voiture · une voiture rouge', '''J’___ une voiture.|ai|У меня есть машина.
Elle a une voiture ___. (rouge)|rouge|У неё красная машина.
C’est un ___ appartement. (petit)|petit|Это маленькая квартира.
Nous ___ un jardin.|avons|У нас есть сад.
Il a une ___ maison. (beau)|belle|У него красивый дом.
Vous ___ un vélo.|avez|У вас есть велосипед.''')
L('L’âge et le physique', 'Возраст и внешность', 46,
  'Возраст выражается с avoir: j’ai trente ans. Для волос и глаз используют avoir + les: elle a les yeux bleus. Прилагательное согласуется с yeux или cheveux, а не с человеком.',
  'avoir + число + ans · avoir les yeux / les cheveux + прилагательное', '''J’___ vingt ans.|ai|Мне двадцать лет.
Elle a les yeux ___. (bleu)|bleus|У неё голубые глаза.
Il a les cheveux ___. (noir)|noirs|У него чёрные волосы.
Nous ___ trente ans.|avons|Нам тридцать лет.
Quel âge ___-tu ?|as|Сколько тебе лет?
Ma sœur ___ dix ans.|a|Моей сестре десять лет.''')
L('J’ai faim, j’ai mal', 'Самочувствие и ощущения', 48,
  'По-французски голод, жажду, холод, жару и страх выражают с avoir: avoir faim/soif/froid/chaud/peur. О боли говорят avoir mal à + часть тела с определённым артиклем.',
  'avoir faim / soif · avoir mal à la tête / au dos', '''J’ai ___. (голод)|faim|Я голоден.
Tu as ___. (жажда)|soif|Ты хочешь пить.
Elle a mal ___ tête.|à la|У неё болит голова.
Il a mal ___ dos.|au|У него болит спина.
Nous avons ___. (холод)|froid|Нам холодно.
Les enfants ont ___. (страх)|peur|Детям страшно.''')
L('Avoir au présent', 'Глагол avoir: иметь', 50,
  'Avoir — неправильный глагол. Используйте его для обладания, возраста и ряда ощущений. В форме j’ai апостроф обязателен. Не путайте ils ont (у них есть) и ils sont (они являются).',
  'j’ai · tu as · il a · nous avons · vous avez · ils ont', '''J’___ un chat.|ai|У меня есть кот.
Tu ___ le temps.|as|У тебя есть время.
Elle ___ deux enfants.|a|У неё двое детей.
Nous ___ une question.|avons|У нас есть вопрос.
Vous ___ raison.|avez|Вы правы.
Ils ___ une idée.|ont|У них есть идея.''')
L('Pas le, pas de', 'Артикли при отрицании', 52,
  'После ne…pas неопределённые и частичные артикли обычно превращаются в de/d’: je n’ai pas de chat. Определённые артикли сохраняются: je n’aime pas le thé. После être un/une сохраняются: ce n’est pas un hôtel.',
  'un / une / des / du → pas de · le / la / les сохраняются', '''Je n’ai pas ___ voiture.|de|У меня нет машины.
Elle n’aime pas ___ café.|le|Она не любит кофе.
Nous n’avons pas ___ enfants.|d’ / d'|У нас нет детей.
Ce n’est pas ___ hôtel.|un|Это не отель.
Il ne boit pas ___ lait.|de|Он не пьёт молоко.
Je ne connais pas ___ voisins. (les)|les|Я не знаю соседей.''')
L('À, de, chez', 'Местоположение и происхождение', 56,
  'À обозначает местонахождение или направление, de — происхождение. Chez употребляется перед человеком, его именем или профессией. Près de — рядом с, loin de — далеко от.',
  'être à · venir de · aller chez quelqu’un · près de', '''Je suis ___ Paris.|à|Я в Париже.
Il vient ___ Rome.|de|Он из Рима.
Nous allons ___ le médecin.|chez|Мы идём к врачу.
Elle habite près ___ la gare.|de|Она живёт рядом с вокзалом.
Je suis ___ Léa.|chez|Я у Леа.
Le musée est loin ___ ici.|d’ / d'|Музей далеко отсюда.''')
L('En France, au Japon', 'Города и страны', 58,
  'Перед городом обычно à. Перед женской страной или страной, начинающейся с гласной, — en; перед мужской с согласной — au; перед множественным числом — aux. Для происхождения: de France, du Japon, des États-Unis.',
  'à Paris · en France · au Canada · aux États-Unis', '''Elle vit ___ France.|en|Она живёт во Франции.
Il travaille ___ Canada.|au|Он работает в Канаде.
Nous habitons ___ Lyon.|à|Мы живём в Лионе.
Ils vont ___ États-Unis.|aux|Они едут в США.
Je viens ___ Japon.|du|Я из Японии.
Elle habite ___ Italie.|en|Она живёт в Италии.''')
L('Dans, sur, sous', 'Предлоги места', 60,
  'Dans — внутри, sur — на поверхности, sous — под, devant — перед, derrière — позади, entre — между. Предлог обычно сопровождается существительным с артиклем.',
  'dans la boîte · sur la table · sous le lit', '''Le livre est ___ la table. (на)|sur|Книга на столе.
Le chat est ___ le lit. (под)|sous|Кот под кроватью.
La clé est ___ le sac. (внутри)|dans|Ключ в сумке.
Le jardin est ___ la maison. (за)|derrière|Сад за домом.
Paul est ___ la porte. (перед)|devant|Поль перед дверью.
La banque est ___ le café et la gare.|entre|Банк между кафе и вокзалом.''')
L('Il y a', 'Как сказать «есть»', 62,
  'Il y a сообщает о наличии чего-либо и не меняется во множественном числе. В отрицании: il n’y a pas de/d’. Вопрос: est-ce qu’il y a… ? Для описания уже названного предмета используйте il/elle est.',
  'Il y a + существительное · Il n’y a pas de + существительное', '''Il ___ un parc ici.|y a|Здесь есть парк.
Il y a trois ___. (магазин)|magasins|Есть три магазина.
Il n’y a pas ___ métro.|de|Здесь нет метро.
Est-ce qu’il ___ une banque ?|y a|Здесь есть банк?
Il n’___ a pas d’école.|y|Здесь нет школы.
Dans la chambre, il y ___ un lit.|a|В комнате есть кровать.''')
L('Qui est-ce ? Qu’est-ce que c’est ?', 'Называем людей и предметы', 64,
  'Qui est-ce ? спрашивает о человеке, qu’est-ce que c’est ? — о предмете. Ответ обычно начинается с c’est + имя или существительное с артиклем; перед множественным числом используйте ce sont.',
  'C’est un ami · Ce sont des livres · Ce n’est pas…', '''___ est-ce ? — C’est ma sœur.|Qui|Кто это? Это моя сестра.
Qu’est-ce que ___ ? — C’est une clé.|c’est|Что это? Это ключ.
___ sont mes amis.|Ce|Это мои друзья.
C’___ un musée.|est|Это музей.
Ce n’est ___ mon sac.|pas|Это не моя сумка.
C’est ___ amie de Paul.|une|Это подруга Поля.''')
L('C’est / il est', 'Представление и описание', 66,
  'C’est + существительное с артиклем называет человека или вещь. Il/elle est + прилагательное описывает их. Профессия без уточнения после il/elle est обычно без артикля: elle est médecin.',
  'C’est un médecin · Il est médecin · Il est gentil', '''___ un professeur.|C’est|Это преподаватель.
___ est sympathique. (он)|Il|Он приятный.
Elle est ___. (врач)|médecin|Она врач.
___ une grande ville.|C’est|Это большой город.
___ est grande. (она)|Elle|Она высокая.
___ sont mes voisins.|Ce|Это мои соседи.''')
L('C’est beau !', 'Общий комментарий', 68,
  'C’est + прилагательное в мужском единственном числе может оценивать ситуацию, действие или впечатление в целом. Il/elle est описывает конкретное существительное. C’est bon — это вкусно; il est bon — он хороший.',
  'C’est + beau / difficile / intéressant / cher', '''C’est ___. (красиво)|beau|Это красиво.
C’est ___. (дорого)|cher|Это дорого.
Apprendre le français, c’est ___. (интересно)|intéressant|Учить французский интересно.
C’est ___. (трудно)|difficile|Это трудно.
Ce gâteau, ___ est bon.|il|Этот пирог вкусный.
C’est ___. (легко)|facile|Это легко.''')
L('Les nombres et la date', 'Числа, даты и порядковые числительные', 72,
  'Числительные нужно учить вместе с произношением: vingt et un, soixante-dix, quatre-vingts. Перед датой ставится le: le deux mai, но le premier mai. Порядковые числительные обычно образуются с -ième.',
  '21 vingt et un · 80 quatre-vingts · premier / deuxième', '''21 s’écrit ___.|vingt et un|21 пишется vingt et un.
80 s’écrit ___.|quatre-vingts|80 пишется quatre-vingts.
70 s’écrit ___.|soixante-dix|70 пишется soixante-dix.
Le 1er mai : le ___ mai.|premier|Первое мая.
2e s’écrit ___.|deuxième|Второй.
Nous sommes le deux ___. (июнь)|juin|Сегодня второе июня.''')
L('Il est quelle heure ?', 'Который час', 76,
  'Время называют с il est. Для одного часа — une heure, для остальных — heures. Et quart — четверть, et demie — половина, moins le quart — без четверти. Для расписания используйте à + время.',
  'Il est deux heures et demie · Le train part à huit heures', '''Il est une ___.|heure|Сейчас час.
Il est deux ___ .|heures|Сейчас два часа.
Il est trois heures et ___. (половина)|demie|Сейчас половина четвёртого.
Il est midi et ___. (четверть)|quart|Сейчас четверть первого дня.
Le cours commence ___ neuf heures.|à|Урок начинается в девять.
Il est ___. (полночь)|minuit|Сейчас полночь.''')
L('Le temps et les saisons', 'Погода и времена года', 78,
  'Для погоды часто используется безличное il fait: il fait chaud/froid/beau. Pleuvoir и neiger имеют формы il pleut, il neige. С временами года: en été, en hiver, en automne, но au printemps.',
  'il fait beau · il pleut · en été · au printemps', '''Il fait ___. (холодно)|froid|Холодно.
Il ___. (идёт дождь)|pleut|Идёт дождь.
Il ___. (идёт снег)|neige|Идёт снег.
___ été, il fait chaud.|En|Летом жарко.
___ printemps, les fleurs poussent.|Au|Весной растут цветы.
En ___, il fait froid. (зима)|hiver|Зимой холодно.''')
L('Du, de la, de l’, des', 'Частичные артикли', 80,
  'Когда количество не уточняется, с неисчисляемым используют du/de la/de l’, а с множественным — des. Это характерно для еды и напитков. Для предпочтения вообще нужен определённый артикль: j’aime le pain.',
  'du pain · de la soupe · de l’eau · des fruits', '''Je mange ___ pain.|du|Я ем хлеб.
Elle boit ___ eau.|de l’ / de l'|Она пьёт воду.
Nous prenons ___ soupe.|de la|Мы едим суп.
Il achète ___ fruits.|des|Он покупает фрукты.
Tu bois ___ lait.|du|Ты пьёшь молоко.
J’aime ___ chocolat.|le|Я люблю шоколад.''')
L('Beaucoup de, un kilo de', 'Выражение количества', 82,
  'После количества обычно стоит de/d’ без артикля: un kilo de tomates, beaucoup d’eau. Также: un peu de, trop de, assez de. В отрицании количество часто выражается pas de.',
  'количество + de / d’ + существительное', '''Un kilo ___ pommes.|de|Килограмм яблок.
Beaucoup ___ eau.|d’ / d'|Много воды.
Une bouteille ___ lait.|de|Бутылка молока.
Un peu ___ sucre.|de|Немного сахара.
Trop ___ sel.|de|Слишком много соли.
Je n’ai pas ___ farine.|de|У меня нет муки.''')
L('Plus grand que', 'Сравнение признаков', 84,
  'Plus…que — более, moins…que — менее, aussi…que — такой же. Прилагательное продолжает согласовываться с существительным. Для bon сравнительная форма meilleur; для bien — mieux.',
  'plus / moins / aussi + прилагательное + que', '''Léa est plus grande ___ Paul.|que|Леа выше Поля.
Ce sac est ___ cher que l’autre. (менее)|moins|Эта сумка дешевле другой.
Il est ___ grand que moi. (такой же)|aussi|Он такого же роста, как я.
Ce café est ___. (лучше; bon)|meilleur|Этот кофе лучше.
Elle parle ___. (лучше; bien)|mieux|Она говорит лучше.
Cette rue est plus ___. (long)|longue|Эта улица длиннее.''')
L('Plus de, le plus', 'Количество и превосходная степень', 86,
  'Для сравнения количества: plus de, moins de, autant de + существительное + que. Превосходная степень: le/la/les plus или moins + прилагательное. Для bon: le meilleur, la meilleure.',
  'plus de livres que · la plus grande ville', '''Il a plus ___ livres que moi.|de|У него больше книг, чем у меня.
Elle a ___ de temps que moi. (столько же)|autant|У неё столько же времени, сколько у меня.
C’est ___ plus grande maison.|la|Это самый большой дом.
Ce sont ___ meilleurs amis.|les|Это лучшие друзья.
J’ai moins ___ travail.|de|У меня меньше работы.
C’est le ___ restaurant. (лучший)|meilleur|Это лучший ресторан.''')
L('Finir et grandir', 'Глаголы на -ir: модель finir', 90,
  'У регулярных глаголов второй группы во множественном числе появляется -iss-. Эта модель подходит для finir, choisir, grandir, réussir. Не все глаголы на -ir относятся к ней.',
  'finis · finis · finit · finissons · finissez · finissent', '''Je ___ mon travail. (finir)|finis|Я заканчиваю работу.
Tu ___ un livre. (choisir)|choisis|Ты выбираешь книгу.
Elle ___. (grandir)|grandit|Она растёт.
Nous ___ tôt. (finir)|finissons|Мы заканчиваем рано.
Vous ___. (réussir)|réussissez|Вы добиваетесь успеха.
Ils ___ un film. (choisir)|choisissent|Они выбирают фильм.''')
L('Partir, sortir, dormir', 'Глаголы на -ir: модель partir', 92,
  'У partir, sortir, dormir в единственном числе исчезает последняя согласная основы: je pars, je sors, je dors. Во множественном числе она возвращается. Окончания: -s, -s, -t, -ons, -ez, -ent.',
  'pars · pars · part · partons · partez · partent', '''Je ___ demain. (partir)|pars|Я уезжаю завтра.
Tu ___ bien. (dormir)|dors|Ты хорошо спишь.
Il ___ ce soir. (sortir)|sort|Он выходит сегодня вечером.
Nous ___ à huit heures. (partir)|partons|Мы уезжаем в восемь.
Vous ___ ici. (dormir)|dormez|Вы спите здесь.
Elles ___ ensemble. (sortir)|sortent|Они выходят вместе.''')
L('Écrire et lire', 'Глаголы на -re', 94,
  'У écrire в формах множественного числа появляется v: nous écrivons. У lire аналогичная смена основы: nous lisons. Учите основу единственного и множественного числа вместе.',
  'écris · écris · écrit · écrivons · écrivez · écrivent', '''J’___ une lettre. (écrire)|écris|Я пишу письмо.
Tu ___ un roman. (lire)|lis|Ты читаешь роман.
Elle ___ un message. (écrire)|écrit|Она пишет сообщение.
Nous ___ le journal. (lire)|lisons|Мы читаем газету.
Vous ___ vite. (écrire)|écrivez|Вы быстро пишете.
Ils ___ beaucoup. (lire)|lisent|Они много читают.''')
L('Savoir, connaître, croire, voir', 'Особые глаголы настоящего времени', 96,
  'Savoir — знать факт или уметь что-то делать; connaître — быть знакомым с человеком, местом или предметом. Voir — видеть, croire — верить или полагать. У этих глаголов особые основы.',
  'je sais / nous savons · je connais / nous connaissons', '''Je ___ nager. (savoir)|sais|Я умею плавать.
Tu ___ Paris. (connaître)|connais|Ты знаешь Париж.
Elle ___ la mer. (voir)|voit|Она видит море.
Nous ___ la réponse. (savoir)|savons|Мы знаем ответ.
Vous ___ cette personne. (connaître)|connaissez|Вы знаете этого человека.
Ils ___ cette histoire. (croire)|croient|Они верят этой истории.''')
L('Boire, prendre, venir', 'Глаголы с тремя основами', 98,
  'Boire, prendre и venir имеют разные основы в единственном числе, nous/vous и ils/elles. Например: je bois, nous buvons, ils boivent. Лучше запоминать эти три формы вместе.',
  'bois / buvons / boivent · prends / prenons / prennent · viens / venons / viennent', '''Je ___ de l’eau. (boire)|bois|Я пью воду.
Nous ___ du thé. (boire)|buvons|Мы пьём чай.
Ils ___ du café. (boire)|boivent|Они пьют кофе.
Tu ___ le bus. (prendre)|prends|Ты садишься на автобус.
Vous ___ demain. (venir)|venez|Вы приходите завтра.
Elles ___ le train. (prendre)|prennent|Они едут на поезде.''')
L('Vouloir, pouvoir, devoir', 'Хотеть, мочь, быть должным', 100,
  'После vouloir, pouvoir и devoir обычно идёт инфинитив без предлога. Эти глаголы выражают желание, возможность и обязанность. Вежливое je voudrais — отдельная полезная форма для просьб.',
  'vouloir / pouvoir / devoir + инфинитив', '''Je ___ partir. (vouloir)|veux|Я хочу уехать.
Tu ___ entrer. (pouvoir)|peux|Ты можешь войти.
Il ___ travailler. (devoir)|doit|Он должен работать.
Nous ___ apprendre. (vouloir)|voulons|Мы хотим учиться.
Vous ___ attendre. (pouvoir)|pouvez|Вы можете подождать.
Elles ___ venir. (devoir)|doivent|Они должны прийти.''')
L('Faire et dire', 'Делать и говорить', 102,
  'Faire используется с занятиями: faire du sport, faire la cuisine. У faire и dire особые формы vous faites и vous dites. Не образуйте их по модели обычных глаголов.',
  'fais · fais · fait · faisons · faites · font', '''Je ___ du sport. (faire)|fais|Я занимаюсь спортом.
Tu ___ la vérité. (dire)|dis|Ты говоришь правду.
Elle ___ la cuisine. (faire)|fait|Она готовит.
Nous ___ bonjour. (dire)|disons|Мы здороваемся.
Vous ___ un gâteau. (faire)|faites|Вы готовите пирог.
Ils ___ au revoir. (dire)|disent|Они прощаются.''')
L('Aller au présent', 'Глагол aller: идти и ехать', 104,
  'Aller спрягается неправильно, хотя оканчивается на -er. Направление обычно выражается с à или chez. В выражении ça va этот глагол описывает самочувствие и ход дел.',
  'vais · vas · va · allons · allez · vont', '''Je ___ à la gare.|vais|Я иду на вокзал.
Tu ___ au marché.|vas|Ты идёшь на рынок.
Elle ___ chez Paul.|va|Она идёт к Полю.
Nous ___ à Paris.|allons|Мы едем в Париж.
Vous ___ bien ?|allez|Как у вас дела?
Ils ___ à l’école.|vont|Они идут в школу.''')
L('Le futur proche', 'Ближайшее будущее', 108,
  'Ближайшее будущее образуется из aller в настоящем времени и инфинитива смыслового глагола. Спрягается только aller. Отрицание окружает форму aller: je ne vais pas partir.',
  'aller au présent + инфинитив', '''Je ___ manger.|vais|Я собираюсь поесть.
Tu vas ___. (уехать)|partir|Ты собираешься уехать.
Elle ___ travailler.|va|Она собирается работать.
Nous ___ visiter Lyon.|allons|Мы собираемся посетить Лион.
Vous allez ___. (читать)|lire|Вы собираетесь читать.
Ils ne vont ___ sortir.|pas|Они не собираются выходить.''')
L('J’ai parlé', 'Passé composé с avoir: глаголы на -er', 110,
  'Завершённое действие в прошлом часто выражают passé composé: avoir в настоящем + participe passé. У регулярных глаголов на -er причастие оканчивается на -é. Подлежащее само по себе не меняет причастие с avoir.',
  'avoir au présent + основа-é', '''J’ai ___. (parler)|parlé|Я поговорил.
Tu ___ regardé le film.|as|Ты посмотрел фильм.
Elle a ___ à Lyon. (travailler)|travaillé|Она поработала в Лионе.
Nous ___ mangé.|avons|Мы поели.
Vous avez ___. (danser)|dansé|Вы потанцевали.
Ils ___ écouté la radio.|ont|Они послушали радио.''')
L('J’ai vu, j’ai fait', 'Неправильные причастия passé composé', 112,
  'У многих глаголов причастие нужно запомнить: faire → fait, voir → vu, prendre → pris, lire → lu, écrire → écrit, avoir → eu, être → été. С вспомогательным avoir используйте его форму настоящего времени.',
  'avoir + fait / vu / pris / lu / écrit / eu / été', '''J’ai ___ un café. (prendre)|pris|Я выпил кофе.
Tu as ___ le livre. (lire)|lu|Ты прочитал книгу.
Elle a ___ Paris. (voir)|vu|Она увидела Париж.
Nous avons ___ un gâteau. (faire)|fait|Мы приготовили пирог.
Vous avez ___ un message. (écrire)|écrit|Вы написали сообщение.
Ils ont ___ de la chance. (avoir)|eu|Им повезло.''')
L('Elle est arrivée', 'Passé composé с être', 114,
  'Некоторые глаголы перемещения и изменения состояния используют être; возвратные глаголы тоже используют être. В простых конструкциях с aller, venir, arriver, partir причастие согласуется с подлежащим: arrivée, arrivés, arrivées. У ряда глаголов вспомогательный меняется в зависимости от употребления.',
  'être au présent + participe passé с согласованием', '''Elle est ___. (arriver)|arrivée|Она приехала.
Il est ___. (partir)|parti|Он уехал.
Elles sont ___. (aller)|allées|Они пошли.
Ils sont ___. (venir)|venus|Они пришли.
Marie ___ rentrée.|est|Мари вернулась домой.
Paul et Luc ___ arrivés.|sont|Поль и Люк приехали.''')
L('L’imparfait', 'Прошедшее: описание и привычки', 118,
  'Imparfait описывает фон, состояние или привычное действие в прошлом. Основа обычно берётся из nous настоящего времени без -ons. Исключение être: ét-. Окончания: -ais, -ais, -ait, -ions, -iez, -aient.',
  'nous parlons → je parlais · être → j’étais', '''Quand j’___ petit, je jouais ici. (être)|étais|Когда я был маленьким, я играл здесь.
Tu ___ à Lyon. (habiter)|habitais|Ты жил в Лионе.
Elle ___ souvent. (lire)|lisait|Она часто читала.
Nous ___ chaque jour. (travailler)|travaillions|Мы работали каждый день.
Vous ___ du sport. (faire)|faisiez|Вы занимались спортом.
Ils ___ un chien. (avoir)|avaient|У них была собака.''')
L('Le futur simple', 'Простое будущее время', 120,
  'Futur simple: инфинитив (у -re без последнего e) + ai, as, a, ons, ez, ont. У частотных глаголов особые основы: ser-, aur-, ir-, fer-, viendr-, pourr-, voudr-.',
  'parler + ai · être → serai · avoir → aurai · aller → irai', '''Demain, je ___. (travailler)|travaillerai|Завтра я буду работать.
Tu ___ à Paris. (aller)|iras|Ты поедешь в Париж.
Elle ___ prête. (être)|sera|Она будет готова.
Nous ___ le temps. (avoir)|aurons|У нас будет время.
Vous ___ demain. (venir)|viendrez|Вы придёте завтра.
Ils ___ un voyage. (faire)|feront|Они совершат путешествие.''')
L('Présent, passé, futur', 'Выбираем время по смыслу', 122,
  'Présent описывает настоящее и привычки. Passé composé — законченное событие. Imparfait — состояние или повторение в прошлом. Futur proche — намерение, futur simple — будущее. Временные слова помогают понять контекст.',
  'maintenant → présent · hier → passé · demain → futur', '''Maintenant, je ___ ici. (être)|suis|Сейчас я здесь.
Hier, j’___ travaillé.|ai|Вчера я поработал.
Demain, nous ___ partir. (futur proche)|allons|Завтра мы собираемся уехать.
Avant, elle ___ à Nice. (habiter, imparfait)|habitait|Раньше она жила в Ницце.
Demain, il ___ beau. (faire, futur simple)|fera|Завтра будет хорошая погода.
Hier, Paul est ___. (arriver)|arrivé|Вчера Поль приехал.''')
L('Depuis, pendant, il y a, dans', 'Предлоги времени', 126,
  'Depuis обозначает начатое раньше и продолжающееся действие. Pendant — длительность, il y a — «тому назад», dans — «через». С depuis для продолжающегося действия обычно используется настоящее время.',
  'depuis deux ans · pendant deux jours · il y a un an · dans une heure', '''J’habite ici ___ deux ans.|depuis|Я живу здесь уже два года.
Il est parti ___ trois jours. (три дня назад)|il y a|Он уехал три дня назад.
Nous partirons ___ une heure.|dans|Мы уедем через час.
J’ai travaillé ___ deux heures. (длительность)|pendant|Я проработал два часа.
Elle attend ___ midi.|depuis|Она ждёт с полудня.
Le train arrive ___ dix minutes.|dans|Поезд прибывает через десять минут.''')
L('Où, quand, comment, pourquoi', 'Вопросы о месте, времени и причине', 128,
  'Où — где или куда; quand — когда; comment — как; pourquoi — почему; combien — сколько. В нейтральном вопросе можно добавить est-ce que; в разговоре вопросительное слово часто ставят в конце.',
  'Où est-ce que tu habites ? · Tu habites où ?', '''___ habites-tu ? — À Lyon.|Où|Где ты живёшь? В Лионе.
___ pars-tu ? — Demain.|Quand|Когда ты уезжаешь? Завтра.
___ allez-vous ? — Bien.|Comment|Как у вас дела? Хорошо.
___ tu apprends le français ? — Pour voyager.|Pourquoi|Почему ты учишь французский? Чтобы путешествовать.
___ ça coûte ? — Dix euros.|Combien|Сколько это стоит? Десять евро.
___ est-ce que tu viens ? — En train.|Comment|Как ты приедешь? На поезде.''')
L('Qui et qu’est-ce que', 'Вопросы о людях и предметах', 130,
  'Qui спрашивает о человеке. Qu’est-ce que спрашивает о предмете или действии в роли дополнения. Qu’est-ce qui — вопрос о неодушевлённом подлежащем. После предлога для предмета используется quoi.',
  'Qui vient ? · Qu’est-ce que tu fais ? · À quoi penses-tu ?', '''___ vient ce soir ? — Paul.|Qui|Кто придёт вечером? Поль.
Qu’est-ce ___ tu lis ?|que|Что ты читаешь?
Qu’est-ce ___ se passe ?|qui|Что происходит?
Avec ___ travailles-tu ? — Avec Léa.|qui|С кем ты работаешь? С Леа.
À ___ penses-tu ? — À mon voyage.|quoi|О чём ты думаешь? О путешествии.
___ est-ce que tu invites ? — Marie.|Qui|Кого ты приглашаешь? Мари.''')
L('Rien, jamais, plus, personne', 'Разные виды отрицания', 132,
  'Ne…rien — ничего, ne…jamais — никогда, ne…plus — больше не, ne…personne — никого. Pas с ними обычно не добавляется. В passé composé rien/jamais/plus ставятся между вспомогательным и причастием, personne — обычно после причастия.',
  'ne … rien / jamais / plus / personne', '''Je ne vois ___. (никого)|personne|Я никого не вижу.
Il ne mange ___. (ничего)|rien|Он ничего не ест.
Elle ne fume ___. (больше не)|plus|Она больше не курит.
Nous ne sortons ___. (никогда)|jamais|Мы никогда не выходим.
Je n’ai ___ compris. (ничего)|rien|Я ничего не понял.
Il n’a vu ___. (никого)|personne|Он никого не видел.''')
L('La négation au passé composé', 'Вопросы и отрицание в прошлом', 134,
  'В passé composé ne…pas окружает вспомогательный avoir или être: je n’ai pas mangé. При инверсии подлежащее соединяется с вспомогательным: avez-vous mangé ? Причастие остаётся после него.',
  'ne + avoir/être + pas + participe passé', '''Je n’ai ___ mangé.|pas|Я не поел.
Elle ___ est pas sortie.|n’ / n'|Она не вышла.
___-vous compris ?|Avez|Вы поняли?
Il n’___ pas travaillé.|a|Он не работал.
Est-ce que tu ___ venu ?|es|Ты пришёл?
Nous ne ___ pas partis.|sommes|Мы не уехали.''')
L('Le pronom en', 'Местоимение en', 138,
  'En заменяет дополнение с de, частичным артиклем или количеством. Обычно стоит перед спрягаемым глаголом; перед инфинитивом — если относится к нему. При количестве само число или мера сохраняется: j’en ai deux.',
  'du pain → j’en mange · trois livres → j’en ai trois', '''Tu veux du café ? — Oui, j’___ veux.|en|Хочешь кофе? Да, хочу.
Tu as deux livres ? — Oui, j’___ ai deux.|en|У тебя две книги? Да, две.
Elle ___ parle. (de son voyage)|en|Она об этом говорит.
Nous n’___ avons pas. (de pain)|en|У нас его нет.
Je vais ___ acheter. (du lait)|en|Я собираюсь купить молока.
Vous ___ prenez combien ? (des pommes)|en|Сколько яблок вы берёте?''')
L('Le pronom y', 'Местоимение y', 140,
  'Y заменяет место, часто введённое à, dans, chez или en, а также à + неодушевлённое понятие. Обычно стоит перед спрягаемым глаголом. Для à + человек часто нужно lui/leur или ударное местоимение.',
  'à Paris → j’y vais · à ce projet → j’y pense', '''Tu vas à Lyon ? — Oui, j’___ vais.|y|Ты едешь в Лион? Да.
Elle ___ habite. (en France)|y|Она там живёт.
Nous ___ sommes. (dans le jardin)|y|Мы там.
Je vais ___ aller. (à la banque)|y|Я собираюсь туда пойти.
Vous ___ pensez. (à ce problème)|y|Вы об этом думаете.
Ils n’___ vont pas. (au cinéma)|y|Они туда не идут.''')
L('Le, la, les', 'Прямые местоимения дополнения', 142,
  'Le/la/les заменяют прямое дополнение без предлога. Перед гласной le и la превращаются в l’. Me/te/nous/vous тоже могут быть прямыми дополнениями. Местоимение стоит перед глаголом, к которому относится.',
  'Je vois Paul → Je le vois · Je vois Léa → Je la vois', '''Je ___ vois. (Paul)|le|Я его вижу.
Tu ___ connais. (Marie)|la|Ты её знаешь.
Nous ___ regardons. (les photos)|les|Мы их смотрим.
Elle ___ aime. (ce livre)|l’ / l'|Она его любит.
Je vais ___ lire. (le journal)|le|Я собираюсь его прочитать.
Vous ne ___ voyez pas. (les enfants)|les|Вы их не видите.''')
L('Lui et leur', 'Косвенные местоимения дополнения', 144,
  'Lui заменяет à + одному человеку (мужчине или женщине), leur — à + нескольким людям. Употребляется, например, с parler à, téléphoner à, écrire à. Не все конструкции с à заменяются так: после penser à человеку нужно ударное местоимение.',
  'parler à Paul / à Léa → lui parler · parler aux amis → leur parler', '''Je ___ parle. (à Paul)|lui|Я с ним разговариваю.
Elle ___ écrit. (à ses parents)|leur|Она им пишет.
Nous ___ téléphonons. (à Léa)|lui|Мы ей звоним.
Tu ___ donnes un livre. (aux enfants)|leur|Ты даёшь им книгу.
Vous allez ___ répondre. (à Marie)|lui|Вы собираетесь ей ответить.
Ils ne ___ parlent pas. (à leurs voisins)|leur|Они с ними не разговаривают.''')
L('Moi, toi, lui', 'Ударные местоимения', 146,
  'Moi, toi, lui, elle, nous, vous, eux, elles используются после предлогов, для акцента и в коротком ответе. После c’est: c’est moi. После avec, pour, chez тоже нужна ударная форма.',
  'moi · toi · lui · elle · nous · vous · eux · elles', '''C’est ___. (я)|moi|Это я.
Je viens avec ___. (ты)|toi|Я приду с тобой.
Ce cadeau est pour ___. (он)|lui|Этот подарок для него.
Nous allons chez ___. (они, мужчины)|eux|Мы идём к ним.
___ aussi, elle parle français. (она)|Elle|Она тоже говорит по-французски.
Qui vient ? — ___. (мы)|Nous|Кто придёт? Мы.''')
L('Qui et que : les relatifs', 'Относительные местоимения qui и que', 148,
  'Qui заменяет подлежащее придаточного предложения; que — прямое дополнение. Перед гласной que превращается в qu’, а qui сохраняется. Выбирайте форму по роли слова в придаточном, а не по тому, человек это или предмет.',
  'le livre qui est ici · le livre que je lis', '''C’est le livre ___ je lis.|que|Это книга, которую я читаю.
La femme ___ parle est médecin.|qui|Женщина, которая говорит, — врач.
Voici le film ___ il aime.|qu’ / qu'|Вот фильм, который он любит.
Le train ___ arrive vient de Lyon.|qui|Поезд, который прибывает, идёт из Лиона.
La maison ___ nous visitons est belle.|que|Дом, который мы осматриваем, красивый.
J’ai un ami ___ habite ici.|qui|У меня есть друг, который здесь живёт.''')

vocab_raw = [
('Вежливость','Les usages et la politesse',6,'bonjour=здравствуйте;bonsoir=добрый вечер;salut=привет;au revoir=до свидания;merci=спасибо;s’il vous plaît=пожалуйста;excusez-moi=извините;enchanté=очень приятно;à bientôt=до скорого;bienvenue=добро пожаловать'),
('Семья','La famille',14,'le père=отец;la mère=мать;le frère=брат;la sœur=сестра;les parents=родители;le fils=сын;la fille=дочь;le mari=муж;la femme=жена;les enfants=дети'),
('Чувства','L’amour et les émotions',18,'aimer=любить;être heureux=быть счастливым;être triste=грустить;la joie=радость;la peur=страх;la colère=гнев;sourire=улыбаться;pleurer=плакать;un ami=друг;la tendresse=нежность'),
('Характер','Le caractère',24,'gentil=добрый;calme=спокойный;timide=застенчивый;bavard=разговорчивый;généreux=щедрый;sérieux=серьёзный;optimiste=оптимистичный;patient=терпеливый;sympathique=приятный;nerveux=нервный'),
('Общение','La communication',28,'parler=говорить;écouter=слушать;demander=спрашивать;répondre=отвечать;une question=вопрос;une réponse=ответ;expliquer=объяснять;comprendre=понимать;répéter=повторять;raconter=рассказывать'),
('Тело','Le corps et les mouvements',34,'la tête=голова;le bras=рука;la main=кисть руки;la jambe=нога;le pied=стопа;le dos=спина;les yeux=глаза;la bouche=рот;le nez=нос;les cheveux=волосы'),
('Здоровье','La santé',38,'le médecin=врач;la pharmacie=аптека;un médicament=лекарство;la douleur=боль;être malade=болеть;avoir mal=испытывать боль;la fièvre=повышенная температура;la fatigue=усталость;se reposer=отдыхать;guérir=выздоравливать'),
('Внешность','La description physique',42,'grand=высокий;petit=невысокий;mince=стройный;blond=светловолосый;brun=темноволосый;beau=красивый;jeune=молодой;vieux=старый;les yeux bleus=голубые глаза;les cheveux longs=длинные волосы'),
('Одежда','Les vêtements et la mode',46,'une chemise=рубашка;un pantalon=брюки;une robe=платье;une jupe=юбка;un manteau=пальто;des chaussures=обувь;un pull=свитер;un chapeau=шляпа;une veste=куртка;une écharpe=шарф'),
('Дом','La maison et le logement',52,'la maison=дом;un appartement=квартира;la cuisine=кухня;la chambre=спальня;le salon=гостиная;la fenêtre=окно;la porte=дверь;la salle de bains=ванная комната;le jardin=сад;le loyer=арендная плата'),
('Распорядок дня','Les activités quotidiennes',58,'se réveiller=просыпаться;se lever=вставать;se laver=умываться;s’habiller=одеваться;prendre le petit déjeuner=завтракать;travailler=работать;rentrer=возвращаться домой;dîner=ужинать;se coucher=ложиться спать;dormir=спать'),
('Продукты','Les produits alimentaires',64,'le pain=хлеб;le lait=молоко;le fromage=сыр;la viande=мясо;le poisson=рыба;une pomme=яблоко;une tomate=помидор;une carotte=морковь;le beurre=сливочное масло;un œuf=яйцо'),
('Покупки','Faire les courses',72,'acheter=покупать;le prix=цена;un magasin=магазин;le marché=рынок;la caisse=касса;payer=платить;un kilo=килограмм;une bouteille=бутылка;un paquet=пачка;un morceau=кусок'),
('Кухня и еда','La cuisine et les repas',76,'le petit déjeuner=завтрак;le déjeuner=обед;le dîner=ужин;une assiette=тарелка;un verre=стакан;une fourchette=вилка;un couteau=нож;une cuillère=ложка;cuire=готовить на огне;une recette=рецепт'),
('Время','Le temps qui passe',80,'aujourd’hui=сегодня;demain=завтра;hier=вчера;le matin=утро;le soir=вечер;une semaine=неделя;un mois=месяц;une année=год;le printemps=весна;un rendez-vous=назначенная встреча'),
('Учёба','L’école et l’enseignement',86,'une école=школа;un cours=урок;un professeur=преподаватель;un étudiant=студент;un cahier=тетрадь;un exercice=упражнение;apprendre=учить;un examen=экзамен;un diplôme=диплом;une université=университет'),
('Профессии','Les professions',90,'un médecin=врач;un ingénieur=инженер;un vendeur=продавец;un serveur=официант;un avocat=адвокат;un journaliste=журналист;un infirmier=медбрат;un boulanger=пекарь;un employé=сотрудник;un métier=профессия'),
('Технологии','La technologie et les médias',94,'un ordinateur=компьютер;un écran=экран;un clavier=клавиатура;une souris=компьютерная мышь;un téléphone=телефон;un message=сообщение;un courriel=электронное письмо;un site=сайт;une imprimante=принтер;le journal=газета'),
('Деньги','L’argent et la banque',98,'l’argent=деньги;une banque=банк;un compte=счёт;une carte bancaire=банковская карта;un billet=купюра;une pièce=монета;retirer=снимать деньги;économiser=экономить;dépenser=тратить;un salaire=зарплата'),
('Услуги','La poste et les services',104,'la poste=почта;une lettre=письмо;un timbre=марка;un colis=посылка;une adresse=адрес;envoyer=отправлять;recevoir=получать;un formulaire=бланк;la mairie=мэрия;une signature=подпись'),
('Страны','La géographie et les nationalités',108,'la France=Франция;français=французский;un pays=страна;une ville=город;une île=остров;la mer=море;une montagne=гора;le nord=север;le sud=юг;une frontière=граница'),
('Погода','La météo',114,'le soleil=солнце;la pluie=дождь;la neige=снег;le vent=ветер;un nuage=облако;il fait chaud=жарко;il fait froid=холодно;il pleut=идёт дождь;il neige=идёт снег;un orage=гроза'),
('Город и природа','La ville et la campagne',118,'une rue=улица;une place=площадь;un parc=парк;un village=деревня;une ferme=ферма;un arbre=дерево;une rivière=река;une forêt=лес;un pont=мост;un quartier=район'),
('Направления','Les directions',122,'à droite=направо;à gauche=налево;tout droit=прямо;près de=рядом с;loin de=далеко от;en face de=напротив;tourner=поворачивать;traverser=переходить;continuer=продолжать;un carrefour=перекрёсток'),
('Транспорт','Les transports',126,'le train=поезд;le bus=автобус;le métro=метро;une voiture=машина;un vélo=велосипед;un avion=самолёт;la gare=вокзал;un billet=билет;un arrêt=остановка;un trajet=маршрут'),
('Путешествия','Le tourisme et les voyages',130,'voyager=путешествовать;les vacances=каникулы;une valise=чемодан;un passeport=паспорт;un hôtel=отель;réserver=бронировать;un guide=путеводитель;une carte=карта;un départ=отправление;une arrivée=прибытие'),
('Досуг и спорт','Les loisirs et les sports',136,'une promenade=прогулка;le sport=спорт;le football=футбол;le tennis=теннис;nager=плавать;courir=бегать;jouer=играть;un jeu=игра;le jardinage=садоводство;la pêche=рыбалка'),
('Искусство','Les arts et les spectacles',142,'un musée=музей;un cinéma=кинотеатр;un théâtre=театр;un film=фильм;une chanson=песня;un concert=концерт;un tableau=картина;un artiste=художник;un spectacle=представление;un livre=книга'),
]
vocabulary=[]
for i,(ru,title,page,words) in enumerate(vocab_raw):
    vocabulary.append(dict(id=i+1,title=title,ru=ru,page=page,words=[dict(id=f'v{i+1}-{j}',fr=w.split('=')[0],ru=w.split('=')[1]) for j,w in enumerate(words.split(';'))]))

# Explicit stems and forms avoid deriving irregular conjugations from spelling.
verbs=[]
def V(inf,ru,present,pp,imp,future,aux='avoir'):
    verbs.append(dict(inf=inf,ru=ru,present=present.split(','),pp=pp,imp=imp,future=future,aux=aux))
V('être','быть','suis,es,est,sommes,êtes,sont','été','ét','ser')
V('avoir','иметь','ai,as,a,avons,avez,ont','eu','av','aur')
V('aller','идти, ехать','vais,vas,va,allons,allez,vont','allé','all','ir','être')
V('faire','делать','fais,fais,fait,faisons,faites,font','fait','fais','fer')
V('dire','говорить','dis,dis,dit,disons,dites,disent','dit','dis','dir')
V('venir','приходить','viens,viens,vient,venons,venez,viennent','venu','ven','viendr','être')
V('prendre','брать','prends,prends,prend,prenons,prenez,prennent','pris','pren','prendr')
V('boire','пить','bois,bois,boit,buvons,buvez,boivent','bu','buv','boir')
V('pouvoir','мочь','peux,peux,peut,pouvons,pouvez,peuvent','pu','pouv','pourr')
V('vouloir','хотеть','veux,veux,veut,voulons,voulez,veulent','voulu','voul','voudr')
V('devoir','быть должным','dois,dois,doit,devons,devez,doivent','dû','dev','devr')
V('savoir','знать, уметь','sais,sais,sait,savons,savez,savent','su','sav','saur')
V('connaître','быть знакомым','connais,connais,connaît,connaissons,connaissez,connaissent','connu','connaiss','connaîtr')
V('voir','видеть','vois,vois,voit,voyons,voyez,voient','vu','voy','verr')
V('croire','верить','crois,crois,croit,croyons,croyez,croient','cru','croy','croir')
V('lire','читать','lis,lis,lit,lisons,lisez,lisent','lu','lis','lir')
V('écrire','писать','écris,écris,écrit,écrivons,écrivez,écrivent','écrit','écriv','écrir')
V('partir','уезжать','pars,pars,part,partons,partez,partent','parti','part','partir','être')
V('sortir','выходить (без прямого дополнения)','sors,sors,sort,sortons,sortez,sortent','sorti','sort','sortir','être')
V('dormir','спать','dors,dors,dort,dormons,dormez,dorment','dormi','dorm','dormir')
V('finir','заканчивать','finis,finis,finit,finissons,finissez,finissent','fini','finiss','finir')
V('choisir','выбирать','choisis,choisis,choisit,choisissons,choisissez,choisissent','choisi','choisiss','choisir')
V('grandir','расти','grandis,grandis,grandit,grandissons,grandissez,grandissent','grandi','grandiss','grandir')
V('réussir','добиваться успеха','réussis,réussis,réussit,réussissons,réussissez,réussissent','réussi','réussiss','réussir')
for inf,ru in [('parler','говорить'),('aimer','любить'),('regarder','смотреть'),('écouter','слушать'),('travailler','работать'),('habiter','жить'),('danser','танцевать'),('chercher','искать'),('arriver','прибывать'),('rester','оставаться'),('visiter','посещать')]:
    stem=inf[:-2]
    V(inf,ru,','.join(stem+e for e in ['e','es','e','ons','ez','ent']),stem+'é',stem,inf,'être' if inf in ['arriver','rester'] else 'avoir')
V('acheter','покупать','achète,achètes,achète,achetons,achetez,achètent','acheté','achet','achèter')
V('appeler','звать, звонить','appelle,appelles,appelle,appelons,appelez,appellent','appelé','appel','appeller')
V('manger','есть','mange,manges,mange,mangeons,mangez,mangent','mangé','mange','manger')
V('commencer','начинать','commence,commences,commence,commençons,commencez,commencent','commencé','commenç','commencer')

dialogues=[
 dict(title='Premiers contacts',ru='Знакомимся',lesson=1,page=14,lines=[['Bonjour ! Vous êtes français ?','Здравствуйте! Вы француз?'],['Non, je suis italien. Et vous ?','Нет, я итальянец. А вы?'],['Je suis ukrainienne. Je m’appelle Olena.','Я украинка. Меня зовут Олена.'],['Enchanté ! Moi, c’est Marco.','Очень приятно! Я Марко.'],['Vous habitez à Paris ?','Вы живёте в Париже?'],['Oui, je suis étudiant ici.','Да, я здесь учусь.']],tasks=[['Как зовут мужчину?','Marco'],['Какая у него национальность? Напишите по-французски.','italien']]),
 dict(title='En ville',ru='Ищем дорогу',lesson=5,page=34,lines=[['Excusez-moi, je cherche la gare.','Извините, я ищу вокзал.'],['Continuez tout droit, puis tournez à gauche.','Идите прямо, затем поверните налево.'],['C’est loin d’ici ?','Это далеко отсюда?'],['Non, la gare est près de la banque.','Нет, вокзал рядом с банком.'],['Je peux y aller à pied ?','Я могу дойти пешком?'],['Oui, il faut cinq minutes.','Да, нужно пять минут.']],tasks=[['Où est la gare ? Elle est près de la ___.','banque'],['Сколько минут нужно идти? Напишите словом.','cinq']]),
 dict(title='Au restaurant',ru='В ресторане',lesson=10,page=58,lines=[['Bonjour, une table pour deux, s’il vous plaît.','Здравствуйте, столик на двоих, пожалуйста.'],['Bien sûr. Vous voulez la carte ?','Конечно. Хотите меню?'],['Oui, merci. Je voudrais du poisson.','Да, спасибо. Я хотел бы рыбу.'],['Et comme boisson ?','А что будете пить?'],['Une bouteille d’eau, s’il vous plaît.','Бутылку воды, пожалуйста.'],['Très bien. Je vous apporte ça.','Хорошо. Сейчас принесу.']],tasks=[['Combien de personnes ? Напишите словом.','deux'],['Quel plat ? Du ___.','poisson']]),
 dict(title='Une invitation',ru='Приглашаем в гости',lesson=12,page=66,lines=[['Tu veux venir chez nous samedi ?','Хочешь прийти к нам в субботу?'],['Avec plaisir ! À quelle heure ?','С удовольствием! В котором часу?'],['À huit heures. Nous allons préparer le dîner.','В восемь. Мы собираемся приготовить ужин.'],['Je peux apporter un gâteau ?','Я могу принести пирог?'],['Oui, merci ! Ma sœur sera là aussi.','Да, спасибо! Моя сестра тоже будет.'],['D’accord, à samedi !','Договорились, до субботы!']],tasks=[['Quel jour ?','samedi'],['Qu’est-ce que l’invité peut apporter ? Un ___.','gâteau']]),
 dict(title='Un voyage en train',ru='Планируем поездку',lesson=7,page=42,lines=[['Nous allons à Nantes ce week-end.','На выходных мы едем в Нант.'],['Vous prenez la voiture ?','Вы поедете на машине?'],['Non, nous allons prendre le train.','Нет, мы собираемся поехать на поезде.'],['À quelle heure partez-vous ?','В котором часу вы отправляетесь?'],['À neuf heures, samedi matin.','В девять утра в субботу.'],['Bon voyage !','Хорошей поездки!']],tasks=[['Quelle ville ?','Nantes'],['Quel transport ? Le ___.','train']]),
 dict(title='Souvenirs de vacances',ru='Вспоминаем отпуск',lesson=21,page=114,lines=[['Quand j’étais petit, je passais l’été à la mer.','Когда я был маленьким, я проводил лето на море.'],['Tu y allais avec ta famille ?','Ты ездил туда с семьёй?'],['Oui. Nous jouions sur la plage chaque jour.','Да. Мы каждый день играли на пляже.'],['Et l’année dernière ?','А в прошлом году?'],['Je suis allé en Bretagne avec des amis.','Я ездил в Бретань с друзьями.'],['Nous avons visité de petits villages.','Мы посетили маленькие деревни.']],tasks=[['Où jouaient-ils ? Sur la ___.','plage'],['Quelle région a-t-il visitée ? La ___.','Bretagne']]),
]

data=dict(lessons=lessons,vocabulary=vocabulary,verbs=verbs,dialogues=dialogues,
    blocks=[dict(title='Первые фразы',range=[1,9],note='Знакомство, être и глаголы на -er'),dict(title='Люди и вещи',range=[10,20],note='Артикли, принадлежность и avoir'),dict(title='Мир вокруг',range=[21,27],note='Место, описание и il y a'),dict(title='Время и количество',range=[28,34],note='Числа, погода, еда и сравнение'),dict(title='Глаголы в настоящем',range=[35,42],note='Основные модели спряжения'),dict(title='Прошлое и будущее',range=[43,49],note='Passé composé, imparfait и futur'),dict(title='Точность речи',range=[50,54],note='Вопросы, время и отрицание'),dict(title='Связная речь',range=[55,60],note='Местоимения и относительные предложения')])
out=Path(__file__).resolve().parents[1]/'dist'/'content.json'
out.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
print(f'{len(lessons)} lessons, {sum(len(x["exercises"]) for x in lessons)} exercises, {sum(len(x["words"]) for x in vocabulary)} words, {len(verbs)} verbs, {len(dialogues)} dialogues')
