#!/usr/bin/env python3
"""The apps' screenshots, taken again: `pages/<app>/shots/<language>-<n>.png`
(or `.jpg`), each a screen of the store's own package of the app, run by bek-preview
(BEK_PREVIEW) with the demo data of `words.py` and `demo.py`, time standing
still on 10 November 2026. Camera, and Music's player, need what the preview
has not, a camera and a speaker: `device/` has them (`cargo build --release`
there first). Chittak's are of its demo build (CHITTAK_DEMO, a .wasm of
`cargo build --release --target wasm32-wasip2 --features demo`).

    python3 art/shots.py [app…]
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

from PIL import Image

import demo
from chrome import drawn
from scenes import mountain_lake
from words import CITIES, WORDS

ART = Path(__file__).resolve().parent
STORE = ART.parent
PREVIEW = os.environ.get("BEK_PREVIEW", "bek-preview")
DEVICE = ART / "device/target/release/device"
LOCALES = {"en": "en-US", "uz": "uz-UZ", "ru": "ru-RU"}
# The demo's now: 10 November 2026, 12:00 in Tashkent, in ms and as a day.
NOON = 1_794_294_000_000
TODAY = 20_767
MINUTE, HOUR, DAY = 60_000, 3_600_000, 86_400_000
NUMBERS = ["+99890000%02d%02d" % (n * 7 % 100, n * 13 % 100) for n in range(1, 10)]


def package(app):
    return next(STORE.glob(f"{app}-[0-9]*.wasm"))


class Screen:
    """A screen being taken: the app, its language, what it starts with,
    and the steps to it. A tap on words is found where the page shows them."""

    def __init__(self, work, app, language, dark=False, stored=None, phone=None, files=None):
        self.app, self.work, self.steps = app, Path(work), []
        self.stored, self.kept = stored or {}, None
        self.options = ["--locale", LOCALES[language]] + (["--dark"] if dark else [])
        if phone:
            file = self.work / "phone.json"
            file.write_text(json.dumps(phone))
            self.options += ["--phone", str(file)]
        if files:
            self.options += ["--files", str(files)]

    def package(self):
        return package(self.app)

    def run(self, out, tree=False):
        data = self.work / "data"
        shutil.rmtree(data, ignore_errors=True)
        if self.kept:
            shutil.copytree(self.kept, data)
        data.mkdir(exist_ok=True)
        for key, value in self.stored.items():
            (data / key.encode().hex()).write_text(value)
        command = [PREVIEW, "shot", self.package(), out, *self.options, "--data", data,
                   *self.steps] + (["--tree"] if tree else [])
        done = subprocess.run(command, capture_output=True, text=True)
        if done.returncode:
            sys.exit(f"{self.app}: {done.stderr.strip()}")
        return done.stdout

    def tap(self, words, which=0, beside=(0, 0)):
        places = found(self.run(self.work / "step.png", tree=True), words)
        if len(places) <= which:
            sys.exit(f"{self.app}: no “{words}” on the page after {self.steps}")
        x, y = places[which]
        self.steps += [f"tap:{x + beside[0]},{y + beside[1]}", "wait:60"]
        return self

    def type(self, text):
        self.steps += [f"type:{text}", "wait:30"]
        return self

    def then(self, *steps):
        self.steps += steps
        return self


def found(tree, words):
    """The middles of what the page's tree shows as `words`: a text, a
    placeholder, a name for a screen reader, or its first field in focus."""
    places = []
    for line in tree.splitlines():
        said = f'"{words}" @' in line or f'="{words}"' in line
        place = re.search(r"@(-?[\d.]+),(-?[\d.]+) ([\d.]+)x([\d.]+)", line)
        if said and place:
            x, y, width, height = map(float, place.groups())
            places.append((round(x + width / 2), round(y + height / 2)))
    return places


class Demo(Screen):
    """A screen of an app's demo build, which <APP>_DEMO names: beside its
    `manifest.toml`, three folders up. `own` are its own files."""

    def __init__(self, *given, own=None, **more):
        super().__init__(*given, **more)
        self.wasm = Path(os.environ[f"{self.app.upper()}_DEMO"]).resolve()
        self.options += ["--manifest", str(self.wasm.parents[3] / "manifest.toml")]
        self.kept = Path(tempfile.mkdtemp(dir=self.work))
        for name, file in (own or {}).items():
            place = self.kept / "files" / name
            place.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(file, place)

    def package(self):
        return self.wasm


def lines(rows):
    return "".join("\t".join(map(str, row)) + "\n" for row in rows)


def notes(work, language):
    said = WORDS[language]["notes"]
    stored = {"notes": lines((len(said) - n, title, body.replace("\n", "\\n"))
                             for n, (title, body) in enumerate(said))}
    yield Screen(work, "notes", language, stored=stored)
    yield Screen(work, "notes", language, stored=stored).tap(said[0][0])
    yield Screen(work, "notes", language, True, stored)


def tasks_of(said):
    listed = [{"n": n + 1, "w": words, "d": done} for n, (words, done) in enumerate(said)]
    return {"tasks": json.dumps({"next": len(listed) + 1, "tasks": listed}, ensure_ascii=False)}


def todo(work, language):
    stored = tasks_of(WORDS[language]["tasks"])
    yield Screen(work, "todo", language, stored=stored)
    yield Screen(work, "todo", language, True, stored)


def todo_cs(work, language):
    stored = tasks_of(WORDS[language]["work"])
    yield Screen(work, "todo-cs", language, True, stored)
    yield Screen(work, "todo-cs", language, stored=stored)


def calendar(work, language):
    titles = WORDS[language]["events"]
    when = [(0, 8, 30, 0), (0, 14, 0, 1), (0, 16, 30, 1), (0, 19, 0, 0), (4, 7, 0, 1), (9, 18, 0, 1),
            (2, 10, 0, 1), (6, 17, 30, 0), (-4, 10, 0, 0), (13, 12, 0, 0), (16, 9, 0, 1)]
    rows = [(n + 1, TODAY + day, hour * 60 + minute, remind, titles[n % len(titles)])
            for n, (day, hour, minute, remind) in enumerate(when)]
    stored = {"events": lines(rows)}
    title = {"en": "Enter event title", "uz": "Tadbir nomini kiriting",
             "ru": "Введите название события"}[language]
    yield Screen(work, "calendar", language, stored=stored)
    yield Screen(work, "calendar", language, stored=stored).tap("add").tap(title) \
        .type(titles[4]).tap("expand_less")
    yield Screen(work, "calendar", language, True, stored)


def clock(work, language):
    said = WORDS[language]["alarms"]
    stored = {
        "alarms": f"1 390 31 on\t{said[0]}\n2 1110 21 on\t{said[1]}\n3 540 96 off\t{said[2]}\n",
        "cities": "london,istanbul,tokyo,new-york",
        "stopwatch": "0 83470 21380 43910 64250",
        "timer": f"600 going {NOON + 437_000}",
    }
    tabs = {"en": ("Clock", "Stopwatch", "Timer"), "uz": ("Soat", "Sekundomer", "Taymer"),
            "ru": ("Часы", "Секундомер", "Таймер")}[language]
    yield Screen(work, "clock", language, stored=stored)
    yield Screen(work, "clock", language, True, stored).tap(tabs[0])
    yield Screen(work, "clock", language, stored=stored).tap(tabs[1])


def calculator(work, language):
    def typed(keys, dark=False):
        screen = Screen(work, "calculator", language, dark)
        for key in keys:
            screen.tap(key)
        return screen
    yield typed(["1", "2", "8", "×", "4", "+", "5", "0"])
    yield typed(["2", "(", "3", "+", "4", ")", "÷", "8"], True)


def book(language):
    """The phone's contacts, the calls it had, and its messages."""
    said = WORDS[language]
    contacts = [{"name": name, "number": number} for name, number in zip(said["people"], NUMBERS)]
    had = [(5, True, True, 40, 184), (0, False, True, 150, 412), (3, True, False, 205, 0),
           (6, False, True, 1290, 63), (1, True, True, 1580, 247), (0, True, True, 1702, 95),
           (7, True, False, 2960, 0), (4, False, True, 3105, 731), (2, False, False, 4400, 0),
           (0, False, True, 5900, 128)]
    calls = [{"number": NUMBERS[who], "incoming": came, "answered": taken,
              "at_millis": NOON - ago * MINUTE, "seconds": seconds}
             for who, came, taken, ago, seconds in reversed(had)]
    messages = []
    for at, (who, text, came) in enumerate([
            (4, said["last"][4], False), (3, said["last"][3], True), (2, said["last"][2], True),
            (1, said["last"][1], False), (5, said["last"][0], True)]):
        messages.append({"number": NUMBERS[who], "text": text, "incoming": came,
                         "at_millis": NOON - (5 - at) * 5 * HOUR})
    for at, text in enumerate(said["talk"]):
        messages.append({"number": NUMBERS[0], "text": text, "incoming": at % 2 == 0,
                         "at_millis": NOON - (30 - at * 4) * MINUTE})
    return {"contacts": contacts, "calls": calls, "messages": messages}


def chittak(work, language):
    """An account ready, its chats made up: Chittak's demo build opens the
    chats it is given and asks no server about them."""
    said = WORDS[language]
    who = [str(uuid.UUID(bytes=bytes([n] * 16))) for n in range(1, 10)]
    account = {"tokens": {"accessToken": "a", "accessTokenExpiresAt": "2099-01-01T00:00:00Z",
                          "refreshToken": "r", "userId": who[8], "deviceId": who[7]},
               "signer": None, "user": who[8], "phone": NUMBERS[8]}
    people = {who[n]: {"name": name, "phone": number}
              for n, (name, number) in enumerate(zip(said["people"][:8], NUMBERS))}
    chats = {who[0]: with_photo(said["talk"], who[0], who[8]),
             who[7]: with_files(said["documents"])}
    for n, (person, text, out) in enumerate(zip((5, 1, 2, 3, 4), said["last"],
                                                (False, True, False, True, True))):
        chats[who[person]] = [line(50 + n, out, text, 90 + n * 7 * 60, "Read" if n else "Delivered")]
    stored = {"account": account, "people": people}
    stored |= {f"m/{user}/0": messages for user, messages in chats.items()}
    given = {"stored": {key: json.dumps(value) for key, value in stored.items()},
             "own": lake_photo(chats[who[0]])}
    yield Demo(work, "chittak", language, **given)
    yield Demo(work, "chittak", language, **given).tap(said["people"][0])
    call = {"en": "Call", "uz": "Qoʻngʻiroq", "ru": "Звонок"}[language]
    yield Demo(work, "chittak", language, True, **given).tap(said["people"][7])
    yield Demo(work, "chittak", language, **given).tap(said["people"][0]).tap(call)


def line(number, out, text, ago, status="Read", **more):
    """A message of Chittak, so many minutes ago."""
    return {"id": f"{number:08d}-1111-4000-8000-000000000000", "out": out, "what": "Text",
            "text": text, "at": NOON - ago * MINUTE, "status": status} | more


def file_of(name, media, kind, size, **more):
    held = {"id": str(uuid.UUID(int=0)), "key": "", "size": size, "media": media, "name": name,
            "kind": kind}
    return {"File": [held | more, "Here"]}


def with_photo(talk, other, me):
    """The first chat: a quote, a photo, what was set to them."""
    said = [line(n, n % 2 == 1, text, 30 - n * 4) for n, text in enumerate(talk)]
    said[2]["reactions"] = [(me, "👍")]
    said[3]["quote"] = {"message": said[2]["id"], "author": other, "text": talk[2]}
    said[4]["held"] = file_of("lake.jpg", "Photo", "image/jpeg", 90_000, width=900, height=675)
    said[4]["reactions"] = [(me, "🔥")]
    said[5]["status"] = "Delivered"
    return said


def with_files(documents):
    """Another: documents, a song and voices."""
    (plan, text), (budget, sums) = documents[:2]
    song = file_of("Navo - Chorvoq.mp3", "Audio", "audio/mpeg", 3_870_000, lasts=242_000)
    voice = [file_of("voice.ogg", "Voice", "audio/ogg", 21_000, lasts=lasts)
             for lasts in (7_000, 12_000)]
    return [line(80, False, "", 2900, held=file_of(plan, "File", "text/plain", len(text) * 40)),
            line(81, True, "", 2890, held=file_of(budget, "File", "text/csv", len(sums) * 90)),
            line(82, False, "", 2880, held=voice[0]), line(83, True, "", 2875, held=voice[1]),
            line(84, False, "", 2870, held=song), line(85, True, "👍", 2865)]


def lake_photo(talk):
    """The photo of the first chat, where the app keeps it."""
    photo = Path(tempfile.gettempdir(), "bek-shots-lake.jpg")
    if not photo.exists():
        drawn(mountain_lake(900, 675), 900, 675).convert("RGB").save(photo, quality=88)
    return {f"media/{talk[4]['id']}.jpg": photo}


def contacts(work, language):
    phone = book(language)
    yield Screen(work, "contacts", language, phone=phone)
    yield Screen(work, "contacts", language, phone=phone).tap(WORDS[language]["people"][0])
    yield Screen(work, "contacts", language, True, phone=phone)


def messages(work, language):
    phone = book(language)
    yield Screen(work, "messages", language, phone=phone)
    yield Screen(work, "messages", language, True, phone=phone).tap(WORDS[language]["people"][0])
    number = {"en": "Phone number", "uz": "Telefon raqami", "ru": "Номер телефона"}[language]
    yield Screen(work, "messages", language, phone=phone).tap("edit").tap(number).type("+99890")


def phone(work, language):
    tabs = {"en": ("Recents", "Contacts"), "uz": ("Soʻnggilar", "Kontaktlar"),
            "ru": ("Недавние", "Контакты")}[language]
    held = book(language)
    typed = Screen(work, "phone", language, phone=held)
    for key in NUMBERS[0]:
        typed.tap(key)
    yield typed
    yield Screen(work, "phone", language, phone=held).tap(tabs[0])
    yield Screen(work, "phone", language, True, phone=held).tap(tabs[1])


SHARED = {}


def shared(language):
    """The shared files in `language`, made once a run."""
    if language not in SHARED:
        folder = Path(tempfile.mkdtemp(prefix=f"bek-files-{language}-"))
        SHARED[language] = demo.shared(folder / "files", WORDS[language]["documents"])
    return SHARED[language]


def files(work, language):
    held, documents = shared(language), WORDS[language]["documents"]
    browse = {"en": "Browse", "uz": "Koʻrish", "ru": "Обзор"}[language]
    docs = {"en": "Documents", "uz": "Hujjatlar", "ru": "Документы"}[language]
    settle = ["wait:1500"]
    yield Screen(work, "files", language, files=held).then(*settle)
    yield Screen(work, "files", language, files=held).then(*settle).tap(browse)
    yield Screen(work, "files", language, files=held).tap(browse).tap(docs, which=-1) \
        .tap(documents[0][0])


def photos(work, language):
    held, settle = shared(language), ["wait:2500"]
    yield Screen(work, "photos", language, files=held).then(*settle)
    for place in ("201,215", "201,390"):
        yield Screen(work, "photos", language, files=held).then(*settle, f"tap:{place}", "wait:900")


def on_device(app, language, dark, *words):
    """A screen of `app` taken on the device, as a picture."""
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder, "screen.ppm")
        subprocess.run([DEVICE, package(app), out, LOCALES[language], "dark" if dark else "light",
                        *map(str, words)], check=True)
        return Image.open(out).convert("RGB")


def device_tree(app, language, *words):
    with tempfile.TemporaryDirectory() as folder:
        done = subprocess.run([DEVICE, package(app), Path(folder, "s.ppm"), LOCALES[language],
                               "light", *map(str, words), "tree"],
                              check=True, capture_output=True, text=True)
        return done.stdout


def music(work, language):
    held = shared(language)
    yield on_device("music", language, False, f"files={held}", "song=74:242",
                    tap_on("music", language, "Chorvoq", f"files={held}", "song=74:242"))
    for dark, song, at in ((False, "Tong shamoli", "97:214"), (True, "Registon", "151:263")):
        given = [f"files={held}", f"song={at}"]
        first = tap_on("music", language, song, *given)
        bar = tap_on("music", language, song, *given, first, which=-1)
        yield on_device("music", language, dark, *given, first, bar)


def tap_on(app, language, words, *given, which=0):
    places = found(device_tree(app, language, *given), words)
    x, y = places[which]
    return f"tap:{x},{y}"


def camera(work, language):
    held = shared(language)
    views = sorted((held / "Pictures").glob("*.jpg"), reverse=True)
    video = {"en": "Video", "uz": "Video", "ru": "Видео"}[language]
    for number, mode in ((0, None), (3, video)):
        view = Path(work, "view.rgba")
        picture = Image.open(views[number]).convert("RGBA")
        view.write_bytes(picture.tobytes())
        given = [f"camera={picture.width}x{picture.height}:{view}", f"files={held}"]
        if mode:
            given.append(tap_on("camera", language, mode, *given))
        yield on_device("camera", language, bool(mode), *given)


def weather(work, language):
    hour, day = 3600, 86400
    now, midnight = NOON // 1000, NOON // 1000 - 12 * 3600

    def report(offset, current, hours, days):
        names = ("temperature_2m", "apparent_temperature", "relative_humidity_2m", "dew_point_2m",
                 "weather_code", "is_day", "wind_speed_10m", "wind_direction_10m", "pressure_msl",
                 "surface_pressure", "uv_index")
        temperatures, codes, wet = hours
        local = (now + offset) % day // hour
        return {
            "at": NOON, "air": {"us_aqi": current[11], "pm2_5": current[12]},
            "weather": {
                "offset": offset, "now": dict(zip(names, current)),
                "hours": [{"at": now + n * hour, "temperature": temperatures[n],
                           "code": codes[n], "day": 7 <= (local + n) % 24 < 17, "wet": wet[n]}
                          for n in range(24)],
                "days": [{"at": midnight + 5 * hour - offset + n * day, "code": code,
                          "highest": high, "lowest": low, "wet": rain, "fall": fall,
                          "sunrise": midnight + 5 * hour - offset + n * day + 7 * hour + 300,
                          "sunset": midnight + 5 * hour - offset + n * day + 17 * hour + 480}
                         for n, (code, high, low, rain, fall) in enumerate(days)],
            }}

    sunny = report(5 * hour, (17.2, 16.1, 38, 3.1, 1, 1, 7.4, 45, 1021, 971, 3.2, 46, 11),
                   ([17, 18, 18, 17, 16, 14, 12, 11, 10, 9, 8, 8, 7, 6, 6, 5, 5, 5, 6, 8, 11, 13, 15,
                     17], [1, 1, 2, 2, 2, 1, 0, 0, 0, 0, 1, 2, 2, 2, 1, 0, 0, 0, 0, 0, 1, 1, 2, 2],
                    [0] * 24),
                   [(1, 18, 5, 0, 0), (2, 17, 6, 5, 0), (3, 14, 7, 20, 0), (61, 11, 6, 75, 4.2),
                    (2, 13, 4, 10, 0), (0, 15, 3, 0, 0), (0, 17, 4, 0, 0)])
    cloudy = report(5 * hour, (14.6, 13.8, 47, 3.4, 2, 1, 5.1, 90, 1022, 940, 2.6, 58, 15),
                    ([15] * 24, [2] * 24, [0] * 24), [(2, 16, 3, 0, 0)] * 7)
    rainy = report(0, (9.4, 6.8, 88, 7.5, 61, 0, 18.4, 230, 1006, 1003, 0, 31, 6),
                   ([9, 9, 10, 10, 11, 11, 11, 11, 10, 10, 9, 9, 9, 8, 8, 8, 8, 7, 7, 7, 7, 7, 8, 8],
                    [61, 61, 63, 63, 61, 3, 3, 2, 2, 3, 61, 61, 63, 65, 63, 61, 3, 3, 3, 2, 2, 2, 3, 3],
                    [80, 85, 92, 88, 60, 30, 20, 10, 10, 25, 55, 70, 90, 95, 85, 60, 30, 20, 15, 5, 5,
                     5, 10, 20]),
                   [(63, 11, 7, 92, 6.4), (61, 10, 6, 80, 3.1), (3, 9, 4, 25, 0), (2, 8, 2, 10, 0),
                    (80, 10, 5, 85, 5.6), (3, 9, 5, 30, 0.2), (71, 4, 0, 60, 1.8)])
    ids = (1512569, 1216265, 2643743)
    listed = [{"id": number, "name": name, "region": region, "latitude": 41.0 - n, "longitude": 69.0}
              for n, (number, (name, region)) in enumerate(zip(ids, CITIES[language]))]
    reports = dict(zip(map(str, ids), (sunny, cloudy, rainy)))

    def stored(shown):
        return {"cities": json.dumps({"list": listed, "shown": ids[shown]}, ensure_ascii=False),
                "reports": json.dumps(reports)}
    more = {"en": "City", "uz": "Shahar", "ru": "Город"}[language]
    yield Screen(work, "weather", language, stored=stored(0))
    yield Screen(work, "weather", language, True, stored(2))
    yield Screen(work, "weather", language, stored=stored(0)).then("scroll:268,700,0,900", "wait:60")
    yield Screen(work, "weather", language, stored=stored(0)).tap(more)


# The vault's own master password in the demo.
MASTER = "tulip river lantern 42"


def vault(work, language):
    again, create, add, generate, use, save, unlock = {
        "en": ("The same once more", "Create the vault", "Add a password", "Generate", "Use it",
               "Save", "Unlock"),
        "uz": ("Xuddi shunisini yana", "Seyfni yaratish", "Parol qoʻshish", "Yaratish",
               "Shuni olish", "Saqlash", "Ochish"),
        "ru": ("То же самое ещё раз", "Создать сейф", "Добавить пароль", "Создать", "Взять этот",
               "Сохранить", "Открыть"),
    }[language]
    made = Screen(work, "vault", language).type(MASTER).tap(again).type(MASTER).tap(create)
    made.then("wait:900")
    for entry, name, website in WORDS[language]["vault"]:
        made.tap(add).type(entry)
        fields(made, name, website)
        made.tap(generate).then("wait:200").tap(use).tap(save).then("wait:700", "back", "wait:100")
    made.run(Path(work, "made.png"))
    kept = Path(work, "vault")
    shutil.copytree(Path(work, "data"), kept)

    def opened(dark=False):
        screen = Screen(work, "vault", language, dark)
        screen.kept = kept
        return screen.type(MASTER).tap(unlock).then("wait:900")
    entries = WORDS[language]["vault"]
    locked = Screen(work, "vault", language, True)
    locked.kept = kept
    yield opened()
    yield opened().tap(entries[0][0])
    yield opened().tap(add).type(entries[1][0]).tap(generate).then("wait:300")
    yield locked


def fields(screen, name, website):
    """The user's name and the site typed into their fields."""
    tree = screen.run(screen.work / "step.png", tree=True)
    inputs = [tuple(map(float, place)) for place in
              re.findall(r"input \[.*?@(-?[\d.]+),(-?[\d.]+) ([\d.]+)x([\d.]+)", tree)]
    x, y, width, height = inputs[1]
    screen.then(f"tap:{round(x + width / 2)},{round(y + height / 2)}", "wait:60").type(name)
    if website:
        screen.tap("gmail.com").type(website)


SHOTS = {
    "calculator": calculator, "calendar": calendar, "camera": camera, "chittak": chittak,
    "clock": clock,
    "contacts": contacts, "files": files, "messages": messages, "music": music, "notes": notes,
    "phone": phone, "photos": photos, "todo": todo, "todo-cs": todo_cs, "vault": vault,
    "weather": weather,
}


def take(app, language):
    folder = STORE / "pages" / app / "shots"
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob(f"{language}-*"):
        old.unlink()
    with tempfile.TemporaryDirectory(prefix="bek-shots-") as work:
        for number, screen in enumerate(SHOTS[app](work, language), 1):
            if isinstance(screen, Screen):
                out = Path(work, "out.png")
                screen.then("wait:700").run(out)
                screen = Image.open(out).convert("RGB")
            save(screen, folder, f"{language}-{number}")


def save(picture, folder, name):
    """Saved small: a screen with photos on it as a JPEG, any other as a PNG
    of 256 colors, which no eye tells from all of them."""
    if picture.getcolors(8_000) is None:
        picture.save(folder / f"{name}.jpg", quality=90, subsampling=0, optimize=True)
    else:
        picture.quantize(256, dither=Image.Dither.NONE).save(folder / f"{name}.png", optimize=True)


if __name__ == "__main__":
    for app in sys.argv[1:] or SHOTS:
        for language in LOCALES:
            take(app, language)
        print(app, flush=True)
    for folder in SHARED.values():
        shutil.rmtree(folder.parent, ignore_errors=True)
