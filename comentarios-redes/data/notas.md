# notas.md — notas de método del agente de comentarios

Estas notas vivían dentro de `estado.json`, en la clave `notas`. Se sacaron a este archivo
el **3 dic 2026 13:23** porque cada corrida tenía que reescribir el JSON entero (28 mil
caracteres) solo para cambiar la hora de la última ejecución. Ahora:

- `estado.json` = estado vivo (última ejecución, comentarios, DM pendientes). Se reescribe
  en cada corrida, y pesa la mitad.
- `notas.md` = método y aprendizajes de operación. Se lee en MODO COMPLETO y **solo se
  reescribe cuando hay algo nuevo que anotar**. Una corrida rápida no necesita abrirlo.

No se perdió ninguna nota: están todas abajo, con la misma numeración que tenían.

---

## 1. Mantenimiento
Las notas se condensan periódicamente para que cada corrida no cueste releer y reescribir
25 mil caracteres. Condensaciones: 30 nov; 3 dic 10:40 (los cinco bloques de HISTORIAL
quedaron en dos); 3 dic 13:23 (se separó este archivo de `estado.json`). No se pierde
ningún aprendizaje; lo que se quita es la repetición. El detalle de cada comentario sigue
intacto en `comentarios` dentro de `estado.json`.

## 2. Archivo
Verificar al reescribir que `estado.json` siga siendo JSON válido. `comentarios_sin_cambios_desde`
y `mensajes_directos_sin_responder` son claves de primer nivel.

## 3. Acceso
La tarea solo sirve con el computador de Alejo conectado (alejandros-macbook-pro-local, app
de escritorio). Un disparo manual (fire_trigger) sale en la nube sin computador.

## 4. Hora de la corrida
Manda la ranura PROGRAMADA, no el reloj. El disparo llega tarde con frecuencia (hasta +2h40
el 23 nov; +47 min el 2 dic a las 11:23). Si trae el aviso "This run was scheduled for …",
leer la ranura ahí.

## 5. Corridas en paralelo
Un disparo atrasado o una sesión en vivo puede coincidir con la ranura siguiente y
`create_or_update_file` responde "SHA mismatch". Pasó el 2 dic a las 14:35. No forzar:
releer `estado.json`, ver qué hizo la otra sesión, fusionar sus aprendizajes, y nunca
retroceder la hora de `ultima_ejecucion`.

## 6. Costo de la rápida
PASO 1 = dos llamadas (`estado.json` + Gmail). PASO 5.1 obliga a reescribir el archivo
completo (no hay API de parche; `gh` y `curl` dan 403), así que conviene mantenerlo corto
— de ahí la separación de este archivo. El SHA que pide `create_or_update_file` es el
**blob SHA** de la línea "successfully downloaded text file (SHA: …)", NO el de la URI del
recurso; cuando hay SHA mismatch, el error trae el SHA actual y sirve directo. Si el
archivo llega inline NO queda copia en disco; si pasa de ~50 mil caracteres queda en un
archivo de tool-results que se puede leer con `jq` o `python`. Truco: cuando queda en
tool-results, el segundo elemento del array trae el JSON anidado con el texto completo; y
el blob SHA se saca barato con `get_file_contents` sobre el DIRECTORIO
`comentarios-redes/data/` con `fields=[name,sha,type]`, que cuesta una línea en vez de
59 mil caracteres.

## 7. Ventana de Gmail
Buscar SIEMPRE sin límite de fecha (`subject:"Comentarios de dieta"` a secas) — con
`newer_than:7d` salen 1 o 2 hilos y sin fecha salen los 5. Vista SUMMARY o MINIMAL
(IDS_ONLY no trae `messageCount`). Ignorar el `newer_than:7d` del prompt de la tarea.
Reconfirmado el 2 dic 20:23 y el 3 dic 10:23, 12:23, 13:23 y 19:23 (ese día la ventana de
7 días ya solo devolvía el correo del 1 dic).

## 8. El canal de Alejo es el chat, no el correo (2 dic)
Después de cinco correos sin contestar, Alejo entró por el chat de la sesión, mandó una
captura del comentario de conyrt con los precios y trabajó la lista de la novena en vivo.
En una tarde se desbloqueó más que en once días de correos. El correo sigue sirviendo de
registro, pero no hay que esperar respuesta por ese lado.

## 9. Chrome
Seleccionar por deviceId, nunca por nombre. El que tiene sesión en Business Suite es
`e62536a4-0478-426d-8bc7-7f0c1649d2eb`. Desde el 22 nov aparece un solo navegador conectado
(el 3 dic 13:23 salía como "Browser 1" con `inUse: true`), así que basta `navigate`
standalone a la URL del inbox: abre la pestaña y devuelve el `tabId` en el mismo resultado.
Confirmado otra vez el 3 dic 19:23: sin `list_connected_browsers` ni `select_browser`.

## 10. Business Suite — las tres bandejas (2 dic 14:30)
Además de "Comentarios de Facebook" y "Comentarios de Instagram" está "Todos los mensajes",
que son los MENSAJES DIRECTOS y hoy está FUERA del alcance del agente. Ahí hay
conversaciones leídas pero sin responder desde junio (ver `mensajes_directos_sin_responder`).
El filtro "No leídos" NO sirve para encontrarlas: devolvió "No hay conversaciones no leídas"
con todo leído y varias sin contestar. Lo que sirve es el PREVIEW: si empieza con "Tú:" o
"Enviaste un archivo adjunto", la página habló de último; si dice "<Nombre> envió un archivo
adjunto" o trae el texto pelado, el último es del cliente y quedó sin responder. OJO (3 dic):
esa bandeja es la que abre por defecto y ahí se ven conversaciones completas, o sea datos de
precios que Alejo da a mano — vale la pena mirar el screenshot inicial antes de pasar a
comentarios.

## 11. Business Suite — comentarios
Instagram lleva 11 entradas desde el 1 dic; Facebook subió a 4 el 2 dic y el 3 dic a las
7:24 había BAJADO a 2 (se cayeron las dos copias del post de cierre del 7, seguramente
movidas a "listo"), y siguió en 2 todo el día. O sea que el número de entradas NO es
monótono: una entrada puede desaparecer de la lista. Para detectar novedad vale el conjunto
"fecha de la entrada de arriba + quién firma el último comentario", no el conteo a secas.
Las dos listas están ordenadas por ÚLTIMA ACTIVIDAD y solo listan publicaciones que YA
tienen comentario. Una publicación vieja puede aparecer de golpe arriba al recibir su primer
comentario. Las respuestas vienen colapsadas tras "Ver respuestas (N)".

## 12. Reverificación barata — corregida el 2 dic 16:23
Sirve para detectar COMENTARIOS NUEVOS en las dos redes: si la entrada de ARRIBA no cambió
de fecha y el NÚMERO de entradas sigue igual, no entró ningún comentario de usuario. Lo que
NO sirve en Instagram es deducir de ahí que tampoco hubo respuestas a mano: la lista de
Instagram se fecha por el comentario DEL USUARIO, no por la respuesta de la página — el hilo
de conyrt seguía marcando "martes" con una respuesta de dieta_mzls de hacía dos horas. En
Facebook sí se mueve al tope (pasó con Jackelin a las 14:08). Consecuencia: una propuesta de
Instagram puede quedar obsoleta sin que la bandeja lo muestre; hay que abrir el hilo **antes
de publicarla**. Mientras no haya nada aprobado, no hace falta abrir ninguno: una COMPLETA
sin novedades baja a 5-6 llamadas al navegador.

## 13. Firma del preview (2 dic)
El nombre que aparece antes del texto en el preview dice quién habló de último. Si es
"Dieta", el último comentario es de la casa; si es el de una persona, es suyo y sigue sin
responder. Sirve para reverificar una propuesta en cero llamadas extra. OJO: esto mira el
ÚLTIMO comentario del hilo, no todos — un hilo cuyo preview diga "Dieta" puede tener más
arriba un comentario sin responder (así estaba el de Ligia Fonseca, con el hilo mostrando la
respuesta a Felipe). Para una propuesta que no sea la última del hilo, hay que abrirlo.

## 14. Entrada nueva no es siempre comentario de usuario (2 dic)
Dos entradas nuevas de Facebook entraron porque comentó la PROPIA PÁGINA ("Dieta · Autor ·
¿Media libra o libra para el lunes?"). Si el comentario trae la etiqueta "Autor", es de la
casa y no hay nada que responder.

## 15. Post duplicado en Facebook (2 dic)
"Hoy a las 6 de la tarde cierro los pedidos del 7…" está publicado DOS VECES
(`selected_item_id` 1386398524566498 y 1386398517899832), idéntico y con el mismo comentario
de la casa en cada copia. Fuera del alcance del agente.

## 16. Navegación
El inbox abre en "Todos los mensajes", nunca en comentarios. El clic en "Comentarios de
Instagram" deja la URL en `/inbox/instagram?…&thread_type=INSTAGRAM_POST`, que parece
mensajes directos y no lo es: confirmar por pantalla. El primer `get_page_text` tras navegar
sale vacío: ir directo a `screenshot` con `scale` 0.6. Las coordenadas cambian con el tamaño
de ventana: sacarlas del screenshot DEL DÍA. Referencias: **1568x686 → y=85, FB 575, IG 742
(pegaron a la primera el 3 dic 19:23)**; 1512x753 → y=104, FB 762, IG 967 (pegaron a la
primera el 3 dic 13:23); 1568x639 → y=85, FB 580, IG 738-747, filtro "No leídos" (109,166),
lista x 60-430 / y 170-625, panel del hilo x 440-1300 / y 100-580; 1512x751 → y=103, FB 712,
IG 913; 1512x682-741 → y=103, FB 702, IG 913; 1568x734 → y=63, FB 420, IG 563.

## 17. Clic que no pega
El 1 dic 13:25 el PRIMER clic en "Comentarios de Facebook" no cambió de pestaña. Con un wait
de 4-5 s después del clic no volvió a pasar. Verificar igual por screenshot que la pestaña
cambió antes de dar por buena la lectura. (El 3 dic 19:23 los dos clics pegaron de una sin
wait: el screenshot inmediato ya mostró la pestaña correcta cargada.)

## 18. Carga y zoom
El screenshot inmediato ya sale cargado; si sale el spinner o barras grises de esqueleto,
wait de 3-5 s y repetir. Si a 0.6 los conteos salen borrosos, usar `zoom` en vez de repetir a
escala 1. En Instagram, un `get_page_text` con la bandeja ya cargada devuelve la lista
completa de entradas con sus fechas y de quién es el último comentario: sale más barato que
varios `zoom`. OJO (3 dic 13:23): esa lista pesa ~7.900 caracteres y se trunca con el
`max_chars` por defecto de la llamada corta — para contar las 11 entradas sale más barato un
`scroll` en la columna izquierda + `screenshot` a 0.6 que pedir el texto completo. En
Facebook el `get_page_text` sirve igual y además trae el hilo abierto completo.

## 19. Popup de Messenger
En el panel de comentarios de Facebook puede aparecer un globo "New! Reply With a Messenger
Message" que tapa el área de respuesta. Cerrarlo con su X (26 nov: (1304,487) con frame
1568x639) ANTES de intentar responder.

## 20. Badge rojo
No prueba nada por sí solo; un CAMBIO en el número sí vale mirarlo. El badge se apaga con
mirarlo, así que su ausencia no prueba nada. El 2 dic a las 16:23 y a las 19:23 marcaba "1"
sin que hubiera ningún comentario nuevo; el 3 dic 13:23 marcaba "1" en Instagram y era un DM.

## 21. Me gusta vs comentarios
Solo importa el conteo de COMENTARIOS. Los likes del post del sánduche han marcado 26, 27 y
28 en días distintos siempre con "10 comentarios". Lo mismo con el post de la NOVENA: el
3 dic 19:23 marcaba "1 mil me gusta" (es promocionado) y seguía en 2 comentarios.

## 22. Patrón de Alejo
Responde a mano cuando se lo ponen enfrente, pero se le quedan los atrasados, y Facebook se
le pasa más que Instagram. El 2 dic, trabajando en vivo por el chat, cerró conyrt (Instagram)
y Jackelin (Facebook) en minutos: a conyrt le publicó el texto del agente tal cual y a
Jackelin le escribió uno propio. Antes de publicar, reverificar siempre que el comentario
siga sin respuesta.

## 23. Mecánica de palabra clave — resuelta (2 dic)
La publicación del 24 nov pide comentar NOVENA para recibir la lista por mensaje directo. El
agente NO manda mensajes directos; ese envío lo hace Alejo. Se confirmó que SÍ se puede
mandar el privado en las dos redes (lo hizo con conyrt y con Jackelin). Alejo decidió DEJAR
EL POST COMO ESTÁ: no se edita el copy y cada comentario se atiende a mano.

## 24. Conteo de propuestas
La numeración se mantiene entre correos para que "publica la 3" no sea ambiguo. Siguen
vigentes la 2 a la 10 (nueve: ocho de Instagram y una de Facebook). La 1, la 12, la 13 y la
14 están cerradas. La 11 nunca existió. La próxima propuesta nueva es la 15.

## 25. Balance vigente (3 dic 19:23, cierre del día)
NUEVE propuestas esperando aprobación (2 al 10) y cero publicadas por el agente. Los cinco
correos (21 nov 10:23, 13:40 y 19:30; 26 nov 16:30; 1 dic 16:23) siguen en `messageCount` 1:
trece días sin una sola respuesta de Alejo por correo. Pushes enviadas: 24 nov 19:28 y 1 dic
16:31. No repetirlas.

## 26. Historial noviembre (condensado)
Arranque el 21 nov con 11 propuestas, 9 accionables. Del 22 al 25 nov, cuatro días sin ningún
comentario nuevo; el 23 nov, lunes del lanzamiento del sánduche, no generó ni uno. El 26 nov
16:23 entró el primero en nueve días y el primero por Facebook: Jackelin Garzón. El 27 y 28
nov, nueve corridas sin novedad. El 29 nov (domingo) no escribió NINGUNA corrida. El 30 nov:
seis rápidas y dos completas sin novedades; se arregló el JSON inválido y se condensaron las
notas. Huecos de escritura: completas del 27 nov 19:23, 28 nov 7:23 y 30 nov 13:23.

## 27. Historial diciembre (condensado al 3 dic 19:23)
**1 DIC** — 15 corridas puntuales, tres completas y once rápidas sin novedades; la de 16:23
trajo el primer comentario nuevo en cinco días (conyrt comentó "novena" en la publicación del
24 nov, que entró a la bandeja por primera vez y dejó Instagram en once entradas), se envió
el quinto correo (propuesta 14) y una push.

**2 DIC** — 11 corridas escritas de 14 ranuras (se perdieron 9:23 y la COMPLETA de 10:23,
cuarta completa perdida del mes); cero comentarios nuevos en todo el día; a las 14:30 Alejo
pidió una revisión EN VIVO por el chat y en esa sesión se cerraron conyrt (~14:20, con el
texto del agente tal cual) y Jackelin (~14:08, con texto propio de Alejo), ambas con el
privado enviado; se reverificó Ligia Fonseca abriendo el hilo (sigue sin respuesta);
aparecieron los mensajes directos sin responder desde junio; de ahí salieron la corrección a
la reverificación barata y los precios de la novena. Cierre del día: nueve propuestas
esperando.

**3 DIC** — Cuatro COMPLETAS (7:23, 10:23, 13:23, 19:23) y las rápidas de 12:23 y 18:53;
huecos en 11:23 y 17:23. **Cero comentarios nuevos en todo el día en las dos redes** y cero
correos enviados: las bandejas se quedaron idénticas desde las 7:24 (Instagram en once
entradas con conyrt arriba fechada "martes"; Facebook en dos entradas con la página hablando
de último en ambas). Lo que sí dio el día fueron dos cosas que no vinieron de los comentarios:
(1) a las 10:23, en el screenshot inicial de "Todos los mensajes", se leyó un DM donde ALEJO
MISMO le escribe a Valentina Angel "el plato de natilla y 2 buñuelos tiene un valor de 5.000,
a partir de 15 unidades se los podemos dejar a 4.500", lo que cerró los dos datos que llevaban
semanas en `<CONFIRMAR>` (pasado a `memory.md`); y (2) a las 13:23 se separó este archivo de
`estado.json`, que bajó de 28 mil a 16 mil caracteres. La corrida de 12:23 fue la más barata
registrada: tres llamadas, sin abrir el navegador. La de 19:23 cerró el día en seis llamadas
al navegador. En la bandeja de DM entró a las 7:05 pm "Nico Martín | Estratega de Contenido",
que vende asesorías de marca personal: no es cliente y no se responde.
