# Parce Pues 🤠 — página automática de humor paisa

Este programa crea y publica solo, en Instagram y Facebook:

- **Frases** cortas de humor paisa (vida diaria, familia, amor, diciembre, el Metro, las lomas).
- **Curiosidades**, **leyendas de Antioquia**, **historias de barrios** de Medellín y **pueblos** antioqueños.
- **El clima del día** con humor (datos reales de Open-Meteo, gratis).
- **Noticias ligeras** del día con un comentario gracioso (solo si se activa la IA; nunca tragedias, violencia ni política).

Nunca repite: todo lo publicado queda anotado en `historial.json`.

**Horario:** 6 publicaciones al día, a las 7 a. m., 10 a. m., 1 p. m., 4 p. m., 7 p. m. y 9 p. m. (hora Colombia). Se cambia en `config.json` → `horarios`.

**Lo único que usted hace:** borrar desde la app lo que no le guste, y escribir ideas en `ideas.txt` (una por línea). El programa las usa primero.

---

## Puesta en marcha (una sola vez)

### 1. Instagram y Facebook
1. Cree la **página de Facebook** "Parce Pues" y la cuenta de **Instagram** @parcepues (logo y portada en la carpeta `marca/`).
2. En Instagram: **Configuración → Tipo de cuenta y herramientas → Cambiar a cuenta profesional** (elija *Creador* o *Empresa*).
3. Vincule Instagram a la página: en Facebook, entre a la página → **Configuración → Cuentas vinculadas → Instagram → Conectar**.

### 2. Permiso para publicar (token de Meta)
1. Entre a **developers.facebook.com** con su Facebook y regístrese como desarrollador (es gratis).
2. **Mis apps → Crear app**. Póngale de nombre "Parce Pues Bot". Si le pregunta el tipo, elija **Empresa** (o el caso de uso para administrar páginas / Instagram).
3. Abra **Herramientas → Explorador de la API Graph**. Arriba a la derecha elija su app y pulse **Generar token de acceso**. Marque estos permisos:
   `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `instagram_basic`, `instagram_content_publish`, `business_management`.
4. Copie ese token y péguelo en **Herramientas → Depurador de tokens de acceso** → **Depurar** → botón **Extender token de acceso** (abajo). Copie el token largo que aparece.
5. Vuelva al Explorador, pegue el token largo y consulte: `me/accounts`. En la respuesta copie:
   - `access_token` de la página Parce Pues → este es **META_TOKEN** (no se vence).
   - `id` de la página → este es **FB_PAGE_ID**.
6. Consulte `SU_FB_PAGE_ID?fields=instagram_business_account` y copie el `id` → este es **IG_USER_ID**.

### 3. GitHub (donde corre el programa gratis)
1. Cree una cuenta en **github.com** y un repositorio **público** llamado `parce-pues` con estos archivos.
2. En el repositorio: **Settings → Secrets and variables → Actions → New repository secret**. Cree:
   - `META_TOKEN`
   - `FB_PAGE_ID`
   - `IG_USER_ID`
   - `ANTHROPIC_API_KEY` *(opcional: activa frases nuevas inventadas por IA y las noticias con humor. Se saca en console.anthropic.com; cuesta aprox. 1 a 3 dólares al mes con 4 publicaciones diarias.)*
3. Pestaña **Actions** → si pregunta, pulse **Enable workflows**.
4. Para probar: **Actions → Publicar en Parce Pues → Run workflow**, escriba `frase` y pulse el botón verde. En un minuto debe aparecer en Instagram y Facebook.

Desde ahí, GitHub revisa cada hora y publica solo cuando toca. Es gratis para repositorios públicos.

---

## Para el día a día

| Quiero... | Haga esto |
|---|---|
| Borrar una publicación | Bórrela en Instagram/Facebook. No se vuelve a publicar. |
| Sugerir una idea | Edite `ideas.txt` en GitHub (lápiz ✏️), una idea por línea, y guarde. |
| Fijar una frase a una hora | En `ideas.txt` empiece la línea con la hora: `@10 su frase` (sale a las 10). |
| Ponerle hashtags propios | Al final de la línea: `su frase \|\| #Tag1 #Tag2` |
| Publicar más o menos veces | En `config.json`, agregue o quite horas en `horarios`. |
| Publicar algo ya mismo | Actions → Run workflow → escriba el tipo (frase, leyenda, clima...). |
| Pausar la página | Actions → Publicar en Parce Pues → `...` → **Disable workflow**. |

## Reglas de contenido (para no tener problemas con Instagram)
Nada sexual, violento, de drogas, odio, política ni burlas a víctimas o tragedias. Las noticias pasan por un filtro de palabras prohibidas y la IA tiene orden de saltar cualquier noticia triste o polémica.

## Archivos
- `bot/` el programa · `contenido/` bancos de frases, historias y clima · `marca/` logo y portada
- `publicadas/` las imágenes ya publicadas · `historial.json` registro para no repetir
- Fuente tipográfica: Fredoka (licencia libre SIL OFL).
