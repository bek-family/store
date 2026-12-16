"""What the demo data says in each language: the notes, the tasks, the
events, the people. All made up."""

WORDS = {
    "en": {
        "notes": [
            ("Weekend in Chorvoq", "Take warm clothes, the thermos and the camera. Leave on Saturday "
             "at seven, before the road gets busy.\n\nAziza brings tea and samsa.\nBobur brings the "
             "board games.\nJasur drives.\n\nIn the morning a walk by the water, lunch at one, "
             "then the boats. If it rains, we go to the museum in Gʻazalkent.\n\nDon't forget: "
             "charge the camera, and call Mom in the evening."),
            ("Pumpkin samsa", "Flour 500 g, butter 200 g, pumpkin 1 kg, two onions, cumin. Bake 35 "
             "minutes at 200°."),
            ("Books to read", "Days Gone By. The Little Prince. A short history of the Silk Road."),
            ("Ideas for the garden", "Tulips along the fence, mint by the kitchen door, a bench "
             "under the mulberry tree."),
            ("Wi-Fi at grandma's", "The network is called Uy. The password is on the back of the "
             "clock."),
            ("Gifts", "Mom: a scarf. Dad: a new teapot. Kamola: paints."),
        ],
        "tasks": [("Buy bread and milk", True), ("Call the dentist", True),
                  ("Water the plants", False), ("Return the library books", False),
                  ("Send the photos to Aziza", False), ("Plan the weekend", False)],
        "work": [("Read chapter 4", True), ("Finish the slides", False),
                 ("Reply to the team", False), ("Book the meeting room", True),
                 ("Back up the project", False)],
        "events": ["Breakfast with Bobur", "English lesson", "Dentist", "Family dinner",
                   "Trip to Samarkand", "Kamola's birthday", "Team meeting", "Swimming"],
        "people": ["Aziza Karimova", "Bobur Aliyev", "Dilnoza Yusupova", "Jasur Rahimov",
                   "Kamola", "Mom", "Dad", "Malika Tosheva", "Otabek Nazarov"],
        "talk": ["Hi! Are we still going to Chorvoq on Saturday?",
                 "Yes! We leave at seven.",
                 "Great. I'll bring tea and samsa.",
                 "Then I take the board games and the camera.",
                 "The weather looks good too: sunny, 17°.",
                 "Perfect. See you on Saturday!"],
        "last": ["Dinner is at six, don't be late", "Thank you, I got the files",
                 "The lesson moves to four", "I'm at the station", "Happy birthday!"],
        "alarms": ["Work", "Gym", "Weekend"],
        "vault": [("Bank", "aziza.k", "bank.example"), ("Email", "aziza@mail.example", "mail.example"),
                  ("Home Wi-Fi", "Uy", ""), ("Library", "AK-2041", "library.example"),
                  ("Online shop", "aziza.k", "shop.example")],
        "documents": [("Trip plan.txt", "Saturday\n\n7:00  leave home\n9:30  Chorvoq, a walk by the "
                       "water\n13:00  lunch\n16:00  boats\n19:00  back home\n\nTake: warm clothes, "
                       "thermos, camera."),
                      ("Budget.csv", "Month,Food,Transport\nNovember,1200000,300000\n"),
                      ("Recipes.md", "# Recipes\n\nPumpkin samsa, plov, lagman.\n")],
    },
    "uz": {
        "notes": [
            ("Chorvoqda dam olish", "Issiq kiyim, termos va kamerani olish. Shanba kuni yettida, yoʻl "
             "tirband boʻlmasdan chiqamiz.\n\nAziza choy va somsa oladi.\nBobur stol oʻyinlarini "
             "oladi.\nJasur mashinani haydaydi.\n\nErtalab suv boʻyida sayr, birda tushlik, keyin "
             "qayiqlar. Yomgʻir yogʻsa, Gʻazalkentdagi muzeyga boramiz.\n\nUnutmaslik: kamerani "
             "quvvatlash va kechqurun onamga qoʻngʻiroq qilish."),
            ("Qovoqli somsa", "Un 500 g, sariyogʻ 200 g, qovoq 1 kg, ikki bosh piyoz, zira. 200° da "
             "35 daqiqa pishiriladi."),
            ("Oʻqiladigan kitoblar", "Oʻtkan kunlar. Kichkina shahzoda. Ipak yoʻlining qisqacha "
             "tarixi."),
            ("Bogʻ uchun fikrlar", "Devor yoniga lola, oshxona eshigi oldiga yalpiz, tut daraxti "
             "tagiga skameyka."),
            ("Buvimning Wi-Fi'si", "Tarmoq nomi: Uy. Paroli soatning orqasida yozilgan."),
            ("Sovgʻalar", "Onamga roʻmol. Dadamga yangi choynak. Kamolaga boʻyoqlar."),
        ],
        "tasks": [("Non va sut olish", True), ("Tish shifokoriga yozilish", True),
                  ("Gullarga suv quyish", False), ("Kitoblarni kutubxonaga qaytarish", False),
                  ("Suratlarni Azizaga yuborish", False), ("Dam olish kunini rejalash", False)],
        "work": [("4-bobni oʻqish", True), ("Taqdimotni tugatish", False),
                 ("Jamoaga javob yozish", False), ("Majlis xonasini band qilish", True),
                 ("Loyiha nusxasini saqlash", False)],
        "events": ["Bobur bilan nonushta", "Ingliz tili darsi", "Tish shifokori", "Oilaviy kechki ovqat",
                   "Samarqandga sayohat", "Kamolaning tugʻilgan kuni", "Jamoa majlisi", "Suzish"],
        "people": ["Aziza Karimova", "Bobur Aliyev", "Dilnoza Yusupova", "Jasur Rahimov",
                   "Kamola", "Onam", "Dadam", "Malika Tosheva", "Otabek Nazarov"],
        "talk": ["Salom! Shanba kuni Chorvoqqa boramizmi?",
                 "Ha, albatta! Yettida yoʻlga chiqamiz.",
                 "Zoʻr. Men choy bilan somsa olaman.",
                 "Men esa stol oʻyinlari va kamerani olaman.",
                 "Ob-havo ham yaxshi: quyoshli, 17°.",
                 "Ajoyib. Shanba kuni koʻrishamiz!"],
        "last": ["Kechki ovqat oltida, kechikma", "Rahmat, fayllar keldi",
                 "Dars toʻrtga koʻchdi", "Men bekatdaman", "Tugʻilgan kuning bilan!"],
        "alarms": ["Ish", "Mashgʻulot", "Dam olish"],
        "vault": [("Bank", "aziza.k", "bank.example"), ("Pochta", "aziza@mail.example", "mail.example"),
                  ("Uy Wi-Fi'si", "Uy", ""), ("Kutubxona", "AK-2041", "library.example"),
                  ("Onlayn doʻkon", "aziza.k", "shop.example")],
        "documents": [("Sayohat rejasi.txt", "Shanba\n\n7:00  uydan chiqish\n9:30  Chorvoq, suv "
                       "boʻyida sayr\n13:00  tushlik\n16:00  qayiqlar\n19:00  uyga qaytish\n\nOlish: "
                       "issiq kiyim, termos, kamera."),
                      ("Byudjet.csv", "Oy,Oziq-ovqat,Transport\nNoyabr,1200000,300000\n"),
                      ("Retseptlar.md", "# Retseptlar\n\nQovoqli somsa, palov, lagʻmon.\n")],
    },
    "ru": {
        "notes": [
            ("Выходные на Чарваке", "Взять тёплые вещи, термос и камеру. Выезжаем в субботу в семь, "
             "пока дорога свободна.\n\nАзиза берёт чай и самсу.\nБобур — настольные игры.\nЖасур "
             "за рулём.\n\nУтром прогулка у воды, обед в час, потом лодки. Если дождь — едем в "
             "музей в Газалкенте.\n\nНе забыть: зарядить камеру и вечером позвонить маме."),
            ("Самса с тыквой", "Мука 500 г, масло 200 г, тыква 1 кг, две луковицы, зира. Печь 35 "
             "минут при 200°."),
            ("Что почитать", "Минувшие дни. Маленький принц. Краткая история Шёлкового пути."),
            ("Идеи для сада", "Тюльпаны вдоль забора, мята у двери кухни, скамейка под тутовым "
             "деревом."),
            ("Wi-Fi у бабушки", "Сеть называется Uy. Пароль записан на обороте часов."),
            ("Подарки", "Маме — платок. Папе — новый чайник. Камоле — краски."),
        ],
        "tasks": [("Купить хлеб и молоко", True), ("Записаться к стоматологу", True),
                  ("Полить цветы", False), ("Вернуть книги в библиотеку", False),
                  ("Отправить фото Азизе", False), ("Спланировать выходные", False)],
        "work": [("Прочитать главу 4", True), ("Закончить презентацию", False),
                 ("Ответить команде", False), ("Забронировать переговорную", True),
                 ("Сохранить копию проекта", False)],
        "events": ["Завтрак с Бобуром", "Урок английского", "Стоматолог", "Семейный ужин",
                   "Поездка в Самарканд", "День рождения Камолы", "Встреча команды", "Бассейн"],
        "people": ["Азиза Каримова", "Бобур Алиев", "Дилноза Юсупова", "Жасур Рахимов",
                   "Камола", "Мама", "Папа", "Малика Ташева", "Отабек Назаров"],
        "talk": ["Привет! Едем в субботу на Чарвак?",
                 "Да, конечно! Выезжаем в семь.",
                 "Отлично. Я возьму чай и самсу.",
                 "А я — настольные игры и камеру.",
                 "И погода хорошая: солнечно, 17°.",
                 "Супер. До субботы!"],
        "last": ["Ужин в шесть, не опаздывай", "Спасибо, файлы получил",
                 "Урок перенесли на четыре", "Я на станции", "С днём рождения!"],
        "alarms": ["Работа", "Тренировка", "Выходной"],
        "vault": [("Банк", "aziza.k", "bank.example"), ("Почта", "aziza@mail.example", "mail.example"),
                  ("Домашний Wi-Fi", "Uy", ""), ("Библиотека", "AK-2041", "library.example"),
                  ("Интернет-магазин", "aziza.k", "shop.example")],
        "documents": [("План поездки.txt", "Суббота\n\n7:00  выезд из дома\n9:30  Чарвак, прогулка у "
                       "воды\n13:00  обед\n16:00  лодки\n19:00  дорога домой\n\nВзять: тёплые вещи, "
                       "термос, камеру."),
                      ("Бюджет.csv", "Месяц,Еда,Транспорт\nНоябрь,1200000,300000\n"),
                      ("Рецепты.md", "# Рецепты\n\nСамса с тыквой, плов, лагман.\n")],
    },
}
CITIES = {
    "en": [("Tashkent", "Tashkent, Uzbekistan"), ("Samarkand", "Samarqand Region, Uzbekistan"),
           ("London", "England, United Kingdom")],
    "uz": [("Toshkent", "Toshkent shahri, Oʻzbekiston"), ("Samarqand", "Samarqand viloyati, Oʻzbekiston"),
           ("London", "Angliya, Buyuk Britaniya")],
    "ru": [("Ташкент", "Ташкент, Узбекистан"), ("Самарканд", "Самаркандская область, Узбекистан"),
           ("Лондон", "Англия, Великобритания")],
}
