# Plan de desarrollo — paso a paso

Regla general: avanzar por **rebanadas jugables**. Cada fase termina con una ROM que compila y se prueba en emulador (mGBA).

## Fase 0 — Preparación (1–2 semanas)
- [ ] Decidir nombre del proyecto.
- [x] Resolver los puntos de la sección 8 de LINEAMIENTOS.md.
- [x] Crear una cuenta de GitHub (si no tienes) y un repositorio **privado**.
- [x] Repositorio privado `cesarncastillo98-cell/pokemon-fan-rom` con la base y su historial (se compila en Linux, no en la Mac Intel: Homebrew ya no la soporta).
- [x] Entorno: se compila en Linux (Claude); en la Mac solo mGBA para jugar.
- [ ] Instalar herramientas: mGBA (emulador), Porymap (editor de mapas), Poryscript (scripts).
- [x] Compilar la base sin cambios y confirmar que arranca en mGBA.

## Fase 1 — Núcleo de reglas (2–4 semanas)
Cambios de configuración y código pequeño sobre Hoenn, sin mapas nuevos:
- [x] Shiny 1/1000.
- [x] Mecánicas Gen 4: división físico/especial, habilidades, objetos, movimientos.
- [x] Limitar la Pokédex a 493 especies.
- [x] Evoluciones por intercambio → por nivel.
- [x] Experiencia y dinero en todas las victorias (también salvajes).
- [x] Correr en interiores.
- [x] Reloj al abrir el menú.
**Entregable:** Esmeralda con reglas Gen 4.

## Fase 2 — Prototipo de excavación ✅ cerrada el 1-dic-2026 (ver FASE2_EXCAVACION.md)
Primer sistema nuevo, sirve como prueba de capacidad del proyecto:
- [x] Diseñar la pantalla de excavación adaptada a GBA (cursor + botones).
- [x] Programar cuadrícula, 6 capas, pico/martillo y medidor de grieta.
- [x] Tabla de objetos enterrados.
- [x] Una cueva de prueba con 3 paredes.
**Entregable:** minijuego jugable de punta a punta.

## Fase 3 — Diseño en papel (en paralelo, 2–4 semanas)
- [ ] Hoja de cálculo: las 493 especies → ruta, método y hora del día.
- [ ] Mapa del mundo: cómo se conectan las 4 regiones.
- [ ] Guion de la historia del Team Rocket.
- [ ] Lista de sidequests.
- [ ] Tabla de drops de materiales por especie.
- [ ] Curva de dificultad (niveles de líderes por región).

## Fase 4 — Mundo (la fase más larga: meses o años)
Orden sugerido:
1. [ ] Hoenn (ya existe): redistribuir Pokémon salvajes y ajustar dificultad.
2. [ ] Kanto: portar los mapas desde la descompilación de FireRed (`pret/pokefirered`).
3. [ ] Sinnoh: reconstruir en estilo GBA, empezando por Ciudad Pirita, el Museo de la Mina y el Subsuelo.
4. [ ] Johto: construir desde cero.
- [ ] Medir el tamaño de la ROM al terminar cada región.

## Fase 5 — Sistemas del mundo
- [ ] Día y noche (iluminación + Pokémon por horario).
- [ ] Drops de Pokémon salvajes.
- [ ] Concursos: ajustar los de Esmeralda a 493 especies y movimientos Gen 4.
- [ ] Revisar pesca, Safari, Base Secreta y tragamonedas (ya existen en Esmeralda) y aplicar los cambios de los lineamientos.
- [ ] Medallas mejoradas.

## Fase 6 — Contenido de desafío
- [ ] Challenge Tower de 21 salas.
- [ ] Mazmorra infinita: generación de pisos, escalado, puntuación y rango.
- [ ] Varios formatos de combate.

## Fase 7 — Arte y música
- [ ] Paletas a todo color y nuevas interfaces.
- [ ] Fondos de combate.
- [ ] Música: priorizar temas por región y convertirlos al formato de GBA.

## Fase 8 — Balance, pruebas y lanzamiento
- [ ] Partida completa de principio a fin (playtest).
- [ ] Beta cerrada con testers.
- [ ] Corrección de errores.
- [ ] Generar parche BPS/UPS y documentación con créditos.
