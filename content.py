# Textos de la web. Para anadir un proyecto, copia uno de la lista PROJECTS,
# cambialo y ejecuta: python build.py
# En "body", un texto es un parrafo y una lista de textos es una lista con puntos.

GITHUB = 'https://github.com/Ducktectif'
CURSEFORGE = 'https://www.curseforge.com/members/ducktectif/projects'
KOFI = 'https://ko-fi.com/ducktectif'
SITE = 'https://ducktectif.github.io'

# Enlaces de invitacion de los Google Groups de testers (uno por app).
# Mientras empiecen por PENDIENTE, el boton sale desactivado con el texto "Pronto".
# Pasos para crearlos en TESTERS-PENDIENTE.md.
# Con /about: la pagina del grupo a secas le ensena "No tienes permiso" a quien no ha iniciado sesion.
TESTER_GROUPS = {
    'kamo': 'https://groups.google.com/g/kamo-testers/about',
    'duckpad': 'https://groups.google.com/g/duckpad-testers/about',
}
# Formulario del buzon de pistas (opiniones, ideas y fallos). Mismo truco: PENDIENTE = boton "Pronto".
TIPS_FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSfmpzJFJBTSO6Q-pgQAmvssq6LlivC8PLqnM-qeLZ0AyvnI4w/viewform'

UI = {
    'en': {
        'lang_name': 'English', 'other': 'es', 'other_label': 'Español',
        'title': 'ducktectif: games, apps and gadgets with ducks in them',
        'description': 'Portfolio of ducktectif: a GeoGuessr-style casino game, a handmade ESP32 tamagotchi, a Minecraft mod, Android apps and Windows tools.',
        'skip': 'Skip to content',
        'nav_cases': 'Cases', 'nav_how': 'How I work',
        'theme': 'Switch between light and dark',
        'bio': 'I make small things with ducks in them: games, Android apps, desktop tools and a handmade ESP32 tamagotchi.',
        'profile_github': 'GitHub profile', 'profile_curseforge': 'CurseForge', 'profile_kofi': 'Ko-fi',
        'badge': 'Detective file', 'badge_closed': 'Closed cases', 'badge_open': 'Open cases',
        'badge_spec': 'Specialty', 'badge_spec_val': 'Anything with a duck in it',
        'cases_title': 'Case files',
        'cases_intro': 'Every project gets a file. Open one to see what it does, how it is built and where to get it.',
        'solved': 'Closed cases', 'open': 'Open cases',
        'open_intro': 'Still in progress. Neither is published yet.',
        'board_note': 'Both are Android apps. Both are waiting for Google Play.',
        'case': 'Case', 'open_case': 'Open the case file',
        'status': {'released': 'Released', 'built': 'Delivered', 'dev': 'In development'},
        'how_title': 'How I work',
        'how': [
            'I decide what to build and how it should behave, and I test it on the real thing: a phone, a breadboard, a Minecraft server, a LAN party with friends.',
            'I write the code with Claude Code, an AI coding assistant, at my side: it helps me write and review it, and I try every change, find what fails and decide how to fix it.',
        ],
        'tools_title': 'What I have used so far',
        'tools': [
            ('Languages', 'C++, Kotlin, Python, TypeScript, Go, Java'),
            ('Frameworks', 'Next.js, Electron, Jetpack Compose, Fabric, PlatformIO'),
            ('Hardware', 'ESP32, soldering on perfboard, multimeter'),
            ('3D', 'Autodesk Fusion, Blender, a Bambu Lab P1S printer'),
        ],
        'back': 'All case files',
        'facts': 'Facts', 'gallery': 'Evidence', 'exhibit': 'Exhibit', 'next': 'Next case',
        'footer': 'Made by ducktectif. The code of this site is on',
        'stats': 'I count visits without cookies and without storing personal data, using',
        'no_images': 'No screenshots yet.',
        'open_testers': 'Got an Android phone? Try Kamo and DuckPad before they come out on Google Play.',
        'wanted_title': 'Witnesses wanted',
        'testers_link': 'sign up as a tester', 'testers_btn': 'Sign up as a tester',
        'testers': {
            'title': 'Witnesses wanted: test Kamo and DuckPad · ducktectif',
            'description': 'Sign up to try Kamo and DuckPad, two Android apps by ducktectif, before they come out on Google Play.',
            'h1': 'Witnesses wanted', 'h1_aside': '(testers, really)',
            'lead': 'Kamo and DuckPad are my two open cases: Android apps that already work and that I want to publish on Google Play. Before that, Google asks for at least 12 people to test each one for 14 days in a row. I am gathering those people now: as soon as a group has enough people, I open the test for that app.',
            'groups_note': 'There is one group per app. Join the one you want to try, or both.',
            'signin': 'Opens in Google Groups. Sign in there and press Join group.',
            'join': 'Join the testers group', 'join_aria': 'Join the {app} testers group',
            'soon': 'Soon', 'soon_note': 'This group is not open yet.',
            'needs': 'You need',
            'how_title': 'How it works',
            'steps': [
                'You join the group with your Google account. For now it is just a list: there is nothing to install yet.',
                'When the group has enough people, I prepare the test version on Google Play and email everyone the link.',
                'You open the link, accept the invitation to test and install the app from Google Play like any other. New versions arrive by themselves.',
                'You use it as you normally would and tell me what breaks or feels odd, by replying to my emails or from the app\'s Google Play page, where testers can send private feedback.',
            ],
            'facts_title': 'Good to know',
            'facts': [
                ('What you need', 'An Android phone or tablet and a Google account.'),
                ('How long', 'Google counts 14 days in a row from when you accept the invitation, so please stay in until then. After that, stay or leave as you like.'),
                ('Cost', 'Nothing. The test versions are free.'),
                ('Your email', 'Only Google Play and I see it. Other testers cannot see who is in the group.'),
                ('Leaving', 'Any time, from the group page.'),
            ],
            'faq_title': 'Questions for the detective',
            'faq': [
                ('When does the test start?', 'When the group for that app has enough people: Google asks for 12, and I wait for a few more in case someone drops out. Until then you do not have to do anything; I will email you when it is ready.'),
                ('Does it cost anything?', 'No. Neither the test nor the test versions.'),
                ('Do I need a Gmail address?', 'You need a Google account. It can be Gmail or another email registered with Google, but it has to be the same account you use for Google Play on your phone.'),
                ('What if the app crashes?', 'That is what the test is for. Tell me what you were doing when it happened; that is usually enough for me to reproduce it.'),
                ('What if I leave before the 14 days?', 'You can, no problem. You just will not count towards the 12 people Google asks for, so if you can, stay until then.'),
                ('How many emails will I get?', 'One when the test opens, and one for each new version worth trying. No advertising.'),
                ('Does DuckPad work with Mac, Linux or consoles?', 'I have only tested it with Windows 10 and 11, which is what it is made for. If you try it somewhere else, I would like to know what happens.'),
                ('What happens when the app comes out on Google Play?', 'You keep the app and keep getting updates. If you prefer the public version, leave the testing programme from the app\'s Google Play page.'),
                ('Can I bring someone else?', 'Yes: send them this page. Everyone joins with their own account.'),
            ],
        },
        'tips': {
            'title': 'Tip line',
            'lead': 'Tried something of mine and have an opinion, an idea or a bug to report? Leave it here. It is a short form, for any project, and you do not need to have signed up as a tester.',
            'note': 'I read everything. Nothing gets published without your permission.',
            'btn': 'Leave a tip', 'soon': 'Soon', 'soon_note': 'The form is not open yet.',
        },
    },
    'es': {
        'lang_name': 'Español', 'other': 'en', 'other_label': 'English',
        'title': 'ducktectif: juegos, apps y aparatos con patos dentro',
        'description': 'Portfolio de ducktectif: un juego de casino tipo GeoGuessr, un tamagotchi hecho a mano con ESP32, un mod de Minecraft, apps de Android y programas para Windows.',
        'skip': 'Saltar al contenido',
        'nav_cases': 'Casos', 'nav_how': 'Cómo trabajo',
        'theme': 'Cambiar entre claro y oscuro',
        'bio': 'Hago cosas pequeñas con patos dentro: juegos, apps de Android, programas de escritorio y un tamagotchi con ESP32.',
        'profile_github': 'Perfil de GitHub', 'profile_curseforge': 'CurseForge', 'profile_kofi': 'Ko-fi',
        'badge': 'Ficha del detective', 'badge_closed': 'Casos cerrados', 'badge_open': 'Casos abiertos',
        'badge_spec': 'Especialidad', 'badge_spec_val': 'Todo lo que lleve un pato',
        'cases_title': 'Expedientes',
        'cases_intro': 'Cada proyecto tiene su expediente. Ábrelo para ver qué hace, cómo está hecho y dónde conseguirlo.',
        'solved': 'Casos cerrados', 'open': 'Casos abiertos',
        'open_intro': 'Siguen en marcha. Ninguno está publicado todavía.',
        'board_note': 'Las dos son apps de Android. Las dos esperan a Google Play.',
        'case': 'Caso', 'open_case': 'Abrir el expediente',
        'status': {'released': 'Publicado', 'built': 'Entregado', 'dev': 'En desarrollo'},
        'how_title': 'Cómo trabajo',
        'how': [
            'Decido qué hacer y cómo se tiene que comportar, y lo pruebo en lo real: un móvil, una protoboard, un servidor de Minecraft, una partida en red con amigos.',
            'Programo yo, con Claude Code como asistente: me ayuda a escribir y revisar el código, y yo pruebo cada cambio, encuentro lo que falla y decido cómo arreglarlo.',
        ],
        'tools_title': 'Lo que he usado hasta ahora',
        'tools': [
            ('Lenguajes', 'C++, Kotlin, Python, TypeScript, Go, Java'),
            ('Frameworks', 'Next.js, Electron, Jetpack Compose, Fabric, PlatformIO'),
            ('Hardware', 'ESP32, soldadura en placa perforada, multímetro'),
            ('3D', 'Autodesk Fusion, Blender, una impresora Bambu Lab P1S'),
        ],
        'back': 'Todos los expedientes',
        'facts': 'Ficha', 'gallery': 'Pruebas', 'exhibit': 'Prueba', 'next': 'Siguiente caso',
        'footer': 'Hecho por ducktectif. El código de esta web está en',
        'stats': 'Cuento las visitas sin cookies y sin guardar datos personales, con',
        'no_images': 'Todavía no hay capturas.',
        'open_testers': '¿Tienes Android? Prueba Kamo y DuckPad antes de que salgan en Google Play.',
        'wanted_title': 'Se buscan testigos',
        'testers_link': 'apúntate como tester', 'testers_btn': 'Apuntarme como tester',
        'testers': {
            'title': 'Se buscan testigos: prueba Kamo y DuckPad · ducktectif',
            'description': 'Apúntate para probar Kamo y DuckPad, dos apps de Android de ducktectif, antes de que salgan en Google Play.',
            'h1': 'Se buscan testigos', 'h1_aside': '(bueno, testers)',
            'lead': 'Kamo y DuckPad son mis dos casos abiertos: apps de Android que ya funcionan y que quiero publicar en Google Play. Antes, Google pide que al menos 12 personas prueben cada una durante 14 días seguidos. Estoy reuniendo a esas personas: en cuanto un grupo tenga gente suficiente, abro el test de esa app.',
            'groups_note': 'Hay un grupo por app. Únete al de la que quieras probar, o a los dos.',
            'signin': 'Se abre en Google Groups. Inicia sesión allí y pulsa Unirse al grupo.',
            'join': 'Unirme al grupo de testers', 'join_aria': 'Unirme al grupo de testers de {app}',
            'soon': 'Pronto', 'soon_note': 'Este grupo aún no está abierto.',
            'needs': 'Necesitas',
            'how_title': 'Cómo funciona',
            'steps': [
                'Te unes al grupo con tu cuenta de Google. De momento es solo una lista: todavía no hay nada que instalar.',
                'Cuando el grupo tenga gente suficiente, preparo la versión de prueba en Google Play y os escribo a todos con el enlace.',
                'Abres el enlace, aceptas la invitación al test y la instalas desde Google Play como cualquier otra app. Las versiones nuevas te llegan solas.',
                'La usas como la usarías normalmente y me cuentas lo que falle o se te haga raro, respondiendo a mis correos o desde la ficha de la app en Google Play, donde los testers pueden mandar comentarios privados.',
            ],
            'facts_title': 'Lo que conviene saber',
            'facts': [
                ('Qué necesitas', 'Un móvil o una tablet Android y una cuenta de Google.'),
                ('Cuánto dura', 'Google cuenta 14 días seguidos desde que aceptas la invitación, así que te pido que sigas dentro hasta entonces. Después, te quedas o te vas, como prefieras.'),
                ('Cuánto cuesta', 'Nada. Las versiones de prueba son gratis.'),
                ('Tu correo', 'Solo lo vemos Google Play y yo. Los demás testers no ven quién está en el grupo.'),
                ('Salirte', 'Cuando quieras, desde la página del grupo.'),
            ],
            'faq_title': 'Preguntas al detective',
            'faq': [
                ('¿Cuándo empieza el test?', 'Cuando el grupo de esa app tenga gente suficiente: Google pide 12 y espero a unas pocas más por si alguien se baja. Hasta entonces no tienes que hacer nada; te escribiré cuando esté listo.'),
                ('¿Cuesta algo?', 'No. Ni el test ni las versiones de prueba.'),
                ('¿Necesito una cuenta de Gmail?', 'Necesitas una cuenta de Google. Puede ser de Gmail o de otro correo dado de alta en Google, pero tiene que ser la misma con la que usas Google Play en el móvil.'),
                ('¿Y si la app falla?', 'Para eso es el test. Cuéntame qué estabas haciendo cuando pasó; con eso normalmente puedo repetirlo.'),
                ('¿Y si me salgo antes de los 14 días?', 'Puedes, sin problema. Solo que entonces no cuentas para las 12 personas que pide Google, así que, si puedes, aguanta hasta entonces.'),
                ('¿Cuántos correos me van a llegar?', 'Uno cuando abra el test y otro con cada versión nueva que merezca probarse. Nada de publicidad.'),
                ('¿DuckPad funciona con Mac, Linux o consolas?', 'Solo la he probado con Windows 10 y 11, que es para lo que está hecha. Si la pruebas en otro sitio, me interesa saber qué pasa.'),
                ('¿Qué pasa cuando salga en Google Play?', 'Te quedas con la app y sigues recibiendo actualizaciones. Si prefieres la versión pública, sal del programa de pruebas desde la ficha de la app en Google Play.'),
                ('¿Puedo traer a alguien más?', 'Sí: pásale esta página. Cada persona se une con su propia cuenta.'),
            ],
        },
        'tips': {
            'title': 'Buzón de pistas',
            'lead': '¿Has probado algo mío y tienes una opinión, una idea o un fallo que contar? Déjalo aquí. Es un formulario corto, vale para cualquier proyecto y no hace falta estar apuntado como tester.',
            'note': 'Lo leo todo. No se publica nada sin tu permiso.',
            'btn': 'Dejar una pista', 'soon': 'Pronto', 'soon_note': 'El formulario aún no está abierto.',
        },
    },
}

PROJECTS = [
    {
        'slug': 'duckguessr', 'title': 'Duckguessr', 'status': 'released', 'year': '2026',
        'image': 'duckguessr/upside-down', 'hero': 'duckguessr/upside-down',
        'links': [
            ('https://github.com/Ducktectif/duckguessr-releases/releases/latest',
             {'en': 'Download for Windows', 'es': 'Descargar para Windows'}, True),
            ('https://github.com/Ducktectif/duckguessr-releases',
             {'en': 'See it on GitHub', 'es': 'Verlo en GitHub'}, False),
        ],
        'gallery': [
            ('duckguessr/wheel', 'The casino wheel before a round', 'La ruleta del casino antes de una ronda'),
            ('duckguessr/guess', 'Placing a guess on the map while the Owner comments', 'Poniendo el pin en el mapa mientras el dueño comenta'),
            ('duckguessr/victory', 'Victory screen', 'Pantalla de victoria'),
        ],
        'en': {
            'summary': 'GeoGuessr, but it is a casino. A free geography game for Windows to play with friends over LAN.',
            'card': 'Street View duels for 1v1, 2v2 or free for all, with a casino Owner who spins a wheel before every round and does not play fair.',
            'sections': [
                ('What it does', [
                    'You get dropped somewhere in Street View, you put your pin on the map, and whoever is closer wins the round. The difference in points comes off the other player\'s health, like a duel.',
                    'Then the Owner of the casino joins in. Before each round a wheel hands out prizes, and in the harder modes it also punishes: Street View upside down, a pixelated image, a blank map. Punishments stack, chaos events can swap everyone\'s health, and the last mode is a match against the Owner at his own table, with a rigged wheel.',
                    ['1v1, 2v2, free for all and a singleplayer mode to practise.',
                     'Finds the other players on your network by itself, or connects by IP. Also tested over virtual LAN programs to play from different houses.',
                     'Party chat with emotes, a friends list, profiles and achievements.',
                     'In a 1v1, once you have guessed you can watch your rival play live.',
                     'In English and Spanish, Owner included. It updates itself.'],
                ]),
                ('How it is built', [
                    'A desktop app made of three parts: the interface in Next.js and Tailwind, an Electron shell with the installer and the updates, and a local server in Go that ships inside the app, so there is no Docker or database to install. A small browser extension adjusts Street View for the game.',
                    'It started from the open-source code of GeoDuels (AGPL-3.0), an online GeoGuessr-style game, which I turned into a LAN game with its own casino modes.',
                ]),
            ],
            'facts': [('Platform', 'Windows 10 and 11'), ('Built with', 'Next.js, Tailwind, Electron, Go')],
        },
        'es': {
            'summary': 'GeoGuessr, pero en un casino. Un juego de geografía gratis para Windows, para jugar con amigos en red local.',
            'card': 'Duelos en Street View, 1v1, 2v2 o todos contra todos, con un dueño de casino que gira una ruleta antes de cada ronda y no juega limpio.',
            'sections': [
                ('Qué hace', [
                    'Apareces en algún punto de Street View, pones tu pin en el mapa y gana la ronda quien se acerca más. La diferencia de puntos se resta de la vida del rival, como en un duelo.',
                    'Luego entra el dueño del casino. Antes de cada ronda una ruleta reparte premios, y en los modos difíciles también castiga: Street View boca abajo, la imagen pixelada, el mapa en blanco. Los castigos se acumulan, hay eventos que intercambian la vida de todos y el último modo es una partida contra el dueño en su propia mesa, con la ruleta trucada.',
                    ['1v1, 2v2, todos contra todos y un modo de un jugador para practicar.',
                     'Encuentra solo a los demás jugadores de tu red, o se conecta por IP. Probado también con programas de LAN virtual para jugar desde casas distintas.',
                     'Chat de grupo con emotes, lista de amigos, perfiles y logros.',
                     'En un 1v1, cuando ya has apostado, puedes ver jugar a tu rival en directo.',
                     'En inglés y en español, el dueño incluido. Se actualiza solo.'],
                ]),
                ('Cómo está hecho', [
                    'Es una app de escritorio en tres partes: la interfaz en Next.js y Tailwind, Electron para el instalador y las actualizaciones, y un servidor local en Go que va dentro de la app, así que no hay que instalar Docker ni bases de datos. Una pequeña extensión de navegador adapta Street View al juego.',
                    'Partí del código abierto de GeoDuels (AGPL-3.0), un juego online tipo GeoGuessr, y lo convertí en un juego de red local con sus propios modos de casino.',
                ]),
            ],
            'facts': [('Plataforma', 'Windows 10 y 11'), ('Hecho con', 'Next.js, Tailwind, Electron, Go')],
        },
    },
    {
        'slug': 'tamagotchi', 'title': 'Tamagotchi Duck edition', 'status': 'built', 'year': '2026',
        'image': 'tamagotchi/render', 'hero': 'tamagotchi/render',
        'links': [
            ('https://github.com/Ducktectif/Tamagotchi-Duck-edition-firmware',
             {'en': 'Firmware on GitHub', 'es': 'El firmware en GitHub'}, False),
        ],
        'gallery': [
            ('tamagotchi/montaje', 'The two stacked perfboards before going into the case', 'Las dos placas apiladas antes de meterlas en la carcasa'),
            ('tamagotchi/pato', 'The finished duck, switched on', 'El pato terminado y encendido'),
            # el cuadro del patito de la pared lleva a quackprints/ (oculta: no hay otro enlace)
            ('tamagotchi/casa.png', 'Home screen', 'La casa', (69, 14.5, 20.5, 12.5, 'quackprints/')),
            ('tamagotchi/ajedrez.png', 'Chess against the built-in engine', 'Ajedrez contra el motor propio'),
            ('tamagotchi/corre.png', 'Corre pato, a runner minigame', 'Corre pato, un minijuego de correr'),
            ('tamagotchi/concierto.png', 'Concierto, a rhythm game played on the buzzer', 'Concierto, un juego de ritmo con el zumbador'),
            ('tamagotchi/pesca.png', 'Ice fishing', 'Pesca en el hielo'),
            ('tamagotchi/mates.png', 'Telecom maths quiz', 'Mates de teleco'),
        ],
        # visor 3D del montaje: lo genera animacion-montaje/ en el repositorio del tamagotchi (npm run web)
        # y build.py copia src/montaje/ a docs/montaje/. (titulo, entradilla, pestana de la carpeta, cargando, error)
        'model3d': {
            'en': ('How it goes together',
                   'The real case from Fusion and the electronics at their measured sizes, assembled step by step. Click any part to see what it does and which ESP32 pins it uses.',
                   '3D reconstruction', 'Loading the 3D model…',
                   'The 3D model could not be loaded. Reload the page to try again.'),
            'es': ('Cómo se monta',
                   'La carcasa real de Fusion y la electrónica con sus medidas, montadas paso a paso. Pulsa cualquier pieza para ver qué hace y a qué pines del ESP32 va.',
                   'Reconstrucción en 3D', 'Cargando el modelo 3D…',
                   'No se ha podido cargar el modelo 3D. Recarga la página para volver a intentarlo.'),
        },
        'en': {
            'summary': 'A duck tamagotchi I designed, soldered, programmed and 3D printed from scratch, as a present for a friend leaving on Erasmus.',
            'card': 'An ESP32 with a colour screen inside a 3D printed egg: ten minigames, a chess engine that runs on the board and updates over WiFi.',
            'sections': [
                ('What it does', [
                    'The duck hatches from an egg, grows, eats, showers, sleeps at night and never dies. It earns coins in the minigames and by being looked after, and spends them on food and clothes. It also has a pomodoro timer for studying, an alarm clock, exam reminders and 58 achievements.',
                    'Minigames: a runner, a platform jumper, ice fishing, a rhythm game, telecom maths, geography, trivia, cross the road and a casino. Plus chess.',
                ]),
                ('Hardware', [
                    'Everything is soldered on two stacked perfboards: the ESP32 and the buzzer below, the screen on top, the four buttons on a small board under the screen. I designed the case in Fusion around the finished boards, and the webbed feet of the stand in Blender.',
                    ['ESP32 with WiFi, where the whole game runs.',
                     '2.4" ILI9341 colour screen, 240×320, sharing the SPI bus with a microSD card.',
                     'Four buttons that wake the ESP32 from sleep, and a passive buzzer for music.',
                     '1200 mAh LiPo battery with USB-C charging and a power switch.'],
                ]),
                ('The parts I am proudest of', [
                    ['Chess with no internet: an engine in C written for the board, searching on both cores, with a small neural network trained on positions evaluated by Stockfish. It starts around 1300 Elo and adapts to how you play.',
                     'It knows where it is: it scans nearby WiFi networks to get the city and the weather, and sets the clock by NTP. It only keeps the position rounded to 1 km.',
                     'Updates over WiFi from a GitHub repository, checking every file with MD5 and keeping the old version if anything fails halfway.',
                     'The same code also compiles for Windows, with the screen in a window and the buttons on the keyboard, to test without the board.'],
                ]),
                ('Problems I had to solve', [
                    ['The SD card mounted at random. Before touching any solder I wrote serial diagnostic commands. It was the USB-C cable giving bad current.',
                     'The schematic was not what I had soldered: a button and the buzzer were on other pins. I measured each pin from the firmware and fixed the configuration, not the wires.',
                     'A loose contact reset the screen without warning, so the firmware now resends its configuration every 10 seconds.',
                     'The screen flickered during WiFi lookups. Suspecting current spikes from the radio, I lowered the transmit power for those requests.'],
                ]),
                ('How I made it', [
                    'Between 28 November and 11 December 2026: game design, breadboard tests, soldering, case, printing and firmware, about 26,000 lines of C++ with PlatformIO and LovyanGFX.',
                ]),
            ],
            'facts': [('Board', 'ESP32'), ('Firmware', 'C++, PlatformIO, LovyanGFX'), ('Case', 'Fusion, Blender, PLA'), ('Units', 'One, already delivered')],
        },
        'es': {
            'summary': 'Un tamagotchi de pato que diseñé, soldé, programé e imprimí en 3D desde cero, como regalo para un amigo que se va de Erasmus.',
            'card': 'Un ESP32 con pantalla a color dentro de un huevo impreso en 3D: diez minijuegos, un motor de ajedrez que corre en la placa y actualizaciones por WiFi.',
            'sections': [
                ('Qué hace', [
                    'El pato nace de un huevo, crece, come, se ducha, duerme de noche y nunca muere. Gana monedas con los minijuegos y cuidándolo bien, y con ellas compra comida y ropa. Además lleva un pomodoro para estudiar, un despertador, recordatorios de exámenes y 58 logros.',
                    'Minijuegos: correr, saltar de plataforma en plataforma, pesca en el hielo, un juego de ritmo, mates de teleco, geografía, preguntas, cruzar la calle y un casino. Aparte, el ajedrez.',
                ]),
                ('Hardware', [
                    'Todo va soldado en dos placas perforadas apiladas: abajo el ESP32 y el zumbador, arriba la pantalla, y los cuatro botones en una plaquita bajo la pantalla. La carcasa la diseñé en Fusion alrededor de las placas ya montadas, y las patas de la base en Blender.',
                    ['ESP32 con WiFi, donde corre todo el juego.',
                     'Pantalla a color ILI9341 de 2,4", 240×320, que comparte el bus SPI con una microSD.',
                     'Cuatro botones que despiertan al ESP32 del reposo y un zumbador pasivo para la música.',
                     'Batería LiPo de 1200 mAh con carga por USB-C e interruptor.'],
                ]),
                ('Lo que más me gusta', [
                    ['Ajedrez sin internet: un motor en C escrito para la placa, que busca en los dos núcleos, con una red neuronal pequeña entrenada con posiciones evaluadas por Stockfish. Empieza en unos 1300 de Elo y se adapta a cómo juegas.',
                     'Sabe dónde está: escanea las WiFi cercanas para saber la ciudad y el tiempo, y pone la hora por NTP. Solo guarda la posición redondeada a 1 km.',
                     'Se actualiza por WiFi desde un repositorio de GitHub, comprueba cada archivo con MD5 y, si algo falla a medias, sigue con la versión que tenía.',
                     'El mismo código compila para Windows, con la pantalla en una ventana y los botones en el teclado, para probar sin la placa.'],
                ]),
                ('Problemas que tuve que resolver', [
                    ['La SD montaba al azar. Antes de tocar soldaduras escribí órdenes de diagnóstico por el puerto serie. Era el cable USB-C, que daba mala corriente.',
                     'El esquema no era lo soldado: un botón y el zumbador estaban en otros pines. Medí cada pin desde el firmware y corregí la configuración, no los cables.',
                     'Un mal contacto reiniciaba la pantalla sin aviso, así que el firmware le reenvía la configuración cada 10 segundos.',
                     'La pantalla parpadeaba al buscar por WiFi. Sospeché de los picos de corriente de la radio y bajé la potencia de emisión en esas consultas.'],
                ]),
                ('Cómo lo hice', [
                    'Entre el 28 de noviembre y el 11 de diciembre de 2026: diseño del juego, pruebas en protoboard, soldadura, carcasa, impresión y firmware, unas 26.000 líneas de C++ con PlatformIO y LovyanGFX.',
                ]),
            ],
            'facts': [('Placa', 'ESP32'), ('Firmware', 'C++, PlatformIO, LovyanGFX'), ('Carcasa', 'Fusion, Blender, PLA'), ('Unidades', 'Una, ya entregada')],
        },
    },
    {
        'slug': 'dealers-roulette', 'title': "The Dealer's Roulette", 'status': 'released', 'year': '2026',
        'image': 'roulette/wheel', 'hero': 'roulette/mlg',
        'links': [
            ('https://www.curseforge.com/minecraft/mc-mods/the-dealers-roulette',
             {'en': 'Get it on CurseForge', 'es': 'Descargarlo en CurseForge'}, True),
        ],
        'gallery': [
            ('roulette/wheel', 'The 20-slot wheel stopping on a result', 'La ruleta de 20 casillas parándose en un resultado'),
            ('roulette/mini', 'Mini: half your size for three minutes', 'Mini: la mitad de tamaño durante tres minutos'),
            ('roulette/plague', 'Plague: six creepers around you', 'Plaga: seis creepers a tu alrededor'),
            ('roulette/keeps', 'The Croupier keeps one of your items', 'El crupier se queda con uno de tus objetos'),
            ('roulette/death', 'The wheel that spins when a hit would kill you', 'La ruleta que gira cuando un golpe te mataría'),
            ('roulette/dragon', 'A special wheel during the Ender Dragon fight', 'Una ruleta especial durante el combate con el dragón'),
            ('roulette/book', 'The Rules of the House, the book you get on day one', 'Las reglas de la casa, el libro que recibes al empezar'),
        ],
        'en': {
            'summary': 'A Fabric mod for Minecraft: every five minutes, a roulette decides your fate.',
            'card': 'A timer counts down while you play survival. At zero the world freezes and the Croupier spins a wheel: gear, mobs, giant size or a fall from the sky.',
            'sections': [
                ('What it does', [
                    'Play survival as usual while a timer counts down in the corner. When it reaches zero the world freezes, a heartbeat starts and the Croupier spins a 20-slot wheel. While it turns nothing can touch you. Then it stops, and you live with whatever it landed on. Leaving the game will not save you: the wheel waits for you.',
                    'Good results reward you, bad ones collect, and chaos ones bend the rules for a while. Rarer results get narrower slots, from Common to Mythic.',
                    ['MLG: you fall from the sky with a water bucket in hand. One chance.',
                     'Mini and Giant: half or double your size for three minutes.',
                     'Plague: hostile mobs from the area appear around you.',
                     'The Croupier keeps it: a reel runs through your inventory and one item is gone for good.',
                     'Also enchanted gear, an extra heart that stays after death, an obsidian cage, Hardcore with one life left and a rare chance to choose your own fate.'],
                    'Take a hit that would kill you and a different wheel spins first. Bosses get their own wheels too.',
                ]),
                ('How it is built', [
                    'Java on Fabric for Minecraft 26.3, with Fabric API. It works in single player and multiplayer; on a server the mod goes on the server and on every client.',
                ]),
            ],
            'facts': [('Game', 'Minecraft 26.3'), ('Loader', 'Fabric'), ('Built with', 'Java'), ('Modes', 'Single player and multiplayer')],
        },
        'es': {
            'summary': 'Un mod de Fabric para Minecraft: cada cinco minutos, una ruleta decide tu destino.',
            'card': 'Un temporizador baja mientras juegas en supervivencia. Al llegar a cero el mundo se congela y el crupier gira la ruleta: equipo, monstruos, tamaño gigante o una caída desde el cielo.',
            'sections': [
                ('Qué hace', [
                    'Juegas en supervivencia como siempre mientras un temporizador baja en la esquina. Al llegar a cero el mundo se congela, empieza un latido y el crupier gira una ruleta de 20 casillas. Mientras gira, nada te puede tocar. Luego se para, y te toca vivir con lo que haya salido. Salir de la partida no te salva: la ruleta te espera.',
                    'Los resultados buenos te premian, los malos te cobran y los de caos cambian las reglas un rato. Cuanto más raro es un resultado, más estrecha es su casilla, de común a mítico.',
                    ['MLG: caes desde el cielo con un cubo de agua en la mano. Una sola oportunidad.',
                     'Mini y Gigante: la mitad o el doble de tamaño durante tres minutos.',
                     'Plaga: aparecen a tu alrededor los monstruos de la zona.',
                     'El crupier se lo queda: un carrete recorre tu inventario y un objeto desaparece para siempre.',
                     'Además, equipo encantado, un corazón extra que se queda aunque mueras, una jaula de obsidiana, modo extremo con una sola vida y, a veces, elegir tu propio destino.'],
                    'Si recibes un golpe que te mataría, antes gira otra ruleta. Los jefes también tienen la suya.',
                ]),
                ('Cómo está hecho', [
                    'Java sobre Fabric para Minecraft 26.3, con Fabric API. Funciona en un jugador y en multijugador; en un servidor, el mod va en el servidor y en cada cliente.',
                ]),
            ],
            'facts': [('Juego', 'Minecraft 26.3'), ('Cargador', 'Fabric'), ('Hecho con', 'Java'), ('Modos', 'Un jugador y multijugador')],
        },
    },
    {
        'slug': 'ducktape', 'title': 'DuckTape', 'status': 'released', 'year': '2026',
        'image': 'ducktape/icon.png', 'hero': 'ducktape/app',
        'links': [
            ('https://github.com/Ducktectif/ducktape/releases/latest',
             {'en': 'Download for Windows', 'es': 'Descargar para Windows'}, True),
            ('https://github.com/Ducktectif/ducktape',
             {'en': 'See it on GitHub', 'es': 'Verlo en GitHub'}, False),
        ],
        'gallery': [],
        'en': {
            'summary': 'Downloads the audio or video of YouTube links. It installs with one click and keeps itself up to date.',
            'card': 'Paste links, pick a folder, press Download. MP3, M4A, WAV, FLAC or MP4, and it fixes itself when YouTube changes something.',
            'sections': [
                ('What it does', [
                    'You paste one or more links, choose a folder and press Download. Audio comes out as MP3, M4A, WAV or FLAC, video as MP4. It installs for your user only, without admin rights, and nothing else needs to be installed first.',
                    'When YouTube changes something, downloads can stop working. DuckTape updates the part that talks to YouTube every time it opens, so closing and reopening it is usually the fix.',
                    ['On first launch it downloads its components (yt-dlp, ffmpeg and deno).',
                     'It updates yt-dlp on every launch and deno every two weeks.',
                     'When a new DuckTape version is on GitHub, it downloads it and installs it as soon as no downloads are running, then reopens.',
                     'If downloads keep failing, a Repair components button fetches everything again.'],
                ]),
                ('How it is built', [
                    'Python with CustomTkinter for the window, packed with PyInstaller and installed with Inno Setup. The app compares its version with the latest GitHub release and looks for the attached installer, so publishing a release is all it takes to update every copy.',
                ]),
            ],
            'facts': [('Platform', 'Windows'), ('Built with', 'Python, CustomTkinter'), ('Installer', 'PyInstaller, Inno Setup')],
        },
        'es': {
            'summary': 'Descarga el audio o el vídeo de enlaces de YouTube. Se instala con un clic y se actualiza sola.',
            'card': 'Pegas los enlaces, eliges carpeta y pulsas Descargar. MP3, M4A, WAV, FLAC o MP4, y se arregla sola cuando YouTube cambia algo.',
            'sections': [
                ('Qué hace', [
                    'Pegas uno o varios enlaces, eliges carpeta y pulsas Descargar. El audio sale en MP3, M4A, WAV o FLAC, y el vídeo en MP4. Se instala solo para tu usuario, sin permisos de administrador, y no hace falta tener nada instalado antes.',
                    'Cuando YouTube cambia algo, las descargas pueden dejar de funcionar. DuckTape actualiza la pieza que habla con YouTube cada vez que se abre, así que normalmente basta con cerrarla y volver a abrirla.',
                    ['La primera vez descarga sus componentes (yt-dlp, ffmpeg y deno).',
                     'Actualiza yt-dlp cada vez que se abre y deno cada dos semanas.',
                     'Si hay una versión nueva de DuckTape en GitHub, la descarga y la instala en cuanto no haya descargas en marcha, y se vuelve a abrir.',
                     'Si las descargas fallan siempre, el botón Reparar componentes lo vuelve a descargar todo.'],
                ]),
                ('Cómo está hecha', [
                    'Python con CustomTkinter para la ventana, empaquetado con PyInstaller e instalado con Inno Setup. La app compara su versión con la última release de GitHub y busca el instalador adjunto, así que publicar una release basta para actualizar todas las copias.',
                ]),
            ],
            'facts': [('Plataforma', 'Windows'), ('Hecha con', 'Python, CustomTkinter'), ('Instalador', 'PyInstaller, Inno Setup')],
        },
    },
    {
        'slug': 'duckpad', 'title': 'DuckPad', 'status': 'dev', 'year': '2026',
        'image': 'duckpad/controller', 'hero': 'duckpad/controller',
        'links': [
            ('https://github.com/Ducktectif/duckpad',
             {'en': 'See it on GitHub', 'es': 'Verlo en GitHub'}, False),
        ],
        'gallery': [
            ('duckpad/editor', 'The layout editor: move and resize every control', 'El editor: mover y cambiar de tamaño cada control'),
            ('duckpad/home', 'Home screen of the app', 'Pantalla de inicio de la app'),
            ('duckpad/portrait', 'The controller in portrait, with its own layout', 'El mando en vertical, con su propia disposición'),
        ],
        'en': {
            'summary': 'Turns an Android phone or tablet into a Bluetooth controller for Windows. The PC needs no software: you pair it like any other controller.',
            'card': 'Your phone becomes a Bluetooth gamepad for Windows, with every button movable and resizable. Waiting for its Play Store release.',
            'sections': [
                ('What it does', [
                    'The phone advertises itself as a HID gamepad over Bluetooth Low Energy (HID over GATT), so Windows sees a normal controller. Next time, you open the app and Windows connects by itself.',
                    ['Two sticks, D-pad, A, B, X, Y, bumpers, triggers, View, Guide, Menu, L3 and R3, all movable and resizable in an editor.',
                     'Landscape and portrait, each with its own layout.',
                     'Stick dead zone, finer response near the centre, volume buttons as triggers and optional vibration.',
                     'Several phones on one PC show up as separate controllers.',
                     'English and Spanish, light and dark.'],
                ]),
                ('What I had to work out', [
                    ['Windows identifies a controller by its VID and PID. DuckPad has its own pair, 1209:D0CC, registered with pid.codes, instead of borrowing someone else\'s.',
                     'Windows mounts it as a generic DirectInput controller. Games that only accept Xbox controllers need Steam Input, and SDL needs a mapping, so I wrote and tested one for all 21 controls to send to SDL\'s controller database.',
                     'If the app dies with the link open, Windows loses the controller and it has to be paired again, so the session runs in a foreground service with an explicit End session.'],
                ]),
                ('Status', [
                    'It works and is open source (GPL-3.0). Before publishing it on Google Play I still need a developer account and a round of testing with other people.',
                ]),
            ],
            'tester': {'pitch': 'Turns your phone into a Bluetooth controller for Windows, with every button movable and resizable. The PC needs no software.',
                       'needs': 'Android 9 or later, and a Windows PC with Bluetooth.'},
            'facts': [('Platform', 'Android 9 or later, Windows'), ('Built with', 'Kotlin, Bluetooth LE'), ('Tested on', 'Realme 7 5G, Redmi Pad SE'), ('License', 'GPL-3.0')],
        },
        'es': {
            'summary': 'Convierte un móvil o una tablet Android en un mando Bluetooth para Windows. El PC no necesita ningún programa: se empareja como cualquier mando.',
            'card': 'El móvil se convierte en un mando Bluetooth para Windows, con cada botón movible y de tamaño ajustable. Pendiente de salir en la Play Store.',
            'sections': [
                ('Qué hace', [
                    'El móvil se anuncia como mando HID por Bluetooth Low Energy (HID over GATT), así que Windows ve un mando normal. La siguiente vez, abres la app y Windows se conecta solo.',
                    ['Dos sticks, cruceta, A, B, X, Y, gatillos, botones laterales, View, Guide, Menu, L3 y R3, todos movibles y de tamaño ajustable en un editor.',
                     'En horizontal y en vertical, cada uno con su disposición.',
                     'Zona muerta del stick, respuesta más fina cerca del centro, botones de volumen como gatillos y vibración opcional.',
                     'Varios móviles en un PC salen como mandos distintos.',
                     'En inglés y en español, con tema claro y oscuro.'],
                ]),
                ('Lo que tuve que resolver', [
                    ['Windows reconoce un mando por su VID y su PID. DuckPad tiene los suyos, 1209:D0CC, registrados en pid.codes, en vez de tomar prestados los de otro fabricante.',
                     'Windows lo monta como mando genérico DirectInput. Los juegos que solo aceptan mandos de Xbox necesitan Steam Input, y SDL necesita un mapeo, así que escribí y probé uno para los 21 controles para enviarlo a la base de datos de mandos de SDL.',
                     'Si la app se cierra con la conexión abierta, Windows pierde el mando y hay que emparejarlo otra vez, así que la sesión va en un servicio en primer plano con un botón para terminarla.'],
                ]),
                ('Estado', [
                    'Funciona y es de código abierto (GPL-3.0). Antes de publicarla en Google Play me falta la cuenta de desarrollador y una ronda de pruebas con otra gente.',
                ]),
            ],
            'tester': {'pitch': 'Convierte el móvil en un mando Bluetooth para Windows, con cada botón movible y de tamaño ajustable. El PC no necesita ningún programa.',
                       'needs': 'Android 9 o posterior, y un PC con Windows y Bluetooth.'},
            'facts': [('Plataforma', 'Android 9 o posterior, Windows'), ('Hecha con', 'Kotlin, Bluetooth LE'), ('Probada en', 'Realme 7 5G, Redmi Pad SE'), ('Licencia', 'GPL-3.0')],
        },
    },
    {
        'slug': 'kamo', 'title': 'Kamo', 'status': 'dev', 'year': '2026',
        'image': None, 'hero': None, 'glyph': '鴨',
        'links': [],
        'gallery': [],
        'en': {
            'summary': 'A reader for the comics, manga and webtoons you keep on your Android phone. Kamo (鴨) means duck in Japanese.',
            'card': 'A reader for the comics, manga and webtoons on your phone. Kamo (鴨) means duck in Japanese.',
            'sections': [
                ('What it does so far', [
                    'It opens comic archives and folders of images and reads them as volumes. Before showing a page it looks at it: it detects the margins and crops them, splits double pages or pairs single ones, and can draw in grayscale, inverted or with automatic contrast. It keeps your place when any of that changes.',
                    ['Archives: CBZ, CBR, CB7, ZIP, RAR, 7z and PDF.',
                     'Images: JPEG, PNG, WebP, GIF and AVIF.'],
                ]),
                ('How it is built', [
                    'Kotlin and Jetpack Compose. Archives are read with libarchive, junrar and Apache Commons Compress, and PDFs with pdfium. The interface is paper, ink and one muted green taken from a mallard\'s head, so the covers bring the colour.',
                ]),
                ('Status', [
                    'In development, for my own use first. If it holds up, it goes to Google Play.',
                ]),
            ],
            'tester': {'pitch': 'A reader for the comics, manga and webtoons on your phone. It crops the margins, splits double pages and keeps your place.',
                       'needs': 'Android 8 or later, and some comics or manga saved on the phone.'},
            'facts': [('Platform', 'Android 8 or later'), ('Built with', 'Kotlin, Jetpack Compose')],
        },
        'es': {
            'summary': 'Un lector para los cómics, el manga y los webtoons que guardas en el móvil Android. Kamo (鴨) significa pato en japonés.',
            'card': 'Un lector para los cómics, el manga y los webtoons del móvil. Kamo (鴨) significa pato en japonés.',
            'sections': [
                ('Qué hace por ahora', [
                    'Abre archivos de cómic y carpetas de imágenes y los lee como tomos. Antes de enseñar una página la analiza: detecta los márgenes y los recorta, separa las páginas dobles o junta las sueltas, y puede dibujarlas en gris, invertidas o con contraste automático. Si cambias cualquiera de esas cosas, no pierdes por dónde ibas.',
                    ['Archivos: CBZ, CBR, CB7, ZIP, RAR, 7z y PDF.',
                     'Imágenes: JPEG, PNG, WebP, GIF y AVIF.'],
                ]),
                ('Cómo está hecho', [
                    'Kotlin y Jetpack Compose. Los archivos se leen con libarchive, junrar y Apache Commons Compress, y los PDF con pdfium. La interfaz es papel, tinta y un verde apagado sacado de la cabeza del ánade real, para que el color lo pongan las portadas.',
                ]),
                ('Estado', [
                    'En desarrollo, primero para uso propio. Si funciona bien, irá a Google Play.',
                ]),
            ],
            'tester': {'pitch': 'Un lector para los cómics, el manga y los webtoons que guardas en el móvil. Recorta los márgenes, separa las páginas dobles y no pierde por dónde ibas.',
                       'needs': 'Android 8 o posterior, y algún cómic o manga guardado en el móvil.'},
            'facts': [('Plataforma', 'Android 8 o posterior'), ('Hecho con', 'Kotlin, Jetpack Compose')],
        },
    },
]
