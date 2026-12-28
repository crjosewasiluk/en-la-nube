# Agente de redes: procedimiento

Publica en Instagram y Facebook directo por Meta (Composio, sesión `tool`). Metricool ya no se usa para publicar.
Fuente de verdad: `redes/agenda.json` en la rama `claude/wizardly-wright-7b1sjo` (traerla antes de leer).
Todas las horas son de Montevideo. El repositorio es público: nunca escribir acá tokens, claves, mails ni datos de clientes.

## Estados de una pieza
`pendiente` → `avisada` (`aviso` = hora ISO en que salió el mail y su id de hilo) → `publicada` (con enlaces), `frenada` o `vencida`.

## A. Aviso semanal (viernes)
1. Piezas de lunes a viernes siguiente con estado `pendiente`. Si quedan menos de 8 piezas en agenda, crear las que falten
   (enero.py + contenido.py, plantilla de marca, música) y volcarlas a la agenda antes del aviso.
2. Verificar cada dato en DGI, BPS, IMPO, gub.uy o el organismo que corresponda. Lo que no se confirma se corrige o se saca.
3. Mandar un solo mail a José y Lorena: piezas numeradas, imagen, fecha y hora, texto completo y fuente.
4. Guardar `avisada`, hora e id del hilo; commit y push.

## B. Publicación (lunes, miércoles y viernes, 19:00)
Publicar solo si se cumple todo. Si algo falla, no publicar y avisar a José.
1. `pausa` es false y hay una pieza de hoy en `avisada` con 48 h o más desde el aviso.
2. Se pudo leer el hilo completo del aviso (no alcanza con la vista previa). Valen solo respuestas de José o Lorena:
   "frenar N", "cambiar N: …", "pausa", "seguir". Una respuesta dudosa sobre la pieza de hoy cuenta como freno.
   Un cambio de dato, texto o imagen reinicia las 48 h y necesita aviso nuevo.
3. Los datos siguen vigentes en la fuente oficial.
4. No está ya publicada: mirar los últimos posts de las dos cuentas.
Necesitan un sí por escrito, el silencio no alcanza: casos de clientes, precios, promociones, opinión sobre normas discutidas, cualquier gasto.

Cómo, con `BASE = https://raw.githubusercontent.com/crjosewasiluk/en-la-nube/<commit>/redes/media/`:
- Instagram reel: INSTAGRAM_POST_IG_USER_MEDIA (ig_user_id `me`, media_type REELS, video_url `<id>-marca.mp4`, cover_url `<id>-marca-tapa.jpg`, share_to_feed true).
- Instagram carrusel: contenedor de video `<id>-marca-00.mp4` (is_carousel_item) + contenedores de imagen `-01.jpg` a `-06.jpg`, en ese orden,
  y INSTAGRAM_CREATE_CAROUSEL_CONTAINER con `children` cuando todos estén FINISHED.
- Luego INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH (max_wait_seconds 300) e INSTAGRAM_GET_IG_MEDIA para el enlace.
- Historia, después del post: media_type STORIES, video_url `<id>-marca-historia.mp4`.
- Facebook: FACEBOOK_PUBLISH_PAGE_REEL, página 1360403107161121, file_url `<id>-marca.mp4` (reel) o `<id>-marca-fb.mp4` (carrusel), video_state PUBLISHED.
- No imprimir nunca respuestas que traigan el token de la página.
Al final: comprobar que se ven en las dos redes, guardar enlaces y estado `publicada`, commit y push.
Si una red falla, no repetir la otra: guardar cuál salió y avisar.
