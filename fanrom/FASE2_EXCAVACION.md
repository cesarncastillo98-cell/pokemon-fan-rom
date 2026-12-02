# Fase 2 — Excavación: base vs. lineamientos

**Estado: cerrada (1-dic-2026).** Probada en juego por César: minijuego, rocas que desaparecen, menús, mensajes, intercambios y decoración colocada en el cuarto. Lógica de intercambios cubierta por pruebas automáticas.

Base: `src/mining_minigame.c` (pokeemerald-expansion). Acceso de prueba: mantener R + Start → Utilities… → Mining Minigame.

## Ya coincide con el diseño
- Pared en cuadrícula (12 × 8) con 6 capas por casilla.
- Cursor con cruceta, A para golpear, L = pico, R = martillo.
- Pico: 2 capas en la casilla golpeada, 1 en las 4 adyacentes.
- Medidor de grieta: el martillo lo llena el doble que el pico; al llenarse, la pared colapsa.
- 2–4 objetos por pared.
- Piedras/hierro incrustados que no se pueden extraer.
- Objetos presentes: Fragmentos (4), Escama Corazón, Revivir, Piedra Eterna, Piedra Dura, Roca Helada/Calor/Lluvia, piedras Fuego/Agua/Trueno/Hoja/Lunar/Solar, Fósil Cráneo y Coraza.
- Extras de la base (se conservan por ahora): Trozo Estrella, Bola Férrea, Revivir Máximo, Piedra Oval, Refleluz, Roca Suave, Piedra Espíritu.

## Cambiado en v0.4
- Martillo: 2 capas en la casilla golpeada y en sus 8 vecinas (`FANROM_MINING_HAMMER_LAYERS`). Antes: centro 4, laterales 2, diagonales 1.
- Sin objetos repetidos en la misma pared.

## Decisiones
- Sistema de capas: se mantiene el de la base (cada golpe quita capas; el dibujo de la casilla indica cuántas quedan). La tabla de "golpes por capa" queda como referencia visual.

## Cambiado en v0.5
- 24 objetos nuevos con gráficos originales (estilo GBA, generados con `fanrom/tools/gen_mining_sprites_gba.py`; vista previa en `fanrom/preview_excavacion_gba.png`. La versión estilo DS queda como referencia en `gen_mining_sprites_v2.py`):
  - Piedras Alba, Noche y Día.
  - Fósiles Helix, Domo, Garra, Raíz y Ámbar Viejo (solo tras la Pokédex Nacional).
  - 16 Tablas (las de Gen 4; la Tabla Duende es de Gen 6).
- Todos los nuevos van en la tabla de rareza "rara".

## Pendiente
- [x] Gráficos estilo GBA: rampas de 3–5 tonos, sombreado en bandas limpias sin tramado, contornos oscuros, grabados nítidos, emblema por tipo en las Tablas.
- [x] Cráneo y Coraza rediseñados en estilo GBA (reemplazan los de la base).
- [ ] Verificar el origen del resto de gráficos del minijuego que vienen de la base (otros objetos, piedras, interfaz).
- [x] 4 Esferas creadas como objetos (precio 0, solo intercambio), con ícono de mochila y sprite de excavación propios. Rareza: común.
- [x] Rarezas (por objeto enterrado, configurables en `include/config/fanrom.h`):
  - Común 55 %: 4 Fragmentos, 4 Esferas, Escama Corazón.
  - Poco común 30 %: Piedra Dura, Piedra Eterna, Revivir, Bola Férrea, rocas de clima, Refleluz, Trozo Estrella.
  - Raro 12 %: 9 piedras evolutivas, Piedra Oval, Revivir Máximo, Piedra Espíritu, 7 fósiles.
  - Muy raro 3 %: 16 Tablas.
- [x] Cueva de prueba `MAP_FANROM_TEST_CAVE` (grupo Dungeons, reutiliza el diseño de la cámara de Steven en Cueva Granito): 3 paredes (roca), Coleccionista de Fragmentos (Hiker) y Comerciante de Esferas (Expert F). Generada con `fanrom/tools/gen_test_cave.py`. Las paredes reaparecen al volver a entrar al mapa (solo para pruebas). La salida lleva al Centro Pokémon de Ciudad Férrica.
- [ ] Marcar las paredes con un destello en vez de una roca.
- [ ] Verificar el origen de los gráficos del minijuego de la base (regla: sin assets extraídos de juegos comerciales).
- [x] Intercambios aprobados e implementados (de momento en la cueva de prueba):
  - Fragmentos: 3 del mismo color → Piedra Fuego/Agua/Trueno/Hoja; 1 de cada color → MT Trampa Rocas, luego Avalancha, luego Terremoto (una vez cada una; flags `FLAG_UNUSED_0x021`–`0x023`).
  - MTs nuevas: Trampa Rocas (TM51) y Avalancha (TM52) añadidas a `include/constants/tms_hms.h`.
  - Esferas: por color, 2/3/3/5/10 Esferas → cojín/ladrillo o planta/globo/póster o alfombra/tienda o muñeco; 5 de cada color → Glitter Mat.
