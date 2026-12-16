//! An app's screen taken as `bek-preview shot` takes one, on a device that
//! has what the preview has not: a camera, whose view is a picture given,
//! and a speaker that plays what the app asks, so many seconds into it.
//!
//! ```sh
//! device app.wasm out.ppm uz-UZ light|dark [camera=WxH:view.rgba]
//!        [files=folder] [song=SECONDS:LENGTH] [tap:X,Y | tree]…
//! ```

use std::path::PathBuf;
use std::sync::Arc;
use std::time::Duration;

use apphost::{AlarmState, App, AudioAsk, AudioView, Cameras, Manifest, Network, Setup};
use preview::settings::Settings;
use render::{Canvas, Color, Fonts};

/// How often the app is run while it settles, and how many times: long
/// enough for a folder of songs to be read.
const STEP: Duration = Duration::from_millis(30);
const STEPS: usize = 40;

type Failure = Box<dyn std::error::Error>;

/// What the device has for the app.
#[derive(Default)]
struct Has {
    view: Option<(u32, u32, Vec<u8>)>,
    files: Option<PathBuf>,
    /// How far into a song it is when one plays, and how long one is.
    song: (u32, u32),
    playing: AudioView,
}

fn main() -> Result<(), Failure> {
    let given: Vec<String> = std::env::args().skip(1).collect();
    let [component, out, locale, theme, rest @ ..] = given.as_slice() else {
        return Err("device app.wasm out.ppm locale light|dark …".into());
    };
    let dark = theme == "dark";
    let settings = Settings { locale: locale.clone(), dark, fixed_time: true, ..Settings::default() };
    let mut has = Has::default();
    for word in rest {
        has.take(word)?;
    }
    let bytes = std::fs::read(component)?;
    let mut app = start(&bytes, &settings, &has)?;
    let mut fonts = Fonts::new();
    settle(&mut app, &mut has)?;
    for word in rest {
        if let Some(place) = word.strip_prefix("tap:") {
            let (x, y) = place.split_once(',').ok_or("tap:X,Y")?;
            let mut canvas = Canvas::new(settings.width, settings.height);
            draw(&mut app, &settings, &mut canvas, &mut fonts);
            page::tap(app.page().0, settings.viewport(), &mut fonts, (x.parse()?, y.parse()?));
            settle(&mut app, &mut has)?;
        }
    }
    let mut canvas = Canvas::new(settings.width, settings.height);
    draw(&mut app, &settings, &mut canvas, &mut fonts);
    if rest.iter().any(|word| word == "tree") {
        print!("{}", preview::inspect::outline(app.page().0, settings.viewport()));
    }
    let mut picture = format!("P6\n{} {}\n255\n", canvas.width(), canvas.height()).into_bytes();
    picture.extend(canvas.rgba().chunks(4).flat_map(|pixel| &pixel[..3]));
    Ok(std::fs::write(out, picture)?)
}

impl Has {
    fn take(&mut self, word: &str) -> Result<(), Failure> {
        if let Some(view) = word.strip_prefix("camera=") {
            let (size, file) = view.split_once(':').ok_or("camera=WxH:file")?;
            let (width, height) = size.split_once('x').ok_or("camera=WxH:file")?;
            self.view = Some((width.parse()?, height.parse()?, std::fs::read(file)?));
        } else if let Some(folder) = word.strip_prefix("files=") {
            self.files = Some(PathBuf::from(folder));
        } else if let Some(song) = word.strip_prefix("song=") {
            let (at, length) = song.split_once(':').ok_or("song=SECONDS:LENGTH")?;
            self.song = (at.parse::<u32>()? * 1000, length.parse::<u32>()? * 1000);
        }
        Ok(())
    }
}

fn start(component: &[u8], settings: &Settings, has: &Has) -> Result<App, Failure> {
    let manifest = Manifest::of_component(component)?;
    let there = has.view.is_some();
    let data = std::env::temp_dir().join(format!("bek-device-{}", std::process::id()));
    let setup = Setup {
        data,
        context: settings.context(),
        needs: manifest.needs,
        alarm: AlarmState::default(),
        woken: false,
        network: Network::new(&[], false, Arc::new(|| {})),
        origins: Vec::new(),
        shared: has.files.clone(),
        cameras: Cameras { back: there, front: there },
        own_files: None,
        picker: false,
    };
    Ok(App::start(&apphost::engine(None)?, component, setup)?)
}

/// The app run until it has seen what it asked for, the camera's view and
/// the song given to it as a phone gives them.
fn settle(app: &mut App, has: &mut Has) -> Result<(), Failure> {
    for _ in 0..STEPS {
        app.set_audio(has.playing.clone());
        app.update()?;
        for ask in app.take_audio_asks() {
            match ask {
                AudioAsk::Play(path) => {
                    let (position_ms, duration_ms) = has.song;
                    let playing = Some(path);
                    has.playing = AudioView { playing, paused: false, position_ms, duration_ms };
                }
                AudioAsk::Stop => has.playing = AudioView::default(),
                AudioAsk::Pause => has.playing.paused = true,
                AudioAsk::Resume => has.playing.paused = false,
                AudioAsk::Seek(to) => has.playing.position_ms = to,
            }
        }
        if let Some((width, height, rgba)) = &has.view {
            app.put_camera_frame(*width, *height, rgba.clone());
        }
        std::thread::sleep(STEP);
    }
    Ok(())
}

fn draw(app: &mut App, settings: &Settings, canvas: &mut Canvas, fonts: &mut Fonts) {
    canvas.clear(if settings.dark { Color::rgb(0x0E_0E_12) } else { Color::WHITE });
    let (document, images) = app.page();
    page::draw(document, settings.viewport(), canvas, fonts, images);
}
