# bek-family's store

The repository of Bek apps that [bek-browser](https://github.com/bek-family/bek-browser)
opens by default, and a Bek OS phone can name: each app built from its own
repository at the commit `apps.list` names, signed by bek-family's
publisher key, and listed in an index the repository's key signs.

```
url: https://bek-family.github.io/store
key: b0531834dd3facc0df47934664f1698e8743b026cb72be14ae25c98f2639f44f
```

**Bek Store**, the program that shows it, is on the
[releases page](https://github.com/bek-family/store/releases/latest), for
Linux (`sudo apt install ./bek-store_0.1.0_amd64.deb`: Ubuntu 26.04,
Debian 14) and for Android 9 and later (`bek-store-0.1.0.apk`). Its source is
in [bek-browser](https://github.com/bek-family/bek-browser).

A browser or a phone installs an app only when it is what `index.json`
says it is — its size, SHA-256, publisher and manifest — and `index.sig`,
over the index, holds for the key above. Updates come only from the same
publisher (`s2ky2mqttooefye64yzs2nydwm`).

| App | What |
|---|---|
| calculator | Add, subtract, multiply and divide, with brackets |
| calendar | The month, its days and your events, with reminders at their times |
| camera | Take photos and videos (a phone's camera) |
| chittak | Messages encrypted end to end, with Chittak |
| clock | Alarms on time, a clock, a stopwatch and a timer |
| contacts | The people you call and write to |
| files | Browse and manage your files |
| messages | Text messages (a phone's) |
| music | Play your songs |
| notes | Write notes, kept as you type |
| phone | Calls (a phone's) |
| photos | Your photos and videos, day by day |
| todo | Tasks to do — written in Python |
| todo-cs | Tasks to do — the same, written in C# |
| vault | Your passwords, sealed under one master password, never on the network |
| weather | The weather now, for 24 hours and for a week, and the air's quality, from Open-Meteo |

## What a store shows of them

Each app has its page in `pages/<app>/`: `page.toml` (its category, its
description and what is new, in English, Uzbek and Russian), `icon.png` and
its screenshots in each language, `shots/<language>-<number>`. The store's
front is `front/front.toml`: its banners and its shelves. `bek-app index`
lists all of it in `index.json`, each picture by its size and SHA-256, so
that a store shows only what was signed. `art/` draws the icons and the
banners (`draw.py`) and takes the screenshots again (`shots.py`), in apps
filled with made-up people and places.

## Publishing

`apps.list` names each app, its repository and the commit published. After
changing it:

```sh
./publish.sh                                   # every app built, signed, indexed
git add -A && git commit -m "…" && git push     # GitHub Pages serves it
```

`publish.sh` needs [bek-app](https://github.com/bek-family/bek-sdk)
(`BEK_APP`), the publisher's and the repository's keys
(`~/.config/bek-family/keys/`, never here: who has them publishes as
bek-family), and each app's toolchain: Rust's `wasm32-wasip2`,
componentize-py (`COMPONENTIZE_PY`) for Python, the .NET SDK for C#. `APPS`
names a folder of the apps' checkouts to build in, each at its listed
commit; else they are cloned into `work/`.
