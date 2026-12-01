# Lineamientos del proyecto — Fan ROM Pokémon (Gen I–IV)

> Proyecto de fans, sin fines de lucro. Se distribuye **solo como parche** (BPS/UPS), nunca la ROM ni assets originales.
> Base técnica recomendada: **pokeemerald-expansion** (GBA), por el lineamiento "Classic Generation III artwork, maps, and visual identity preserved".

---

## 1. Identidad visual y presentación
- Full-Color Graphics: entornos, Pokémon, batallas e interfaz colorizados.
- Se preservan el arte clásico de Gen III, los mapas y la identidad visual.
- New graphics and custom interfaces / Updated graphics.
- Beautiful Battle Backgrounds.
- Clock when opening the menu.
- Improved medals.

## 2. Mundo y contenido
- Regiones: **Kanto, Johto, Hoenn, Sinnoh**.
- Pokémon de las primeras 4 generaciones (493 especies).
- Cada especie colocada en zonas acordes al lore y a su tipo.
- Improved wild Pokémon distribution.
- Enhanced Team Rocket storyline.
- Sidequests.
- Day and night.
- Running Indoors.
- Wild Pokémon now drop materials or items.

## 3. Regla de obtención
Todos los Pokémon se obtienen por medios normales, es decir:
- Captura en estado salvaje
- Evolución con un método dentro del juego
- Regalo al jugador
- Compra
- Restauración de un fósil

## 4. Mecánicas de combate y progresión
- Trade Evolutions Now Work by Level.
- Earn experience and prize money from every victory.
- Several battle formats.
- Increased difficulty.
- Shiny rate: **1/1000**.
- Items: base Gen 4 (Choice Scarf, Life Orb, Focus Sash, mochila ilimitada).
- Habilidades y movimientos: base Gen 4 (Stealth Rock, Close Combat, U-turn, Levitate, Technician), enriquecida con Rest/Sleep Talk de Gen 2 y Earthquake/Surf clásicos de Gen 1.
- Implementar y validar las mecánicas núcleo de Gen I–IV: combate por turnos, ciclo día/noche, crianza, habilidades, naturalezas, combates dobles, división físico/especial. **Sin funciones en línea: todo es local.**
- **Buscapelea (Vs. Seeker):** objeto que permite volver a combatir contra entrenadores ya derrotados, después de un tiempo de recarga.

## 5. Contenido de desafío
- **Challenge Tower** de 21 salas, con combates consecutivos y eventos.
- **Mazmorra infinita**:
  - Los enemigos escalan con el progreso en la mazmorra.
  - Cada intento recibe una puntuación al final.
  - Un rango basado en la puntuación, en el lugar donde antes estaba el "rescue rank".

## 6. Música
- Se implementan los soundtracks de todas las ROMs.

---

## 7. Sistemas y minijuegos

### 7.1 Excavación del Subsuelo de Sinnoh
**Activación:** en el mapa del Subsuelo, puntos brillantes marcan paredes excavables. El jugador se acerca y pulsa A frente a la pared.
**Controles (adaptación GBA, decidido):** cursor con la cruceta para elegir la casilla, A para golpear, botón dedicado (p. ej. R) para cambiar entre pico y martillo.
**Objetivo:** descubrir por completo 2–4 objetos enterrados antes de que la pared colapse.

**Cuadrícula y capas** (cada casilla hasta 6 capas):

| Capa | Apariencia | Golpes para romper |
|---|---|---|
| 1 | Tierra clara con grieta | 1 |
| 2 | Tres piedritas en tierra clara | 2 |
| 3 | Tierra oscura con grieta | 2 |
| 4 | Una piedrita en tierra oscura | 2 |
| 5 | Dos rocas grandes en tierra oscura | 3 |
| 6 | Una roca grande en tierra oscura | 3 |

**Herramientas:**
- **Pico** — rompe 2 capas en la casilla golpeada y 1 capa en las adyacentes (sin diagonales). Preciso, poco estrés a la pared.
- **Martillo** — rompe 2 capas en la casilla golpeada y 2 capas en las adyacentes incluyendo diagonales. Área amplia, mucho estrés.

**Medidor de grieta (colapso):** una barra crece con cada golpe; al llegar al final la pared colapsa y se pierde todo lo que no esté totalmente descubierto.

**Objetos enterrados (2–4 por pared, sin duplicados):**

| Tipo | Ejemplos |
|---|---|
| Fósiles | Cráneo (Cranidos), Coraza (Shieldon) desde el inicio; Helix, Domo, Garra, Raíz, Ámbar Viejo tras la Pokédex Nacional |
| Piedras evolutivas | Fuego, Agua, Trueno, Hoja, Lunar, Solar, Día, Noche, Alba, Oval |
| Tablas | 18 tablas de tipo para Arceus |
| Fragmentos | Azul, Rojo, Verde, Amarillo → 3 se cambian por una MT o una piedra |
| Esferas | Azul, Roja, Verde, Amarilla → se cambian a NPCs por objetos de Base Secreta |
| Objetos de combate | Revivir, Escama Corazón, Piedra Eterna, Piedra Dura, Roca Helada, Roca Calor, Roca Lluvia |

**No extraíble:** piezas de hierro incrustadas que bloquean esa zona.
**Revivir fósiles:** Museo de la Mina en Ciudad Pirita (Oreburgh); el Pokémon llega a nivel 20.

### 7.2 Concursos Pokémon (sistema insignia)
- 5 categorías: Carisma, Belleza, Dulzura, Ingenio, Dureza.
- 4 rangos: Normal → Super → Hiper → Master.
- Estructura:
  1. **Primera ronda:** el público vota según la condición del Pokémon (subida con Pokécubos).
  2. **Segunda ronda:** 4 turnos ejecutando movimientos; el medidor de emoción sube según el tipo de concurso del movimiento.
- Pokécubos en la Licuadora de Bayas (hasta 4 bayas); color y nivel definen qué estadística suben.
- Cultivo de bayas como requisito: plantar, regar, esperar días del juego, cosechar.

### 7.3 Pesca
- Caña Vieja / Caña Buena / Supercaña en cualquier casilla de agua.
- Esperar el indicador "!" y pulsar A a tiempo.
- Cada caña da un nivel distinto de Pokémon.

### 7.4 Zona Safari
- Cuota de Safari Balls (normalmente 30).
- Cada lanzamiento puede espantar al Pokémon; si huye, la bola se pierde.
- Mecánica de hierba: correr por la hierba alta hace que el objetivo huya antes pero sube la tasa de captura *(diseño propio, ver nota técnica)*.

### 7.5 Base Secreta
- Decorar una cueva con objetos, dejar un Pokémon dentro para curar y exhibir trofeos (cintas, copas).

### 7.6 Tragamonedas — Casino
- Ubicación: Ciudad Trigal (Johto) y Ciudad Azulona (Kanto).
- Tres rodillos (Pokémon, objetos, números); tres iguales = premio (hasta ×100); coincidencias parciales = premio menor.
- Monedas → MTs o Pokémon exclusivos (Dratini, Eevee, Porygon, Wobbuffet, Larvitar…).
- Controles: A para girar, B para salir.

---

## 8. Notas técnicas y puntos a confirmar

### Decisiones tomadas (30-nov-2026)
- Excavación con cursor y botones (punto 1).
- Johto se construye desde cero (punto 2).
- Sin funciones en línea; todo local (punto 5).
- Tragamonedas, Safari y excavación usan valores propios del proyecto (puntos 7, 8 y 9).
- La lista de minijuegos está completa; el salto en la numeración era solo de formato (punto 10).
- Se añade el Buscapelea (Vs. Seeker).

### Pendientes
- Punto 3 (tamaño de ROM): se medirá región por región.
- Punto 4 (música de DS): hay que definir el criterio de conversión.
- Punto 6: "full-color" vs. arte Gen III.

### Notas originales

1. **Pantalla táctil y doble pantalla.** La GBA no tiene pantalla táctil ni dos pantallas. En el Subsuelo y la excavación, "tocar la pantalla" se reemplaza por un cursor con la cruceta y el cambio de herramienta por un botón (por ejemplo, R).
2. **Johto.** Ninguno de los juegos que tienes es de Johto (Oro/Plata/Cristal o HeartGold/SoulSilver). Johto tendría que construirse desde cero, o usando como referencia un juego de Johto que poseas legalmente.
3. **Tamaño de ROM.** Una ROM de GBA tiene un máximo de 32 MB. Cuatro regiones, 493 especies y la música de todos los juegos probablemente no quepan sin comprimir y priorizar. Esto es una inferencia: hay que medirlo durante el desarrollo.
4. **Música de DS en GBA.** Los soundtracks de Diamante/Perla tienen que convertirse o rearreglarse para el chip de sonido de GBA. No se pueden importar directamente.
5. **Conectividad en línea.** La GBA solo tiene cable link / adaptador inalámbrico; no hay internet nativo. Lo realista es intercambio y combate por enlace (en emulador o hardware). El "online" real queda **en duda**.
6. **"Full-color" vs. "arte clásico Gen III preservado".** Hay que decidir si "full-color" significa paletas mejoradas sobre el arte de Gen III (compatible) o sprites nuevos (lo contradice).
7. **Tragamonedas — datos a verificar.** El costo de "500 monedas por jugada" y la lista de MTs/Pokémon por casino no coinciden con lo que conozco de los juegos de Gen II (donde, hasta donde sé, se apostaban de 1 a 3 monedas). No puedo confirmarlo; hay que definir los valores propios del proyecto.
8. **Safari — mecánica de hierba.** No corresponde a una mecánica original que yo conozca; se trata como diseño propio.
9. **Tabla de capas de excavación.** Proviene de tu descripción; conviene verificar los valores contra el juego original o fijarlos como valores propios.
10. **Numeración de minijuegos.** En tu lista original falta el punto 4 (pasa de Safari, 3, a Base Secreta, 5). ¿Falta un minijuego?

## 9. Reglas legales
- Usar solo copias propias y legales de los juegos.
- Las ROMs originales viven en `roms_originales/` y **nunca** se suben a ningún repositorio ni se comparten.
- Distribuir únicamente parches.
- Sin monetización.
- Acreditar a pret y RHH (pokeemerald-expansion) y a todos los recursos de la comunidad que se usen.
