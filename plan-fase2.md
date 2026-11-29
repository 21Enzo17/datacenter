# Fase 2 · plan de implementación (en curso)

Textos aprobados: `textos-fase2.md`. Todavía no se tocó `template.html`.

## Paradas nuevas (6)
veredicto (hero) · agua-potable · canal-4 · escala · construyo · contacto (cierre).
Minijuegos: agua-potable → "agua-potable"; canal-4 → "noc"; escala → "staging" y "cableado"; construyo → "bexca" y "proyectos"; contacto → "inventario".

## Pasillo recto (la cámara avanza siempre hacia +z, por x ≈ 6,5)
- Veredicto: queda la vista aérea actual (entra con fundido, es la toma de apertura).
- Agua Potable: cámara ≈ (7.0, 1.55, 0) mirando al oeste por el pasillo frío.
- Canal 4: cámara ≈ (6.6, 1.55, 3.2) mirando a la pared del NOC. Ojo: el giro desde Agua da ~138° y supera el límite de 135° del fundido; correr un poco el objetivo de Agua o del NOC.
- Escala: mover staging a SX ≈ 3.2, SZ ≈ 5.6 (mesa x 2.6–5.6, z 5.05–6.15); cámara ≈ (6.6, 1.65, 5.0) mirando al oeste. El holograma (1.0, 3.4) no choca.
- Construyo: cámara ≈ (6.0, 1.45, 7.6) mirando al rack de BEXCA (4.0, 9.45).
- Contacto: mover el aparador de formación a vx ≈ 6.9 (pared del fondo, z 10.985), entre BEXCA (x 4.3) y el rack del ISP (x 9.35); cámara ≈ (6.9, 1.55, 8.4) mirando a +z.
- Actualizar SOLID para staging y aparador; spots de modo libre con las posiciones nuevas.
- El escritorio del NOC ocupa x 7.5–9.1, z 2.85–8.15: el pasillo de la cámara pasa por x < 7.5.

## Pendiente en el código
Ver la lista de cambios por línea en el resumen de la sesión: L2 junto a `t`, STOPS y STAT_LIST (3 cifras), render y storyHTML nuevos, syncChrome "2 de 5 · Agua Potable", sacar el plano, teclas 1–6, `startGame` → go(1), `mgOpen` con `STOPS[cur].label`, autoarranque de "Ver en 1 minuto", foto solo en la credencial del cierre (sacarla de PHOTO del hero, de drawIntro y del holograma), LEDs rojo → hielo en la apertura, filtrar Netflix OCA y Google GGC de los chips de Canal 4.
