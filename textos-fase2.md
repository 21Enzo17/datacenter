# Textos de la fase 2 · aprobados

Fuente: `resumes/master.md` (2026-11-28). Todo lo que va en la página sale de ahí, casi literal. Aprobados por Enzo el 2026-11-28.

Reglas aplicadas: Canal 4 con "+50.000" y "cercana al 99%"; "participé" donde el Maestro dice participé; equipo de 4; sin "ingeniero", "experto" ni "certificado"; sin proveedores de Canal 4 (Huawei, OCA/GGC); sin configuraciones, IPs ni personas; sin críticas a gestiones anteriores ("abandonada" no va).

Progreso visible arriba: "1 de 5 · Veredicto", "2 de 5 · Agua Potable", etc.

---

## 1 de 5 · Veredicto (portada)

- **Rótulo:** SALA 1 · DATA CENTER
- **Nombre:** Enzo Meneghini
- **Titular:** Especialista en Redes e Infraestructura IT · Líder de equipos · Data center 24/7
- **Línea:** Más de 6 años sosteniendo servicios críticos: de la red de 21 sucursales de un organismo público a la operación 24/7 de un ISP de más de 50.000 abonados.
- **Tres cifras:**
  - **99%** · de disponibilidad, partiendo de caídas cada 30 minutos
  - **−90%** · en la factura de conectividad entre sedes
  - **10 min** · promedio en incidentes críticos
- **Botón principal:** Recorrer la sala →
- **Links chicos:** CV PDF · contacto@enzo-meneghini.com

Sale la cifra "21" de las tarjetas: queda en la línea. Unas 45 palabras visibles (hoy son 145).

---

## 2 de 5 · Agua Potable

- **Rótulo:** AGUA POTABLE DE JUJUY · AGO 2024 – ABR 2026
- **Título:** De caerse cada 30 minutos a 99% de disponibilidad
- **Cifra grande:** 99%
- **Línea:** Ataqué las causas en la red de 21 sucursales: un loop de capa 2, cableado degradado y gateways fuera de servicio.
- **Dos etiquetas:**
  - ASCENSO INTERNO · de Fullstack Developer Jr. a Encargado de Infraestructura TI
  - CONSULTOR EXTERNO · NOV 2026, ya fuera del organismo
- **Detalle (detrás del botón):**
  - Reduje un 90% la factura de conectividad entre sedes: reemplazamos una tirada de fibra exclusiva por conexiones individuales y pasamos varias conexiones a WireGuard.
  - Supervisé un equipo de 4 personas y la red de 21 sucursales; gestioné a los contratistas en recableados (dos edificios de más de 100 usuarios cada uno) y en mejoras de servidores.
  - Administré +15 servidores físicos y virtuales sobre Proxmox VE y Windows Server, y brindé soporte N3 sobre red y bases de datos.
  - Reforcé la seguridad: cierre de puertos expuestos verificado desde el exterior, segmentación por VLANs, equipos y sistemas actualizados y un gestor de contraseñas para el equipo.
  - Gestioné el presupuesto del área de infraestructura: compras, cotizaciones y selección de proveedores.
  - Definí políticas y estándares de calidad del área, un plan de recuperación ante desastres y un plan de backups. Implementé el inventario de activos de TI con GLPI.
  - Automaticé el despliegue de aplicaciones al hacer merge a main, eliminando la intervención manual de infraestructura.
  - Implementé servicios de IA on-premise con un LLM local sobre Ollama.
  - **Consultoría, nov 2026:** Agua Potable me contrató como consultor externo para resolver la caída del acceso RD Web/RDS. El problema era un desfase horario entre las VMs Hyper-V y el controlador de dominio que rompía Kerberos; corregí la jerarquía NTP del dominio y el acceso quedó restablecido.
  - **Antes, como Fullstack Developer Jr. (ago – dic 2024):** migré sistemas legacy de GeneXus a Java/Angular, con impacto directo en la facturación de +100.000 habitantes.

---

## 3 de 5 · Canal 4

- **Rótulo:** CANAL 4 JUJUY · NOC · ABR – AGO 2026
- **Título:** Disponibilidad cercana al 99%, incluso durante la migración a IPv6
- **Cifra grande:** 10 min · promedio en incidentes críticos
- **Línea:** Operé en turnos 24/7 la red FTTH y el data center de un ISP de más de 50.000 abonados, y participé en el diseño y la migración a dual stack IPv4/IPv6 con BGP y OSPF.
- **Detalle:**
  - Provisioné, diagnostiqué y puse en servicio abonados sobre OLTs y ONTs, con configuración de switches, routers y BGP.
  - Lideré reuniones técnicas en inglés con equipos internacionales.
  - Monitoreo con Grafana y Prometheus.
  - Gestioné solicitudes en Jira, escribí scripts Bash/Python y mantuve runbooks para tareas recurrentes del NOC.
  - Administré la central telefónica Issabel (Asterisk): internos, troncales SIP y troubleshooting de llamadas.

---

## 4 de 5 · Escala: Accenture y freelance

- **Rótulo:** ACCENTURE · PROYECTO RIO TINTO · OCT 2025 – ABR 2026
- **Título:** Site Lead en un sitio minero de unas 2.000 personas
- **Cifra grande:** 1.500 · equipos en la migración de la que participé
- **Línea:** Lideré un equipo de 4 técnicos en rotaciones de 14 días y coordiné cada relevo con el equipo entrante para mantener la continuidad del servicio.
- **Segunda línea:** Antes, de 2020 a 2024, diseñé e instalé redes y cableado estructurado para más de 25 clientes como freelance.
- **Detalle:**
  - Resolví incidentes de hardware, software y red en el momento, en coordinación con el equipo de IT local; realicé cableado y montaje de switches.
  - Usé Microsoft Intune para la gestión de los dispositivos del sitio y gestioné tickets en ServiceNow.
  - Gestioné altas, bajas y permisos de acceso con criterio de mínimo privilegio.
  - Freelance: trabajos como contratista de una empresa del sector eléctrico; resolví problemas de interferencia y rendimiento causados por cableado deficiente; DNS, dominios y certificados TLS/SSL para clientes.

---

## 5 de 5 · Lo que construyo

- **Rótulo:** BEXCA · ISITMYISP · DESDE SEP 2026
- **Título:** Del relevamiento a la puesta en marcha, con mi propia empresa
- **Cifra grande:** 3 · oficinas de más de 20 puestos cada una
- **Línea:** Con BEXCA diseñé la red, armé los racks de telecomunicaciones y coordiné a los 4 técnicos que contrato por obra.
- **Segunda línea:** En paralelo desarrollo isitmyisp, un monitor de conectividad open source que dice si la falla es de la red interna, del router o del ISP: 5 versiones publicadas y 277 tests automatizados.
- **Detalle:** los 3 proyectos destacados de hoy (isitmyisp, Asist.io y el servicio en alta disponibilidad) más el link a GitHub, y los servidores con videovigilancia sobre Frigate.

---

## Cierre · Contacto

- **Rótulo:** SALIDA · CREDENCIAL DE ACCESO
- **Título:** Escribime
- **Credencial:** tu foto (la única vez que aparece), Enzo Meneghini, el titular, Jujuy, Argentina · Inglés C1
- **Botones:** contacto@enzo-meneghini.com · LinkedIn · CV PDF (español) · CV PDF (inglés)
- **Formación, debajo:**
  - Analista Programador Universitario, Universidad Nacional de Jujuy, promedio 8,35
  - Tecnicatura en Hardware de PC y Redes, Universidad Nacional de Catamarca
  - Beca NetDreamTeam, CCNA y CCNP (en curso) · insignia Credly "CCNA: Introduction to Networks"
  - Lightera (ex Furukawa): FCP Fibras Ópticas, DCS Base y DCS Lab
  - EF SET 77/100 (C2)
- **Inventario de herramientas:** pasa a un botón "Ver herramientas" en este cierre.

---

## English version

Same rules: "50,000+" and "close to 99%", "took part" where the Spanish says participé, a team of 4, no "engineer", "expert" or "certified". Wording reused from the English CV (`general.json`) where it already exists.

### 1 of 5 · Verdict (cover)

- **Label:** ROOM 1 · DATA CENTER
- **Headline:** IT Infrastructure & Network Specialist · Team Lead · 24/7 Data Center
- **Line:** More than 6 years keeping critical services running: from the 21-branch network of a public organization to the 24/7 operation of an ISP with more than 50,000 subscribers.
- **Three figures:** 99% · availability, starting from outages every 30 minutes / −90% · on the connectivity bill between sites / 10 min · average on critical incidents
- **Main button:** Walk the room →
- **Small links:** CV PDF · contacto@enzo-meneghini.com

### 2 of 5 · Agua Potable

- **Label:** AGUA POTABLE DE JUJUY · AUG 2024 – APR 2026
- **Title:** From going down every 30 minutes to 99% availability
- **Line:** I went after the causes across the 21-branch network: a layer 2 loop, degraded cabling and gateways out of service.
- **Tags:** INTERNAL PROMOTION · from Jr. Fullstack Developer to IT Infrastructure Lead / EXTERNAL CONSULTANT · NOV 2026, after leaving the organization
- **Detail:** the English CV bullets, plus: "Strengthened security: exposed ports closed and verified from outside, VLAN segmentation, updated equipment and systems, and a password manager for the team." and the consulting job: "Agua Potable hired me as an external consultant to fix the failed RD Web/RDS access. The cause was a time drift between the Hyper-V VMs and the domain controller that broke Kerberos; I fixed the domain's NTP hierarchy and access was restored."

### 3 of 5 · Canal 4

- **Label:** CANAL 4 JUJUY · NOC · APR – AUG 2026
- **Title:** Availability close to 99%, even during the IPv6 migration
- **Figure:** 10 min · average on critical incidents
- **Line:** I operated, in 24/7 shifts, the FTTH network and data center of an ISP with more than 50,000 subscribers, and took part in the design and migration to IPv4/IPv6 dual stack with BGP and OSPF.
- **Detail:** provisioning on OLTs and ONTs; technical meetings in English; Grafana and Prometheus; Jira, Bash/Python and runbooks; the Issabel (Asterisk) phone system: extensions, SIP trunks and call troubleshooting.

### 4 of 5 · Scale: Accenture and freelance

- **Label:** ACCENTURE · RIO TINTO PROJECT · OCT 2025 – APR 2026
- **Title:** Site Lead at a mining site of about 2,000 people
- **Figure:** 1,500 · computers in the migration I took part in
- **Line:** I led a team of 4 technicians in 14-day rotations and coordinated every handover with the incoming team to keep the service running.
- **Second line:** Before that, from 2020 to 2024, I designed and installed networks and structured cabling for more than 25 clients as a freelancer.

### 5 of 5 · What I build

- **Label:** BEXCA · ISITMYISP · SINCE SEP 2026
- **Title:** From site survey to go-live, with my own company
- **Figure:** 3 · offices with more than 20 workstations each
- **Line:** With BEXCA I designed the network, built the telecom racks and coordinated the 4 technicians I hire per job.
- **Second line:** Alongside, I build isitmyisp, an open source connectivity monitor that tells you whether the fault is the internal network, the router or the ISP: 5 releases and 277 automated tests.

### Close · Contact

- **Label:** EXIT · ACCESS BADGE
- **Title:** Write to me
- **Badge:** photo, Enzo Meneghini, the headline, Jujuy, Argentina · English C1
- **Buttons:** contacto@enzo-meneghini.com · LinkedIn · CV PDF (Spanish) · CV PDF (English)
- **Education:** the English education and course names from the CV · EF SET 77/100 (C2)
- **Tools inventory:** "See tools" button.
