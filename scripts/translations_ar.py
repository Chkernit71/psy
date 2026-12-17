"""Arabic copy and a strict HTML localizer shared by every page template."""
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit
from guide_content import GUIDE_SLUG, GUIDE_TRANSLATIONS

AR_ROUTES = {
    GUIDE_SLUG: 'ar-' + GUIDE_SLUG,
    'index.html': 'ar.html',
    'departments.html': 'ar-departments.html',
    'afaf-loudini.html': 'ar-afaf-loudini.html',
    'articles.html': 'ar-articles.html',
    'localisation.html': 'ar-localisation.html',
    'confidentialite.html': 'ar-confidentialite.html',
    '404.html': 'ar-404.html',
}

AR_META = {
    GUIDE_SLUG: (GUIDE_TRANSLATIONS['Psy à Casa : comment choisir un psychologue à Casablanca ?'], 'كيف تختار أخصائياً نفسياً بالدار البيضاء؟ معلومات عن التكوين والأسئلة والتعرفة التي يجب تأكيدها والوصول إلى المعاريف والاستعداد للموعد الأول.'),
    'index.html': ('أخصائية نفسية بالدار البيضاء المعاريف | Afaf Loudini', 'Afaf Loudini أخصائية نفسية في المعاريف بالدار البيضاء. استشارات للأطفال والمراهقين والبالغين والأزواج والأسرة، في العيادة أو عن بُعد، بموعد مسبق.'),
    'departments.html': ('الاستشارات النفسية بالدار البيضاء | Afaf Loudini', 'استشارات نفسية بالدار البيضاء مع Afaf Loudini للأطفال والمراهقين والبالغين والأزواج والأسرة، وجلسات عبر الاتصال المرئي.'),
    'afaf-loudini.html': ('Afaf Loudini، أخصائية نفسية إكلينيكية بالدار البيضاء', 'تعرّف على مسار Afaf Loudini ومجالات مواكبتها النفسية في المعاريف بالدار البيضاء، وعلى مراجعها وتدخلاتها المنشورة.'),
    'articles.html': ('التدخلات واللقاءات الإعلامية | Afaf Loudini', 'حوارات ومؤتمرات وتدخلات Afaf Loudini في L’ODJ و2M وSUP’RH ولقاءات للتوعية بالصحة النفسية.'),
    'localisation.html': ('عيادة علم النفس بالمعاريف، الدار البيضاء | Afaf Loudini', 'تواصل مع Afaf Loudini على +212 610 09 86 45. العيادة في 305 شارع بئر أنزران، روماندي 2، برج الرياض، المعاريف، الدار البيضاء.'),
    'confidentialite.html': ('التواصل والخصوصية | عيادة Afaf Loudini', 'معلومات عن عيادة Afaf Loudini والتواصل والخدمات الخارجية المستخدمة في الموقع: واتساب وخرائط Google وGoogle Fonts وGitHub Pages.'),
    '404.html': ('الصفحة غير موجودة | Afaf Loudini', 'العودة إلى موقع عيادة Afaf Loudini، أخصائية نفسية إكلينيكية بالدار البيضاء.'),
}

AR = {
    "Accueil": "الرئيسية",
    "Accompagnements": "الاستشارات",
    "Votre psychologue": "عن الأخصائية",
    "Interventions": "التدخلات",
    "Le cabinet": "العيادة",
    "Aller au contenu": "انتقل إلى المحتوى",
    "Cabinet de psychologie · Casablanca": "عيادة علم النفس · الدار البيضاء",
    "Choix de langue": "اختيار اللغة",
    "Appeler le cabinet": "الاتصال بالعيادة",
    "Nous appeler :": "اتصل بنا:",
    "Afaf Loudini — Accueil": "Afaf Loudini — الرئيسية",
    "Psychologue clinicienne": "أخصائية نفسية إكلينيكية",
    "Menu": "القائمة",
    "Navigation principale": "التنقل الرئيسي",
    "Prendre rendez-vous": "طلب موعد",
    "Un espace pour être écouté.": "مساحة تجد فيها من ينصت إليك.",
    "Un temps pour avancer, à votre rythme.": "وقت للتقدم وفق إيقاعك الخاص.",
    "305, boulevard Bir Anzarane": "305، شارع بئر أنزران",
    "Romandie 2, Tour Ryad, appartement 1": "روماندي 2، برج الرياض، شقة 1",
    "Maârif, Casablanca 20104": "المعاريف، الدار البيضاء 20104",
    "Casablanca 20104": "الدار البيضاء 20104",
    "Obtenir l’itinéraire": "عرض مسار الوصول",
    "Restons en contact": "لنبقَ على تواصل",
    "Consultations sur rendez-vous": "الاستقبال بموعد مسبق",
    "Confidentialité": "الخصوصية",
    "Contact & accès": "التواصل والوصول",
    "LE PREMIER PAS": "الخطوة الأولى",
    "Et si l’on prenait": "ماذا لو أخذنا",
    "le temps d’en parler ?": "الوقت للحديث؟",
    "Contactez le cabinet pour convenir d’un premier rendez-vous.": "تواصل مع العيادة للاتفاق على موعد أول.",
    "Consultation individuelle": "استشارة فردية",
    "Un temps pour vous": "وقت مخصص لك",
    "Enfants, adolescents et adultes : un espace pour mettre des mots sur ce qui vous préoccupe et explorer votre histoire, à votre rythme.": "للأطفال والمراهقين والبالغين: مساحة للتعبير عما يشغلك واستكشاف قصتك، وفق إيقاعك الخاص.",
    "Thérapie de couple à Casablanca": "مواكبة الأزواج بالدار البيضاء",
    "Retrouver le dialogue": "استعادة الحوار",
    "Un accompagnement pour aborder les difficultés de communication, les tensions et les questions qui traversent la relation.": "مواكبة للحديث عن صعوبات التواصل والتوترات والتساؤلات التي تمر بها العلاقة.",
    "Consultation familiale à Casablanca": "استشارة أسرية بالدار البيضاء",
    "Comprendre les liens": "فهم الروابط",
    "Des consultations avec la famille ou un proche lorsque leur présence peut aider à comprendre les difficultés rencontrées.": "استشارات مع الأسرة أو أحد المقربين عندما يمكن لحضورهم أن يساعد في فهم الصعوبات المطروحة.",
    "Psychologue en ligne à Casablanca": "استشارة نفسية عبر الإنترنت بالدار البيضاء",
    "Garder le lien": "الحفاظ على التواصل",
    "Des consultations en ligne, en visioconférence, avec Afaf Loudini. Les modalités et la pertinence de ce format sont à convenir directement avec le cabinet.": "استشارات مع Afaf Loudini عبر الاتصال المرئي. تُناقش طريقة تنظيم هذا النوع من الاستشارة ومدى ملاءمته مباشرة مع العيادة.",
    "Groupes de parole · jeunes": "مجموعات حوار للشباب",
    "Faire place à la parole": "إتاحة مساحة للكلام",
    "Des échanges pour les collégiens et lycéens autour des relations, du harcèlement, des addictions et des difficultés scolaires.": "حوارات لتلاميذ الإعدادي والثانوي حول العلاقات والتنمر والإدمان والصعوبات الدراسية.",
    "Groupes & organisations": "المجموعات والمؤسسات",
    "Penser le collectif": "التفكير في العلاقات داخل المجموعة",
    "Des espaces de parole en entreprise et en institution autour du stress, de l’épuisement professionnel et des relations au travail.": "مساحات للحوار داخل المقاولات والمؤسسات حول الضغط والإرهاق المهني والعلاقات في العمل.",
    "Le premier échange permet d’exprimer ce qui vous amène et de poser vos questions. La suite du travail se discute avec Afaf Loudini, selon votre situation.": "يتيح اللقاء الأول التعبير عن سبب طلب الاستشارة وطرح أسئلتك. وتُناقش متابعة العمل مع Afaf Loudini بحسب حالتك.",
    "Les échanges peuvent porter sur les tensions et les difficultés de dialogue dans la relation. Le premier contact permet de présenter votre demande et de connaître les modalités d’une consultation de couple.": "يمكن أن تتناول الجلسات التوترات وصعوبات الحوار في العلاقة. ويتيح التواصل الأول تقديم طلبكما والتعرف على طريقة تنظيم استشارة الأزواج.",
    "La présence d’un proche peut faire partie de l’accompagnement lorsque la situation le justifie. Contactez le cabinet pour présenter votre demande et discuter du cadre adapté à votre famille.": "قد يكون حضور أحد المقربين جزءاً من المواكبة عندما تستدعي الحالة ذلك. تواصل مع العيادة لتقديم طلبك ومناقشة الإطار المناسب لأسرتك.",
    "Avant de fixer une séance en visioconférence, échangez avec le cabinet sur votre demande. La pertinence du format à distance et ses modalités pratiques sont à convenir directement avec Afaf Loudini.": "قبل تحديد جلسة عبر الاتصال المرئي، ناقش طلبك مع العيادة. وتُحدّد ملاءمة الاستشارة عن بُعد وترتيباتها العملية مباشرة مع Afaf Loudini.",
    "Ces espaces de parole abordent les préoccupations des collégiens et des lycéens. Contactez le cabinet pour vous renseigner sur les modalités d’organisation et présenter le contexte de votre demande.": "تتناول مساحات الحوار هذه انشغالات تلاميذ الإعدادي والثانوي. تواصل مع العيادة للاستفسار عن طريقة تنظيمها وشرح سياق طلبك.",
    "Les échanges portent sur les difficultés rencontrées dans le collectif. Pour une demande en entreprise ou en institution, présentez votre contexte au cabinet afin de discuter des modalités.": "تتناول الحوارات الصعوبات التي تواجهها المجموعة. ولطلب مواكبة داخل مقاولة أو مؤسسة، قدّم سياقك للعيادة لمناقشة الترتيبات.",
    "Demander un rendez-vous": "طلب موعد",
    "Découvrir cet accompagnement": "التعرف على هذه المواكبة",
    "AVANT DE VENIR": "قبل الزيارة",
    "Quelques repères": "بعض المعلومات",
    "pour commencer.": "للبداية.",
    "Comment prendre rendez-vous ?": "كيف يمكن طلب موعد؟",
    "Vous pouvez écrire au cabinet sur WhatsApp ou appeler le +212 610 09 86 45. Le créneau est confirmé directement avec Afaf Loudini.": "يمكنك مراسلة العيادة عبر واتساب أو الاتصال على +212 610 09 86 45. ويتم تأكيد الموعد مباشرة مع Afaf Loudini.",
    "Puis-je consulter à distance ?": "هل يمكن الاستشارة عن بُعد؟",
    "Des consultations en visioconférence sont proposées. Contactez le cabinet pour échanger sur les modalités et vérifier si ce format convient à votre situation.": "تتوفر استشارات عبر الاتصال المرئي. تواصل مع العيادة لمناقشة ترتيباتها والتأكد من ملاءمتها لحالتك.",
    "Quels sont les tarifs et la durée d’une séance ?": "ما تكلفة الجلسة ومدتها؟",
    "Les tarifs, la durée et les modalités de consultation sont à préciser avec le cabinet lors de la prise de rendez-vous.": "تُحدَّد التعرفة ومدة الجلسة وطريقة الاستشارة مع العيادة عند طلب الموعد.",
    "Où se trouve le cabinet ?": "أين توجد العيادة؟",
    "Au 305 boulevard Bir Anzarane, résidence Romandie 2, Tour Ryad, appartement 1, dans le quartier Maârif à Casablanca.": "في 305 شارع بئر أنزران، إقامة روماندي 2، برج الرياض، شقة 1، بحي المعاريف في الدار البيضاء.",
    "LE CABINET EN IMAGES": "صور العيادة",
    "Un premier regard": "نظرة أولى",
    "sur le cabinet.": "على العيادة.",
    "Découvrez les espaces du cabinet au Maârif et l’entrée de l’immeuble avant votre visite.": "تعرّف على فضاءات العيادة بالمعاريف ومدخل المبنى قبل زيارتك.",
    "L’espace de consultation": "غرفة الاستشارة",
    "Espace de consultation du cabinet Afaf Loudini à Casablanca, avec canapé et fauteuils": "غرفة الاستشارة في عيادة Afaf Loudini بالدار البيضاء، مع أريكة ومقاعد",
    "Le bureau": "المكتب",
    "Pièce du cabinet avec bureau, fauteuils et bibliothèque": "غرفة في العيادة تضم مكتباً ومقاعد ورفوفاً للكتب",
    "Le salon": "الصالون",
    "Salon du cabinet avec canapés bleus et table basse": "صالون العيادة مع أرائك زرقاء وطاولة",
    "L’entrée de l’immeuble": "مدخل المبنى",
    "Entrée de l’immeuble avec escalier et plaque du cabinet Afaf Loudini": "مدخل المبنى مع الدرج واللوحة التي تحمل اسم عيادة Afaf Loudini",
    "PSYCHOLOGUE CLINICIENNE · CASABLANCA": "أخصائية نفسية إكلينيكية · الدار البيضاء",
    "Psychologue à Casablanca,": "أخصائية نفسية بالدار البيضاء،",
    "au Maârif.": "في المعاريف.",
    "Un espace à vous. Une écoute qui fait du bien.": "مساحة لك. وإنصات يمنحك الراحة.",
    "Afaf Loudini, psychologue clinicienne à Casablanca Maârif, vous reçoit sur rendez-vous pour des consultations individuelles, de couple ou en ligne, afin de mettre des mots sur vos difficultés et d’avancer à votre rythme.": "تستقبلك Afaf Loudini، أخصائية نفسية إكلينيكية بالمعاريف في الدار البيضاء، بموعد مسبق للاستشارات الفردية أو استشارات الأزواج أو الجلسات عبر الإنترنت، للتعبير عن صعوباتك والتقدم وفق إيقاعك الخاص.",
    "Découvrir les accompagnements": "التعرف على الاستشارات",
    "Au cabinet, à Casablanca Maârif, ou à distance.": "في العيادة بالمعاريف في الدار البيضاء أو عن بُعد.",
    "Afaf Loudini lors d’une intervention à SUP’RH": "Afaf Loudini خلال تدخل في SUP’RH",
    "Écouter. Comprendre. Accompagner.": "إنصات. فهم. مواكبة.",
    "À chaque étape de la vie,": "في كل مرحلة من الحياة،",
    "une place pour votre parole.": "مساحة لكلامك.",
    "Enfants & adolescents": "الأطفال والمراهقون",
    "Grandir, se construire, se comprendre.": "النمو وبناء الذات وفهمها.",
    "Adultes": "البالغون",
    "Prendre un temps pour soi.": "تخصيص وقت للذات.",
    "Couples & familles": "الأزواج والأسر",
    "Comprendre les liens, renouer le dialogue.": "فهم الروابط واستعادة الحوار.",
    "LES ACCOMPAGNEMENTS": "الاستشارات والمواكبة",
    "Votre histoire est unique.": "قصتك فريدة.",
    "Votre accompagnement aussi.": "وكذلك مواكبتك.",
    "Tous les accompagnements": "جميع الاستشارات",
    "Portrait d’Afaf Loudini, psychologue clinicienne": "صورة Afaf Loudini، أخصائية نفسية إكلينيكية",
    "Une rencontre, avant tout.": "لقاء إنساني قبل كل شيء.",
    "AFAF LOUDINI": "Afaf Loudini",
    "La personne,": "الإنسان،",
    "au cœur de l’écoute.": "في صميم الإنصات.",
    "Psychologue clinicienne à Casablanca, j’accueille la parole de chacun avec attention, dans le respect de son histoire et de sa singularité.": "بصفتي أخصائية نفسية إكلينيكية بالدار البيضاء، أنصت باهتمام إلى كل شخص، مع احترام قصته وخصوصيته.",
    "Mon parcours associe la psychologie clinique, la psychopathologie du bébé et de l’adolescent, ainsi que l’ethnopsychanalyse. Il nourrit un travail auprès des personnes, des familles et des groupes.": "يجمع مساري بين علم النفس الإكلينيكي وعلم النفس المرضي لدى الرضّع والمراهقين والتحليل النفسي الإثني. ويغني عملي مع الأشخاص والأسر والمجموعات.",
    "Découvrir mon parcours": "التعرف على مساري",
    "AU-DELÀ DU CABINET": "خارج العيادة",
    "Partager, transmettre,": "المشاركة ونقل المعرفة،",
    "ouvrir la conversation.": "وفتح باب الحوار.",
    "Toutes les interventions": "جميع التدخلات",
    "Afaf Loudini prenant la parole lors de la conférence Eventure": "Afaf Loudini تتحدث خلال مؤتمر Eventure",
    "CONFÉRENCES & SENSIBILISATION": "مؤتمرات وتوعية",
    "Faire une place à la santé mentale.": "إتاحة مساحة للصحة النفسية.",
    "Découvrir les interventions": "التعرف على التدخلات",
    "Illustration de l’entretien d’Afaf Loudini dans L’ODJ": "صورة للحوار المنشور مع Afaf Loudini في L’ODJ",
    "DANS LES MÉDIAS · L’ODJ": "في الإعلام · L’ODJ",
    "Parler de l’impact psychologique du séisme.": "الحديث عن الأثر النفسي للزلزال.",
    "Lire l’entretien": "قراءة الحوار",
    "LE CABINET · CASABLANCA": "العيادة · الدار البيضاء",
    "Un rendez-vous": "موعد",
    "au cœur du Maârif.": "في قلب المعاريف.",
    "Préparer votre visite": "الاستعداد لزيارتك",
    "Voir l’itinéraire": "عرض مسار الوصول",
    "ENFANTS & ADOLESCENTS": "الأطفال والمراهقون",
    "Un accompagnement": "مواكبة",
    "à chaque âge.": "في كل عمر.",
    "Psychologue pour enfant à Casablanca": "أخصائية نفسية للأطفال بالدار البيضاء",
    "Afaf Loudini reçoit les enfants en consultation individuelle au Maârif. Lors de la prise de contact, vous pouvez préciser l’âge de votre enfant, ce qui motive votre demande et vos questions sur l’organisation de la consultation.": "تستقبل Afaf Loudini الأطفال في استشارات فردية بالمعاريف. عند التواصل، يمكنك تحديد عمر طفلك وسبب طلب الاستشارة وأسئلتك حول تنظيمها.",
    "Si votre demande concerne les relations dans la famille ou la présence d’un proche, vous pouvez aussi en parler au cabinet pour discuter des modalités adaptées.": "إذا كان طلبك يتعلق بالعلاقات داخل الأسرة أو بحضور أحد المقربين، يمكنك أيضاً مناقشته مع العيادة للاتفاق على الترتيبات المناسبة.",
    "Découvrir les consultations en famille": "التعرف على الاستشارات الأسرية",
    "Psychologue pour adolescent à Casablanca": "أخصائية نفسية للمراهقين بالدار البيضاء",
    "Les adolescents peuvent être reçus en consultation individuelle. Le premier échange permet de présenter la demande et de discuter de la suite avec Afaf Loudini.": "يمكن استقبال المراهقين في استشارات فردية. يتيح اللقاء الأول تقديم الطلب ومناقشة المتابعة مع Afaf Loudini.",
    "Des groupes de parole pour les collégiens et lycéens sont également présentés parmi les accompagnements. Pour une consultation individuelle ou une demande de groupe, contactez le cabinet afin de préciser votre besoin et les modalités.": "تشمل المواكبة أيضاً مجموعات حوار لتلاميذ الإعدادي والثانوي. ولطلب استشارة فردية أو مواكبة جماعية، تواصل مع العيادة لتوضيح حاجتك ومناقشة الترتيبات.",
    "Se renseigner sur les groupes de parole": "الاستفسار عن مجموعات الحوار",
    "Consultations psychologiques": "استشارات نفسية",
    "à Casablanca.": "بالدار البيضاء.",
    "Enfants, adolescents, adultes, couples et familles : Afaf Loudini propose différents accompagnements à Casablanca, au cabinet ou en ligne selon votre situation.": "للأطفال والمراهقين والبالغين والأزواج والأسر: تقدم Afaf Loudini مواكبات مختلفة بالدار البيضاء، في العيادة أو عبر الإنترنت بحسب حالتك.",
    "Faire connaissance avec votre psychologue": "التعرف على الأخصائية",
    "Adresse et contact du cabinet": "عنوان العيادة والتواصل",
    "POUR COMMENCER": "للبداية",
    "Un premier contact,": "تواصل أول،",
    "tout simplement.": "بكل بساطة.",
    "Prendre contact": "التواصل",
    "Écrivez ou appelez le cabinet pour demander un rendez-vous et connaître les modalités.": "راسل العيادة أو اتصل بها لطلب موعد والتعرف على الترتيبات.",
    "Faire connaissance": "التعارف",
    "Le premier échange permet d’exprimer ce qui vous amène et de poser vos questions, notamment sur la durée, le tarif et les modalités de la consultation.": "يتيح اللقاء الأول التعبير عن سبب طلب الاستشارة وطرح أسئلتك، خاصة بشأن مدة الجلسة وتعرفتها وطريقة تنظيمها.",
    "Construire la suite": "الاتفاق على المتابعة",
    "La suite de l’accompagnement se discute ensemble, en fonction de votre situation.": "نناقش معاً متابعة المواكبة بحسب حالتك.",
    "INTERVENTIONS & MÉDIAS": "التدخلات والإعلام",
    "Interventions et médias": "التدخلات واللقاءات الإعلامية",
    "d’Afaf Loudini.": "مع Afaf Loudini.",
    "Retrouvez des échanges, des conférences et des interventions publiques d’Afaf Loudini.": "تعرّف على حوارات ومؤتمرات وتدخلات Afaf Loudini العامة.",
    "Entretien avec Afaf Loudini sur les conséquences psychologiques du séisme": "حوار مع Afaf Loudini حول التداعيات النفسية للزلزال",
    "L’ODJ · 14 SEPTEMBRE 2023": "L’ODJ · 14 سبتمبر 2023",
    "Séisme au Maroc :": "زلزال المغرب:",
    "l’impact psychologique.": "الأثر النفسي.",
    "Dans cet entretien avec Basma Berrada, Afaf Loudini aborde les répercussions psychologiques du séisme et la place de l’accompagnement après un événement traumatique.": "في هذا الحوار مع Basma Berrada، تتناول Afaf Loudini التداعيات النفسية للزلزال ودور المواكبة بعد حدث صادم.",
    "Intervention d’Afaf Loudini à la conférence Eventure": "تدخل Afaf Loudini في مؤتمر Eventure",
    "UNIVERSITÉ · CASABLANCA": "الجامعة · الدار البيضاء",
    "Ouvrir le dialogue sur la santé mentale.": "فتح الحوار حول الصحة النفسية.",
    "Participation à l’événement « The Black and White Side of Mental Health », organisé par le Club Eventure le 13 mars 2023.": "مشاركة في فعالية «The Black and White Side of Mental Health» التي نظمها نادي Eventure في 13 مارس 2023.",
    "Consulter le programme (PDF)": "الاطلاع على البرنامج (PDF)",
    "Afaf Loudini sur le plateau de l’émission Les Experts sur 2M": "Afaf Loudini في برنامج Les Experts على القناة 2M",
    "TÉLÉVISION · 2M": "التلفزيون · 2M",
    "Comprendre les difficultés de l’enfant.": "فهم صعوبات الطفل.",
    "Une intervention dans l’émission « Les Experts » autour des troubles du comportement chez l’enfant.": "تدخل في برنامج «Les Experts» حول الاضطرابات السلوكية لدى الطفل.",
    "Voir l’émission": "مشاهدة البرنامج",
    "Afaf Loudini lors d’une intervention universitaire": "Afaf Loudini خلال لقاء جامعي",
    "RENCONTRES UNIVERSITAIRES": "لقاءات جامعية",
    "Donner la parole aux étudiants.": "إتاحة الكلمة للطلبة.",
    "Retour en image sur une conférence à l’Université Euro-Méditerranéenne de Fès, consacrée à la dépression en milieu universitaire.": "صورة من لقاء في الجامعة الأورومتوسطية بفاس، خُصّص لموضوع الاكتئاب في الوسط الجامعي.",
    "Afaf Loudini lors d’une rencontre à SUP’RH": "Afaf Loudini خلال لقاء في SUP’RH",
    "SUP’RH · ÉCOUTE & TRANSMISSION": "SUP’RH · الإنصات ونقل المعرفة",
    "Des espaces d’écoute dans la vie étudiante.": "مساحات للإنصات في الحياة الطلابية.",
    "La cellule d’écoute et les groupes de parole présentés par SUP’RH permettent d’aborder les difficultés vécues par les étudiants.": "تتيح خلية الإنصات ومجموعات الحوار التي تقدمها SUP’RH تناول الصعوبات التي يعيشها الطلبة.",
    "Découvrir la cellule d’écoute": "التعرف على خلية الإنصات",
    "CONTACT & ACCÈS": "التواصل والوصول",
    "Cabinet de psychologie": "عيادة علم النفس",
    "à Casablanca Maârif.": "بالمعاريف، الدار البيضاء.",
    "Le cabinet vous accueille sur rendez-vous dans le quartier Maârif, à Casablanca. Vous pouvez aussi vous renseigner sur les consultations à distance.": "تستقبلك العيادة بموعد مسبق في حي المعاريف بالدار البيضاء. ويمكنك أيضاً الاستفسار عن الاستشارات عن بُعد.",
    "PRENDRE RENDEZ-VOUS": "طلب موعد",
    "Parlons-en.": "لنتحدث.",
    "Pour les disponibilités, les tarifs et les modalités, contactez directement le cabinet.": "للاستفسار عن المواعيد المتاحة والتعرفة والترتيبات، تواصل مباشرة مع العيادة.",
    "Écrire sur WhatsApp": "المراسلة عبر واتساب",
    "Adresse du cabinet": "عنوان العيادة",
    "Ouvrir l’itinéraire": "عرض مسار الوصول",
    "Le rendez-vous est confirmé directement par le cabinet.": "تؤكد العيادة الموعد مباشرة معك.",
    "Localisation du cabinet Afaf Loudini à Casablanca": "موقع عيادة Afaf Loudini بالدار البيضاء",
    "Quartier Maârif · Boulevard Bir Anzarane": "حي المعاريف · شارع بئر أنزران",
    "PAGE INTROUVABLE · 404": "الصفحة غير موجودة · 404",
    "Prenons un autre": "لنسلك",
    "chemin.": "طريقاً آخر.",
    "Cette page n’existe pas ou a changé d’adresse. Vous pouvez retrouver l’accueil ou contacter le cabinet.": "هذه الصفحة غير موجودة أو تغير عنوانها. يمكنك العودة إلى الرئيسية أو التواصل مع العيادة.",
    "Retour à l’accueil": "العودة إلى الرئيسية",
    "Contacter le cabinet": "التواصل مع العيادة",
    "VOTRE PSYCHOLOGUE": "عن الأخصائية",
    "Afaf Loudini,": "Afaf Loudini،",
    "psychologue clinicienne.": "أخصائية نفسية إكلينيكية.",
    "Un accompagnement à Casablanca Maârif, dans le respect de votre histoire et de votre singularité.": "مواكبة بالمعاريف في الدار البيضاء، مع احترام قصتك وخصوصيتك.",
    "Afaf Loudini, psychologue clinicienne à Casablanca": "Afaf Loudini، أخصائية نفسية إكلينيكية بالدار البيضاء",
    "Afaf Loudini · Psychologue clinicienne": "Afaf Loudini · أخصائية نفسية إكلينيكية",
    "Une écoute attentive à votre histoire.": "إنصات باهتمام إلى قصتك.",
    "Psychologue clinicienne à Casablanca, Afaf Loudini accueille les enfants, les adolescents et les adultes. Le cabinet propose également des consultations de couple, avec la famille ou un proche, et à distance selon les modalités convenues ensemble.": "تستقبل Afaf Loudini، أخصائية نفسية إكلينيكية بالدار البيضاء، الأطفال والمراهقين والبالغين. وتقدم العيادة أيضاً استشارات للأزواج ومع الأسرة أو أحد المقربين، وعن بُعد وفق الترتيبات المتفق عليها.",
    "Parcours et domaines de travail": "المسار ومجالات العمل",
    "Son parcours associe la psychologie clinique, la psychopathologie du bébé et de l’adolescent, ainsi que l’ethnopsychanalyse. Ces domaines nourrissent un travail auprès des personnes, des familles et des groupes.": "يجمع مسارها بين علم النفس الإكلينيكي وعلم النفس المرضي لدى الرضّع والمراهقين والتحليل النفسي الإثني. وتغني هذه المجالات عملها مع الأشخاص والأسر والمجموعات.",
    "La présentation de la cellule d’écoute de SUP’RH évoque son travail auprès des étudiants. Un entretien publié dans L’ODJ présente également plusieurs domaines de son parcours.": "تتناول صفحة خلية الإنصات في SUP’RH عملها مع الطلبة. ويعرض حوار منشور في L’ODJ أيضاً بعض مجالات مسارها.",
    "Présentation de la cellule d’écoute SUP’RH": "تقديم خلية الإنصات في SUP’RH",
    "Entretien dans L’ODJ, septembre 2023": "حوار في L’ODJ، سبتمبر 2023",
    "Du premier échange à l’accompagnement": "من اللقاء الأول إلى المواكبة",
    "Le premier contact permet d’exprimer votre demande et de connaître les modalités de consultation. La suite se discute avec vous, en fonction de votre situation.": "يتيح التواصل الأول التعبير عن طلبك والتعرف على طريقة الاستشارة. وتُناقش المتابعة معك بحسب حالتك.",
    "Choisir un accompagnement": "اختيار المواكبة",
    "Préparer votre venue au cabinet": "الاستعداد لزيارتك إلى العيادة",
    "Prendre la parole, transmettre": "التحدث ونقل المعرفة",
    "Les interventions d’Afaf Loudini comprennent des conférences, des rencontres universitaires et des échanges dans les médias autour de la santé mentale.": "تشمل تدخلات Afaf Loudini مؤتمرات ولقاءات جامعية وحوارات إعلامية حول الصحة النفسية.",
    "Voir les interventions et références": "عرض التدخلات والمراجع",
    "Consulter le profil professionnel LinkedIn": "الاطلاع على الملف المهني على LinkedIn",
    "INFORMATIONS DU SITE": "معلومات الموقع",
    "Contact et": "التواصل",
    "confidentialité.": "والخصوصية.",
    "Quelques repères sur le fonctionnement de ce site et les services utilisés pour nous contacter.": "بعض المعلومات حول طريقة عمل هذا الموقع والخدمات المستخدمة للتواصل معنا.",
    "Le cabinet et le site": "العيادة والموقع",
    "Ce site présente l’activité du cabinet d’Afaf Loudini, psychologue clinicienne, au 305 boulevard Bir Anzarane, Romandie 2, Tour Ryad, appartement 1, Maârif, Casablanca 20104.": "يعرض هذا الموقع نشاط عيادة Afaf Loudini، أخصائية نفسية إكلينيكية، في 305 شارع بئر أنزران، روماندي 2، برج الرياض، شقة 1، المعاريف، الدار البيضاء 20104.",
    "Pour une question sur les informations du site, contactez le cabinet au": "لأي سؤال حول معلومات الموقع، تواصل مع العيادة على",
    "ou par e-mail à": "أو عبر البريد الإلكتروني",
    "Ce site ne comporte pas de formulaire de consultation ni de compte patient. Les boutons de rendez-vous ouvrent WhatsApp ; les liens de téléphone et d’e-mail ouvrent les applications correspondantes. Le cabinet confirme le rendez-vous directement avec vous.": "لا يحتوي هذا الموقع على نموذج للاستشارة أو حساب للمرضى. تفتح أزرار المواعيد تطبيق واتساب، وتفتح روابط الهاتف والبريد الإلكتروني التطبيقات المقابلة لها. وتؤكد العيادة الموعد مباشرة معك.",
    "Les échanges effectués dans ces applications suivent leurs propres conditions et règles de confidentialité. Pour une demande de rendez-vous, vous pouvez commencer par indiquer vos disponibilités et le format souhaité.": "تخضع المحادثات عبر هذه التطبيقات لشروطها وقواعد الخصوصية الخاصة بها. ولطلب موعد، يمكنك البدء بتحديد الأوقات المناسبة لك ونوع الاستشارة المطلوب.",
    "Hébergement et services externes": "الاستضافة والخدمات الخارجية",
    "Les pages sont hébergées sur GitHub Pages. Les polices de caractères sont chargées depuis Google Fonts et la page de contact contient une carte Google Maps. Ces fournisseurs peuvent recevoir des données techniques lors du chargement de leurs services, notamment votre adresse IP et des informations sur votre navigateur.": "تُستضاف الصفحات على GitHub Pages. وتُحمّل الخطوط من Google Fonts، وتحتوي صفحة التواصل على خريطة Google Maps. قد تتلقى هذه الجهات بيانات تقنية عند تحميل خدماتها، مثل عنوان IP الخاص بك ومعلومات عن متصفحك.",
    "Le code de ce site n’intègre pas de script de mesure d’audience ni de publicité. Cela ne décrit pas les traitements propres aux services externes ou à l’hébergeur.": "لا يتضمن كود هذا الموقع أدوات لقياس الجمهور أو إعلانات. ولا يصف ذلك المعالجة التي تقوم بها الخدمات الخارجية أو جهة الاستضافة.",
    "En savoir plus sur ces services": "مزيد من المعلومات عن هذه الخدمات",
    "Confidentialité chez GitHub": "الخصوصية لدى GitHub",
    "Règles de confidentialité de Google": "سياسة الخصوصية لدى Google",
    "Politique de confidentialité de WhatsApp": "سياسة الخصوصية لدى واتساب",
    "Coordonnées et accès au cabinet": "بيانات التواصل والوصول إلى العيادة",
}

AR.update(GUIDE_TRANSLATIONS)

UNCHANGED = {'Afaf Loudini', 'Instagram', 'Facebook', 'LinkedIn', 'FR', 'العربية', '+', '.', '©', '☰', '+212 610 09 86 45', 'afafloudini@gmail.com'}


def translate(text):
    core = text.strip()
    if not core or core.isdigit() or core in UNCHANGED:
        return text
    if core not in AR:
        raise ValueError(f'Missing Arabic translation: {core!r}')
    leading = text[:len(text) - len(text.lstrip())]
    trailing = text[len(text.rstrip()):]
    return leading + AR[core] + trailing


def local_url(href):
    parts = urlsplit(href)
    if parts.scheme or parts.netloc or not parts.path.startswith('/'):
        return href
    source = parts.path.lstrip('/') or 'index.html'
    if source not in AR_ROUTES:
        return href
    return urlunsplit(('', '', '/' + AR_ROUTES[source], parts.query, parts.fragment))


class ArabicHTML(HTMLParser):
    """Translate text, accessibility labels and local links; preserve the layout."""
    def __init__(self, whatsapp_fr, whatsapp_ar):
        super().__init__(convert_charrefs=True)
        self.output = []
        self.whatsapp_fr = whatsapp_fr
        self.whatsapp_ar = whatsapp_ar

    def start(self, tag, attributes, closed=False):
        attrs = dict(attributes)
        switch_language = attrs.get('data-language')
        for name in ('alt', 'title', 'aria-label'):
            if attrs.get(name):
                attrs[name] = translate(attrs[name])
        if 'href' in attrs:
            if attrs['href'] == self.whatsapp_fr:
                attrs['href'] = self.whatsapp_ar
            elif not switch_language:
                attrs['href'] = local_url(attrs['href'])
            if attrs['href'].startswith(('tel:', 'mailto:')):
                attrs['dir'] = 'ltr'
        if switch_language:
            attrs.pop('aria-current', None)
            if switch_language == 'ar':
                attrs['aria-current'] = 'page'
        rendered = ''.join(' ' + key if value is None else f' {key}="{escape(value, quote=True)}"' for key, value in attrs.items())
        self.output.append(f'<{tag}{rendered}{" /" if closed else ""}>')

    def handle_starttag(self, tag, attrs):
        self.start(tag, attrs)

    def handle_startendtag(self, tag, attrs):
        self.start(tag, attrs, closed=True)

    def handle_endtag(self, tag):
        self.output.append(f'</{tag}>')

    def handle_data(self, text):
        self.output.append(escape(translate(text)))

    def handle_comment(self, text):
        self.output.append(f'<!--{text}-->')


def arabic_html(markup, whatsapp_fr, whatsapp_ar):
    parser = ArabicHTML(whatsapp_fr, whatsapp_ar)
    parser.feed(markup)
    parser.close()
    return ''.join(parser.output)
