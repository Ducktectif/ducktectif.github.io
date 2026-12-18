# Testers de Kamo y DuckPad: lo que te toca hacer

La página ya está hecha en la rama `testers`: `docs/testers.html` (inglés) y `docs/es/testers.html` (español). Mientras no pongas las direcciones de los grupos, los botones salen desactivados con el texto "Pronto". Nada está subido.

Para verla en tu PC antes de nada:

```
python build.py
python -m http.server 8000 -d docs
```

y abre http://localhost:8000/es/testers.html

## 1. Crear los dos Google Groups

Hazlo con la cuenta de Google que vayas a usar como ducktectif (la de Play Console). Su nombre visible sale como remitente en los correos al grupo y como propietario en la página del grupo, así que comprueba antes en https://myaccount.google.com/personal-info que no aparece tu nombre real.

En https://groups.google.com pulsa **Crear grupo** y repite esto dos veces:

| Campo | Kamo | DuckPad |
|---|---|---|
| Nombre del grupo | Kamo testers | DuckPad testers |
| Correo del grupo | `kamo-testers` | `duckpad-testers` |
| Descripción | Testers de Kamo, lector de cómics y manga para Android. / Testers for Kamo, a comic and manga reader for Android. | Testers de DuckPad, el móvil como mando Bluetooth para Windows. / Testers for DuckPad, your phone as a Bluetooth controller for Windows. |

Si el correo ya está cogido, prueba `ducktectif-kamo-testers` y `ducktectif-duckpad-testers`.

En el paso de privacidad:

- **Quién puede buscar el grupo:** cualquier usuario de la Web. Así el enlace de la web abre la página del grupo con el botón para unirse a cualquiera.
- **Quién puede unirse al grupo:** cualquier usuario puede unirse.
- **Quién puede ver las conversaciones:** miembros del grupo.
- **Quién puede publicar:** propietarios del grupo. Así solo escribes tú y nadie usa el grupo para mandar spam a los demás.
- **Quién puede ver a los miembros:** administradores del grupo. La página de testers promete que los testers no ven quién más está apuntado; esto es lo que lo cumple.

No añadas miembros en el último paso. Pulsa **Crear grupo**.

Después, en **Configuración del grupo** de cada uno, revisa:

- **Privacidad de los miembros → Quién puede ver las direcciones de correo de los miembros:** administradores del grupo.
- **Políticas de publicación → Quién puede responder en privado a los autores:** miembros del grupo. Así, cuando un tester pulse "Responder" a uno de tus correos, la respuesta te llega a ti.

Prueba rápida: entra en el grupo desde una segunda cuenta (o pide a alguien de confianza que lo haga), mándale un correo de prueba al grupo y comprueba que (1) le llega, (2) no ve la lista de miembros y (3) si responde, la respuesta te llega a ti y no a todo el grupo.

## 2. Pegar las direcciones en la web

La dirección de cada grupo es la de su página, por ejemplo `https://groups.google.com/g/kamo-testers`.

En `content.py`, arriba del todo, cambia los marcadores:

```python
TESTER_GROUPS = {
    'kamo': 'https://groups.google.com/g/kamo-testers',
    'duckpad': 'https://groups.google.com/g/duckpad-testers',
}
```

Si solo tienes uno listo, deja el otro con su `PENDIENTE_...`: ese seguirá saliendo como "Pronto".

Luego genera la web y guarda el cambio:

```
python build.py
git add content.py docs
git commit -m "Enlaces a los grupos de testers"
```

## 3. Añadir cada grupo al test cerrado en Play Console

Para cada app, en https://play.google.com/console (los nombres de los menús cambian a veces; si no coinciden, busca "Pruebas cerradas" y la pestaña "Testers"):

1. Abre la app y ve a **Probar y publicar → Pruebas → Pruebas cerradas**.
2. Usa la pista que viene creada (suele llamarse "Alpha") o pulsa **Crear pista**.
3. Pestaña **Testers**: elige **Grupos de Google** y escribe el correo del grupo (`kamo-testers@googlegroups.com` o `duckpad-testers@googlegroups.com`). Guarda.
4. En la misma pestaña, en **Cómo pueden enviar comentarios los testers**, pon una dirección de correo tuya pública (no la personal).
5. Sube una versión a esa pista (pestaña **Versiones**) y envíala a revisión.
6. Cuando Google la apruebe, copia el **enlace para unirse** de la pestaña **Testers**. Ese enlace es el que mandas al grupo (paso 4).

Recuerda: en cuentas personales de desarrollador nuevas, Google pide al menos 12 testers que hayan aceptado la invitación durante 14 días seguidos antes de dejarte pedir el acceso a producción. Estar en el grupo no basta: cada tester tiene que abrir el enlace y aceptar. Lo puedes seguir en el panel de la app.

## 4. Escribir a los testers cuando hay versión nueva

Desde la cuenta propietaria del grupo, manda un correo normal a `kamo-testers@googlegroups.com` (o al de DuckPad). Le llega a todos los miembros. Plantilla:

> **Asunto:** Kamo 0.x para testers: qué cambia y qué probar
>
> Hola. Hay una versión nueva de Kamo en el test.
>
> Si es tu primera vez: abre este enlace, acepta la invitación e instala Kamo desde Google Play: [enlace para unirse de Play Console]
> Si ya la tienes, Google Play la actualiza sola (o búscala en Play y pulsa Actualizar).
>
> Qué cambia: ...
> Qué me ayudaría que probaras: ...
>
> Si algo falla, responde a este correo o usa "Enviar comentarios privados" en la ficha de Kamo en Google Play. Gracias.

Para el primer correo, cuando abra el test, el enlace es lo importante: sin aceptar la invitación, Google no cuenta a esa persona entre los 12.

## 4b. Crear el formulario del buzón de pistas

El "Buzón de pistas" (al final de la portada y de la página de testers) abre un Google Form. En https://forms.google.com, con la cuenta de ducktectif, crea un formulario en blanco:

- **Título:** Buzón de pistas de ducktectif / ducktectif's tip line
- **Preguntas** (pon el texto en los dos idiomas, porque la web también está en inglés):
  1. Proyecto / Project: desplegable con Kamo, DuckPad, Duckguessr, Tamagotchi, The Dealer's Roulette, DuckTape, La web / The website, Otro / Other. Obligatoria.
  2. ¿Qué es? / What is it?: opción única con Opinión / Review, Idea, Fallo / Bug. Obligatoria.
  3. Cuéntamelo / Tell me: párrafo. Obligatoria.
  4. ¿Puedo publicarlo en la web? / Can I publish it on the site?: Sí, con mi nombre / Yes, with my name · Sí, sin nombre / Yes, anonymously · No. Obligatoria. La web promete que no se publica nada sin permiso; esta pregunta es lo que lo cumple.
  5. Nombre o apodo / Name or nickname: respuesta corta, opcional.
  6. Correo, si quieres respuesta / Email, if you want a reply: respuesta corta, opcional.
- **Configuración → Respuestas:** "Recopilar direcciones de correo" en **No recopilar**, y "Limitar a 1 respuesta" desactivado (si no, obliga a iniciar sesión con Google).

Pulsa **Enviar → icono del enlace → Acortar URL** y pega ese enlace en `content.py`:

```python
TIPS_FORM = 'https://forms.gle/...'
```

Luego `python build.py` y commit, como en el paso 2. Las respuestas las ves en la pestaña **Respuestas** del formulario (o en una hoja de cálculo si la vinculas).

## 5. Publicar la web

Cuando hayas revisado la página (y, si quieres, puesto las direcciones de los grupos), desde la carpeta de la web:

```
git checkout main
git merge testers
git push origin main
```

GitHub Pages publica `docs/` en uno o dos minutos. La página queda en https://ducktectif.github.io/testers y https://ducktectif.github.io/es/testers (también responde con `.html` al final).

Este archivo (`TESTERS-PENDIENTE.md`) se subiría también al repo público. Si no lo quieres ahí, antes del merge:

```
git rm TESTERS-PENDIENTE.md
git commit -m "Quitar notas de testers"
```

## 6. Anuncio en tu perfil de GitHub

El aviso "Witnesses wanted" para https://github.com/Ducktectif está preparado en una copia local del repo del perfil, `D:\ducktectif\Ducktectif-perfil`, rama `testers`, sin subir. Es un recuadro "Tip" de GitHub justo debajo de los botones de Portfolio, CurseForge y Ko-fi, con enlaces a la página de testers (inglés y español) y al buzón de pistas.

Súbelo **después** de publicar la web (paso 5), o los enlaces darán error 404:

```
cd D:\ducktectif\Ducktectif-perfil
git checkout main
git merge testers
git push origin main
```

## Decisiones que tomé

- Nombre: DuckPad, como el repo de GitHub y como ya lo llamaba la web.
- La página es `testers.html` en la raíz (y `es/testers.html`), igual que las fichas de proyecto, en vez de una carpeta `/testers/`: así sigue el mismo sistema de rutas de `build.py`. GitHub Pages la sirve también sin `.html`.
- No la puse en el menú de arriba: en el móvil no cabe un cuarto enlace sin apretar los demás. Se llega desde "Casos abiertos" en la portada y desde el botón de las fichas de Kamo y DuckPad.
- Un grupo por app, cada uno con su botón; las direcciones están juntas en `TESTER_GROUPS` (`content.py`).
- La página dice que los testers no ven a los demás miembros, que pueden mandar comentarios privados desde la ficha de Google Play y que las versiones de prueba son gratis. Si cambias alguna de esas cosas, cambia también el texto en `content.py` (clave `testers`).
