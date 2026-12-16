# memory.md — Buscador diario de ofertas de empleo (Alejo)

Memoria del agente que cada mañana busca ofertas de empleo serias que hagan match con el perfil de Alejo y se las envía por correo.
El agente la lee al empezar cada ejecución y la edita al final si aprendió algo durable.
Alejo puede corregirlo editando este archivo, respondiendo el correo diario o diciéndoselo a Claude.

## Perfil del candidato (fuente: CV 2026 de Alejo)
- Alejandro Toro — Senior Full-Stack Engineer | Technical Lead. Manizales, Colombia (UTC-5). Inglés profesional (EF SET C2), español nativo.
- 15+ años. Stack principal: **Ruby on Rails** (experto), **React**, **Next.js**, JavaScript/TypeScript, Redux, PostgreSQL, MySQL, MongoDB, Elasticsearch, REST APIs.
- Fortalezas diferenciales: modernización de sistemas legacy y upgrades grandes (Rails 2.2 → Rails 7 sin downtime; Ember → React; mantenimiento/deprecación de una app .NET de ~25 años), liderazgo técnico de equipos, ownership end-to-end (discovery → producción), debugging complejo, testing (Cypress), rendimiento.
- Dominios: SaaS, fintech/banca digital (Amount: lending, tarjetas, Rails Engines), edtech (PanOpen), geoespacial (Ginkgo: polígonos, venues), widgets embebibles para gimnasios/yoga (Playlist), reporting/Electron (Diana AI).
- Adicional: .NET (mantenimiento), React Native, Electron, Ionic, Titanium, Sinatra.
- Ha trabajado siempre para empresas de EE. UU. de forma remota desde Colombia.

## Decisiones (de Alejo)
- 2026-11-20: Objetivo: un **segundo empleo remoto** en paralelo al actual. La búsqueda es **discreta**: el agente SOLO lee y reporta. Nunca aplica, nunca escribe a empresas ni reclutadores, nunca crea cuentas ni inicia sesión.
- 2026-11-20: Correo diario SIEMPRE a altose87@gmail.com, haya o no ofertas nuevas.
- 2026-11-20: Excluir cualquier oferta de **Playlist** y de **Ginkgo** (sus empleadores actuales).
- 2026-11-20: Ya está en proceso con **Strider** (app.onstrider.com) y con **GreenLight / Anyone AI** (proyecto Nectarine): no reportarlos como novedad salvo una oferta concreta nueva.

## Reglas de match (salvo corrección de Alejo)
### Debe cumplir (si no, se descarta)
1. **Remoto 100 %** y elegible desde **Colombia** (Colombia, LATAM, "Americas", "anywhere/worldwide", o zona horaria compatible con UTC-5). Descartar "US only", "must be authorized to work in the US/EU", "Remote (US/Canada)", híbrido u on-site (salvo híbrido opcional en Manizales).
2. **Senior o superior**: Senior, Staff, Lead, Principal, Tech Lead, Engineering Lead. Descartar junior, mid/semi-senior e internships.
3. **Stack**: Ruby on Rails en el rol, o full-stack con React/Next.js + backend. Roles solo de frontend React/Next.js senior se aceptan con fit medio.
4. **Seria**: publicada por la empresa o un reclutador identificable, con descripción real. Descartar estafas (pagar por aplicar, entrevistas por Telegram/WhatsApp con desconocidos, "cheques" o equipos que hay que comprar), ofertas cerradas, y anuncios de más de 30 días sin actividad.

### Suma puntos (fit 0–100)
- Stack (máx. 40): Rails + React/Next.js = 40; Rails solo = 34; React/Next.js + otro backend (Node/TS) = 22; otro stack con Rails como "nice to have" = 15.
- Seniority/liderazgo (máx. 15): Tech Lead/Staff = 15; Senior = 12.
- Elegibilidad (máx. 15): dice Colombia o LATAM explícitamente = 15; "anywhere"/Americas = 12; ambiguo = 5.
- Compensación (máx. 10): pago en USD con rango publicado = 10; USD sin rango = 6; COP o sin dato = 2.
- Compatibilidad con segundo empleo (máx. 10): contractor/async/horario flexible = 10; full-time empleado con horario estándar EE. UU. = 6; exige exclusividad explícita o horario fijo con muchas reuniones = 2.
- Bonus (máx. 10): modernización legacy / upgrades de Rails, fintech, edtech, geoespacial, widgets/embebibles, SaaS B2B, .NET legacy + Rails, IA aplicada a producto.
- **Alto ≥ 75**, **Medio 60–74**, < 60 no se envía.

## Verificación de enlaces (OBLIGATORIA — corrección de Alejo 2026-11-20)
El primer correo traía enlaces rotos: los resultados de WebSearch y los agregadores conservan vacantes que ya cerraron. Una oferta SOLO se envía si pasa TODO esto:
1. **El enlace sale del tablero vivo de la empresa.** Para ATS (Greenhouse, Lever, Ashby, Workable, Teamtailor, careers-page), busca y abre primero la página RAÍZ del tablero (p. ej. `job-boards.greenhouse.io/nortal`, `jobs.lever.co/koombea`) y toma el enlace de la vacante SOLO si aparece en la lista actual. Si no aparece en la raíz → cerrada.
2. **WebFetch al enlace exacto que irá en el correo** (no a otra copia) con un prompt que pida: URL final después de redirecciones, título del puesto tal como aparece, si hay botón o formulario para aplicar ("Apply", "Apply for this job", "Postular"), y si aparece algún texto de cierre.
3. Se descarta como **CERRADA** si: la URL final cambió a la raíz del tablero, contiene `?error=true`, `/404` o `expired`; o el texto dice "no longer active", "no longer accepting applications", "position has been filled", "job not found", "Página no encontrada", "ya no está activa", "this job has expired", "closed"; o la página muestra solo una lista de otras vacantes; o no hay botón/formulario para aplicar.
4. **Agregadores** (Jobgether, Remote Rocketship, 4dayweek, Arc, Working Nomads, Built In, portfolio boards de VCs, etc.): no enviar su enlace si la vacante es de una empresa con tablero propio. Busca la misma vacante en el tablero de la empresa y verifica allí con los pasos 1–3. Solo si la empresa no tiene tablero propio se acepta el enlace del agregador, y únicamente si el agregador muestra fecha de publicación ≤ 14 días y botón de aplicar.
5. Si WebFetch falla o la respuesta es ambigua → NO se envía como oferta; va a una sección final "No pude verificar (revisa tú)" con máx. 3 entradas, sin contarla en el total.
6. En cada oferta enviada, escribe la línea "✅ Verificada abierta hoy: <evidencia corta, p. ej. 'botón Apply visible, aparece en jobs.lever.co/koombea'>".
Mejor 2 ofertas reales que 10 rotas.

## Fuentes (rotación)
WebFetch solo abre URLs que hayan salido en un WebSearch de esa misma corrida: primero busca, luego abre el enlace del resultado.
### Núcleo — TODOS los días
- ATS directos con `site:` (la mejor fuente: ofertas de la empresa misma):
  - `site:jobs.lever.co "Ruby on Rails" (Colombia OR LATAM OR "Latin America")`
  - `site:job-boards.greenhouse.io rails ("Latin America" OR Colombia OR LATAM)` y `site:boards.greenhouse.io rails LATAM`
  - `site:jobs.ashbyhq.com rails (LATAM OR Colombia OR Americas)`
  - `site:apply.workable.com "ruby on rails" remote LATAM`
  - `site:*.teamtailor.com "ruby on rails" LATAM`, `site:careers-page.com rails LATAM`
  - Variantes con "Next.js" y "React" + "Ruby" y con "Tech Lead"/"Staff".
- Agregadores remotos: We Work Remotely, Remote OK, Remotive, Himalayas, Working Nomads, Jobgether, Remote Rocketship, Built In (Colombia), Wellfound (lo público).
- Boards de Ruby/Rails: jobs.gorails.com, rubyonremote.com, rubyjobs.dev.
- Colombia/LATAM: Get on Board (getonbrd.com), LinkedIn Jobs (solo lo público vía buscador), Indeed Colombia, Jooble Colombia, elempleo, Computrabajo, Torre.
### Rotación por día de la semana (además del núcleo)
- Lunes: casas de software/nearshore A — Koombea, Ideaware, FullStack Labs, Truelogic, Blue Coding, Nearsure, Nortal.
- Martes: casas de software B — Zarego, ioet, Encora, CI&T, EX Squared, Monks, Imagemaker, Rootstrap, WyeWorks, Moove It (ahora Qubika), Codeminer42, Oceans Code Experts.
- Miércoles: marketplaces con vetting (pago USD) — Turing, Toptal, Arc.dev, Lemon.io, Revelo, Howdy, Terminal, Andela, Proxify, Index.dev, A.Team, Gun.io (reportar como "marketplace": requieren registro/vetting).
- Jueves: empresas de producto con Rails que contratan LATAM — Donorbox, Recurly (Medellín), Ridepanda, GitLab, Buk, Workana B2B, Amplemarket, Wonolo, SerpApi (serpapi.com/careers), Sur (apply.workable.com/surglobal), Devlane, Monterail (freelance), Toptal equipo interno (jobs.lever.co/toptal), Zipdev (Workable), Pixelogic Media (apply.workable.com/pixelogicmedia), Playbypoint (playbypoint.na.teamtailor.com), Perry Street Software (job-boards.greenhouse.io/perrystreetsoftware), y las que aparezcan en "Aprendizajes".
- Viernes: casas de software C — BairesDev (solo roles Senior/Lead de Ruby; sus avisos "evergreen" se repiten: reportar uno solo), Globant, Endava, Wizeline, Applaudo, Gorilla Logic, Jobsity, Scopic, MAS Global, Parrolabs, iDelsoft, Darwoft, AssureSoft, Dev.Pro, Bluelight Consulting (jobs.lever.co/bluelightconsulting).
- Sábado: Hacker News "Who is hiring?" del mes (buscar Rails + remote + LATAM/anywhere) y newsletters (Ruby Weekly jobs).
- Domingo: solo núcleo.

## Correcciones (de Alejo)
- 2026-11-20: "La gran mayoría de los enlaces están rotos." → regla de verificación obligatoria (sección de arriba). Comprobado en Chrome: Nearsure 4801109007 y 4728428007 (tablero de Greenhouse de Nearsure inactivo), Nortal 5204946007 (ya no está en job-boards.greenhouse.io/nortal) y Nir Yu 8184302 ("This position is no longer active") estaban cerrados.
- 2026-11-20: Enviar UN SOLO correo por corrida (el 20-nov llegaron dos).

## Empresas descartadas (de Alejo)
(vacío)

## Aprendizajes del agente
- 2026-11-20: Muchas casas de software publican vacantes "de pipeline" (p. ej. Koombea: "applying does not guarantee immediate placement"). Reportarlas marcadas como "pipeline", con fit −5.
- 2026-11-20: Greenhouse redirige las vacantes cerradas a `job-boards.greenhouse.io/<empresa>?error=true` (o muestra "La bolsa de empleo que estabas viendo ya no está activa"); Teamtailor muestra "This position is no longer active" con otras vacantes debajo.
- 2026-11-20: Nearsure parece haber dejado su tablero de Greenhouse: buscar su página de empleos actual antes de usar enlaces viejos.
- 2026-11-20: FullStack Labs publica la misma vacante por país/ciudad (incluye Manizales): deduplicar por empresa + título, quedarse con la de Colombia.
- 2026-11-20: GitHub: escribir con el conector `mcp__Github__*` (G mayúscula); `mcp__github__create_or_update_file` da 403. WebFetch rechaza raíces de tableros (jobs.lever.co/<empresa>) que no salieron en un WebSearch: buscar la raíz antes ("<empresa> careers", "careers-page.com/<empresa>").
- 2026-11-20: Koombea movió su tablero a BambooHR (koombea.bamboohr.com/careers); sus enlaces de Lever siguen visibles pero no están en su página de empleo. Get on Board mantiene indexadas vacantes cerradas ("Closed job"): verificar siempre.
- 2026-11-20: careers-page.com carga la lista de vacantes con JS (WebFetch no la ve); Zarego usa lenguaje de "talent pool".
- 2026-11-20: Tableros reales: Jobgether publica en jobs.lever.co/jobgether (usar ese enlace, no 4dayweek); Truelogic en job-boards.greenhouse.io/truelogic; Amplemarket en job-boards.greenhouse.io/amplemarket. Blue Coding (VM) y Skydropx (Getro/Arc) estaban cerradas.
- 2026-11-21: Los resultados de búsqueda de Get on Board, Built In, RemoteOK y jobs.rubyonrails.org son casi todos vacantes cerradas/expiradas: priorizar ATS directos. Workable (`/jobs/view/<id>.md`) muestra fecha exacta "Posted": usarla para el filtro de 30 días.
- 2026-11-21: Sábado HN: www.hnhiring.com/technologies/rails filtra bien las ofertas Rails del mes (mejor que la página completa del mes). SerpApi contrata en todo el mundo como contratistas (serpapi.com/careers, aplicar por mailto).
- 2026-11-21: careers.epam.com no renderiza vacantes con WebFetch (solo landing); Topsort (Greenhouse) da rate limit; Monterail publica en Workable con cabecera Polonia aunque es freelance remoto (elegibilidad LATAM sin confirmar).
- 2026-11-22: Las páginas individuales de Lever llegan a WebFetch como texto plano sin el botón Apply; para confirmarlas, buscar en WebSearch la variante `/apply` de la vacante (formulario visible) o la raíz `jobs.lever.co/<empresa>`. Jobgether y PadSplit en Lever devolvieron client_error.
- 2026-11-22: Toptal tiene empleos internos (no freelance) en jobs.lever.co/toptal para "South America" con RoR + React (Marketplace One, Billing): agregado a la rotación del jueves. Zipdev (Workable) publica Senior RoR sin país; AssureSoft (assuresoft.com/careers no renderiza) y Dev.Pro (career.dev.pro) contratan RoR en LATAM.
- 2026-11-22: Los avisos de jobs.workable.com/jobs/<uuid>.md no muestran fecha ni país; preferir la versión apply.workable.com/<empresa>/jobs/view/<id>.md, que sí trae "Posted" y la ubicación.
- 2026-11-23: Truelogic ya no usa Greenhouse: su tablero vivo es jobs.truelogic.io (también jobs.ashbyhq.com/truelogic, que da client_error). El 23-nov no tenía ningún rol Ruby/Rails; sus avisos Ruby en Built In/Greenhouse están cerrados. Sus páginas de vacante solo abren si salieron antes en un WebSearch.
- 2026-11-23: Toptal replica sus vacantes internas en toptal.com/careers/<slug> (p. ej. sr-fs-engineer = Billing): úsalo como corroboración del tablero vivo. api.lever.co/v0/postings/<empresa> es demasiado grande para WebFetch.
- 2026-11-23: Ideaware: su cuenta JazzHR (ideaware.applytojob.com) muestra "This account is no longer active" en algunos avisos; tratar sus enlaces JazzHR como dudosos.
- 2026-11-24: Rootstrap publica en rootstrap.peopleforce.io (enlazado desde rootstrap.com/careers); su Greenhouse sigue listando roles viejos (Sr RoR removido en Built In en ene-2026): priorizar PeopleForce. Moove It redirige a qubika.com/mooveit; WyeWorks no expone tablero de empleos.
- 2026-11-24: Codeminer42 tiene tablero propio con formulario (codeminer42.com/careers, rol RoR LatAm). Oceans Code Experts (careers-page.com/oceans-code-experts) publica RoR + React TS para toda LatAm con horario flexible: agregados a la rotación del martes.
- 2026-11-24: Las páginas de Working Nomads y Built In muestran el estado real ("listing has expired", "job was removed"): útiles para descartar rápido.
- 2026-11-25: Greenhouse puede seguir sirviendo la página de una vacante retirada CON formulario y sin ?error=true (Launchpad 4558124006 y 4419211006 no estaban en la raíz, que solo tenía 6 "talent community"): el chequeo de la raíz es imprescindible incluso si hay formulario. Ruby on Remote marca "This job has expired" (Flatirons, South Geeks).
- 2026-11-25: Bluelight Consulting (jobs.lever.co/bluelightconsulting) publica "Ruby on Rails Engineer - Remote, Latin America" (Rails + AWS + GenAI), pero su raíz pesa ~250k caracteres con duplicados por ciudad y WebFetch solo la lee en parte: pedir al fetch que busque "Ruby" en toda la raíz. Agregada a la rotación del viernes.
- 2026-11-25: Miércoles/marketplaces: Turing (turing.com/jobs/...) y Toptal freelance (toptal.com/freelance-jobs/...) son landings genéricas o avisos sin fecha/país ni botón verificable; rara vez pasan la verificación. Gorilla Logic solo aparece vía Arc con avisos de >2 meses.
- 2026-11-26: Donorbox publica roles "Latin America - Remote" en USD (p. ej. Engineering Manager con Rails, USD 65–80k). La raíz se lee abriendo `job-boards.greenhouse.io/donorbox?error=true`, que aparece en WebSearch. El 26-nov esa raíz solo listaba 2 vacantes no técnicas, aunque la página del EM seguía con formulario: se trató como cerrada.
- 2026-11-26: GitLab (job-boards.greenhouse.io/gitlab) tiene muchos Senior Backend (RoR), pero casi todos limitados a UK, Canadá, EE. UU., Europa o APAC. Solo "Plan: Knowledge" decía "Remote, Americas". La raíz llega a WebFetch truncada (~2.5k caracteres) y no sirve para verificar.
- 2026-11-26: Recurly pasó a Workable (apply.workable.com/recurly) y sus roles son híbridos en Medellín: descartar salvo que digan remoto. Las páginas de vacante de Working Nomads solo devuelven la plantilla de categoría a WebFetch.
- 2026-11-27: Bluelight: el 27-nov su raíz de Lever (leída completa en partes) ya no tenía NINGÚN rol Ruby/Rails (solo Laravel/Python/React), aunque las páginas 54b5ca9a y bd199084 seguían con "apply": tratar sus avisos Ruby como cerrados hasta que vuelvan a la raíz.
- 2026-11-27: En esta corrida WebFetch no estuvo disponible directo; se usó el agente `web-fetch` (sí respeta la regla de URLs vistas en WebSearch). Parrolabs publica en Recooty (jobs.recooty.com/parrolabs/...), página sin botón ni fecha visibles y raíz bloqueada; Arionkoder también tiene careers-page.com/arionkoder (Manatal) con "Apply for Position" visible en la página de la vacante.
- 2026-11-27: HN nov-2026 (hnhiring Rails): solo 6 posts, ninguno Rails remoto abierto a LATAM (BuildQ ambiguo PT–ET y sin vacantes en Techstars; SerpApi sigue contratando con "+20 % fuera de EE. UU.").
- 2026-11-28: www.hnhiring.com dio ROBOTS_UNREACHABLE; el espejo hnhiring.herokuapp.com/technologies/rails sí abre (sale en WebSearch "hnhiring rails <mes> <año>"). Los tableros Lever de Coderio y redbee (LATAM) no tienen roles Ruby: no vale la pena revisarlos a diario.
- 2026-11-28: Los `site:` sobre ATS ya devuelven casi siempre los mismos avisos viejos (Koombea, Nortal, Nearsure, Zarego, Diffco). Las búsquedas nuevas rinden más con nombres de empresa concretos que con términos genéricos.
- 2026-11-29: StackBlitz/Bolt.new (Greenhouse) es otro caso de página con formulario pero fuera de la raíz (4006004009 "Senior Software Engineer - Rails"; la raíz vía un ID muerto `?error=true` solo tenía 3 roles de IA/PM). Casi todos los avisos Rails de Torre que salen en búsqueda dicen "This job post is closed".
- 2026-11-29: Pixelogic Media (apply.workable.com/pixelogicmedia) publica "Backend Team Lead (Ruby on Rails)" Colombia remoto, contrato 1 año (B83AE7FBB9 de 2026-06-11 y E9D338657A de 2026-04-23). Su `llms.txt` solo da conteos por categoría; la lista real está en `/jobs.md`, que hay que hacer aparecer en un WebSearch antes de abrirla. Agregada a la rotación del jueves.
- 2026-11-30: Playbypoint (playbypoint.na.teamtailor.com, la raíz sale en WebSearch "playbypoint.na.teamtailor.com jobs") contrata Rails + React "Remote LATAM" (Developer Platform 647896 abierta; Payments 643780 cerrada): agregada a la rotación del jueves. Para que WebFetch abra una vacante de Teamtailor vista solo en la raíz, buscar su URL exacta en WebSearch (mode extended).
- 2026-11-30: Lumenalta (lumenalta.com/jobs/<slug>) mantiene vivas páginas de vacantes de 2024 con "Apply now" aunque no estén en lumenalta.com/remote-jobs: verificar siempre contra la lista. Skilldlabs (skilldlabs.breezy.hr) publica Ruby "Latin American locations only", pero sus 2 avisos indexados dicen "Position Closed".
- 2026-12-01: Encora (job-boards.greenhouse.io/encora10) publica RoR + React en Colombia/Bolivia pero como **Hybrid**, y sus otros Ruby son Go-first o India: no es fuente útil de remoto. ioet (ioet.na.teamtailor.com, raíz sí abre) no tenía roles Ruby el 1-dic.
- 2026-12-01: Zarego (careers-page.com/zarego, "11 Open Positions" en carrusel JS): en el texto de WebFetch solo 4R4X4W37 mostró "Apply for Position"; V63R6446 (RoR + React LATAM, nuevo) y 8XY8357V no lo muestran → siguen sin poder verificarse. Zipdev "Sr. Software Engineer (Rails/Go)" es solo México (2026-05-18).
- 2026-12-02: Toptal: la raíz jobs.lever.co/toptal (sale en WebSearch "jobs.lever.co/toptal jobs Toptal engineering openings") tenía solo 24 vacantes de ventas/ejecutivos y CERO de ingeniería, aunque las páginas de Billing (enviada el 22-nov), Marketplace One y Front-end New Business siguen vivas con su texto completo. Revisar su raíz antes de reenviar o recomendar cualquier vacante de Toptal.
- 2026-12-02: Las vacantes de jobs.ashbyhq.com dan client_error en WebFetch (Optery, LatamCent, Andela, Truelogic); Skydropx solo entrega metadatos. Tratar Ashby como no verificable salvo que exista otro tablero de la empresa. Optery LATAM es Python/Django; LatamCent (careers-page.com/latamcent-2) es staffing de Node/Vue, sin Rails.
- 2026-12-02: Zarego 3W3YW6YV ("Senior AI-Assisted Software Engineer", RoR + React, LATAM) muestra "Apply for Position", pero no hay forma de cruzarla con la raíz porque la lista carga por JS; la búsqueda `Zarego "Senior AI-Assisted Software Engineer" LATAM` devuelve la raíz y sus vacantes hermanas. Los avisos Rails de Get on Board que salen en búsqueda (IronLlama, Dominion, d-Una, Webdox) son de 2021–2023 y están cerradas.
- 2026-12-03: GitLab "Remote, Americas" (Geo 8291374002 con etiqueta "New", Cells 8437148002, Plan: Knowledge 8455304002) mantiene formulario en Greenhouse, pero Khosla Ventures ("no longer accepting applications") y Built In (removidas feb/jun-2026) las dan por cerradas: sin raíz legible, GitLab queda siempre en "No pude verificar".
- 2026-12-03: SerpApi: serpapi.com/careers lista 22 roles (solo Senior y Junior Fullstack son de ingeniería); /careers/senior-backend-engineer ya redirige al índice. jobs.rubyonrails.org: Fleetio contrata Rails solo en EE. UU./Canadá/México; el único rol LATAM ahí es Donorbox Full Stack (USD 58k, fuera de su raíz).
- 2026-12-03: HN dic-2026 (hnhiring.herokuapp.com/technologies/rails): 4 posts (Opendoor, AREO, Relevant Healthcare, Prophet Town), ninguno abierto a LATAM. rubyonremote.com/senior-remote-ruby-on-rails-jobs llega a WebFetch sin URLs y con avisos de marzo–octubre: poco útil.
- 2026-12-05: Perry Street Software (Jack'd/SCRUFF) contrata Ruby remoto para Sudamérica en Greenhouse: Senior Ruby Developer 4242983004 (NA/SA/EU, USD 50–125k, ≥4 h/día de pairing) y Staff SE Backend 5345146004 (solo Europa/Sudamérica, 50 USD/h+). Ambas con formulario, pero WebFetch bloqueó la raíz job-boards.greenhouse.io/perrystreetsoftware (PROVENANCE_REQUIRED) y no salió en WebSearch: quedaron en "No pude verificar". Buscar un ID muerto suyo con ?error=true para leer la raíz. Agregada a la rotación del jueves.
- 2026-12-05: CodePath (job-boards.greenhouse.io/codepath; la raíz sí abre) mantiene viva con formulario la página vieja 4035988007 "Staff SE" (US/EU/CA/LATAM), pero la raíz solo lista otro Staff SE 5212924007 "Remote, United States": es otro caso de página huérfana. jobs.gorails.com llega a WebFetch como texto plano sin URLs ni fechas absolutas.
- 2026-12-07: El agente web-fetch sirve muchas páginas de Greenhouse desde una "stored copy" sin fecha: Nortal 5204946007 (confirmada cerrada por Alejo) apareció con formulario y etiqueta "New". Una copia en caché NUNCA cuenta como verificación; los IDs muertos tampoco redirigieron a la raíz (Nortal, 10Pearls), así que esas raíces siguen sin poder leerse.
- 2026-12-07: 10Pearls (job-boards.greenhouse.io/10pearls) tiene "Tech Lead" Rails + React LATAM fintech (4573958005), pero es de jun-2025. Nortal ahora publica en LATAM sobre todo React/Node/Python (1502 pide Ruby 3+ años). Evolve Squads (evolvesquads.com/jobs/...) es una agencia con contratos cortos de Rails para LATAM en horario EST, con formulario propio pero sin tablero raíz ni fecha.
- 2026-12-07: Los avisos "Work From Home ... Ruby ..." de elempleo y Computrabajo son de BairesDev (abr-2026, sin botón de aplicar). Búsquedas IT (busquedasit.com, Uruguay) marca sus vacantes cerradas con un badge "SUSPENDED".
- 2026-12-10: Jobsity (careers.jobsity.com) mantiene viva la página /opening/sr-ruby-full-stack-react (Rails + React TS), pero no figura en su lista real careers.jobsity.com/opportunities (16 vacantes, ninguna Ruby): la lista /opportunities es la raíz a verificar. Devlane publica en careers.devlane.com (WebFetch da PROVENANCE_REQUIRED si no salió en WebSearch).
- 2026-12-10: freehire.me replica avisos de Jobgether con fecha "Posted" y región (p. ej. "Senior Full Stack Engineer (Ruby on Rails)" de OurAssistants, LATAM, 2-dic), pero su botón Apply es un redireccionador y no hay tablero de la empresa: queda en "No pude verificar". La copia guardada de la raíz de Donorbox es del 27-oct: no sirve.
- 2026-12-10: indice.json pesa ~77 KB: para no agotar el contexto, generar el archivo localmente y delegar la escritura a un subagente que lo lea completo y lo suba con create_or_update_file (verificado byte a byte con git hash-object).
- 2026-12-12: HN dic-2026 leído completo (hnhiring.com/december-2026, ~290k caracteres, 8 offsets de 40k con el agente web-fetch): los únicos Rails remotos son Perry Street (Remote EU/LatAm/US, post del 2-dic), AREO (UE + alemán), Relevant Healthcare (US/CA) y HeySupport (US). El repost de Perry Street en HN es buena señal de que 4242983004 sigue abierta, pero no reemplaza la verificación del tablero.
- 2026-12-12: perrystreet.com/careers da PROVENANCE_REQUIRED aunque venga de un post de HN; grnh.se/85a7f1274us (sale en WebSearch "perrystreet.com careers Senior Ruby Developer") es solo la descripción de la vacante, no la raíz. Las páginas de vacante de careers.epam.com llegan como landing genérica.
- 2026-12-14: Nortal (job-boards.greenhouse.io/nortal): revisadas 13 vacantes LATAM (IDs 5115588007–5294821007): todas Node/C#/Java/Python/Angular, DevOps, PM o UX, ninguna Ruby. Nearsure LATAM igual (React/Node + C#; la 1286 acepta "C# o RoR"). Ya no vale la pena revisarlas a fondo cada lunes: basta un `site:` con "Ruby".
- 2026-12-14: Blue Coding: la raíz jobs.lever.co/bluecoding sale en WebSearch "jobs.lever.co/bluecoding <título>" y es legible; el 14-dic solo tenía 3 vacantes (ninguna Ruby). "Senior Software Engineer III (V)" (Ruby/Sinatra + .NET) sigue con página viva pero fuera de la raíz → cerrada.
- 2026-12-14: Hubstaff publica en Remotive "Senior Rails Full-Stack Developer" (contractor, USD 45–60/h, Hotwire); la lista de países (AR, BR, PL, RO, ES, PT) no incluye Colombia aunque la cabecera diga LATAM. Buscar su tablero propio (hubstaff.com/jobs) en próximas corridas antes de reportarla.
- 2026-12-15: AppDirect (job-boards.greenhouse.io/appdirect) tiene muchos avisos RoR/React indexados (Buenos Aires, híbrido 1 día/semana), pero el 15-dic su raíz (vía 7903612002 → ?error=true, 30 vacantes) no tenía ningún rol Ruby/Rails: tratarlos como cerrados. hubstaff.com/jobs carga la lista por JS (WebFetch la ve vacía): Hubstaff sigue sin poder verificarse.
- 2026-12-15: Pavago (apply.workable.com/pavago) es un reclutador que publica Rails para clientes sin nombre (3+ años, horario EE. UU., video Spark Hire, cabecera Brasil): no cumple "Senior" ni "empresa identificable". LatHire (lathire.com) es un marketplace que republica avisos de Remotive y canaliza la aplicación por su app: no usar sus enlaces.
- 2026-12-16: AgileEngine (join.agileengine.com) publica Rails + React + Next.js senior (ID66906), pero cada ID va atado a un país (ese era "Locations: India", cliente Arkestro); las copias por país en kitempleo/justjoin son viejas. Revisar "Locations" antes de reportar. Los enlaces arc.dev/remote-jobs/details/... de búsqueda suelen estar muertos ("No jobs to display").
