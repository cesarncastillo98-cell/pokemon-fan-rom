# Fase 2 — Excavación: base vs. lineamientos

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
- [ ] Ajustar rarezas (hoy las Tablas son 16 de 41 objetos raros).
- [ ] Cueva de prueba con 3 paredes brillantes en el mapa.
- [ ] Verificar el origen de los gráficos del minijuego de la base (regla: sin assets extraídos de juegos comerciales).
- [ ] NPCs de intercambio: 3 Fragmentos → MT/piedra; Esferas → objetos de Base Secreta.
