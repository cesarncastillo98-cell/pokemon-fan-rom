#ifndef GUARD_CONFIG_FANROM_H
#define GUARD_CONFIG_FANROM_H

// Ajustes propios del proyecto pokemon-fan-rom.
// Ver fanrom/LINEAMIENTOS.md

// Dinero al derrotar Pokémon salvajes: nivel del Pokémon * este valor (x2 con Moneda Amuleto).
// Valor provisional: nivel 5 -> 50, nivel 50 -> 500.
#define FANROM_WILD_MONEY_PER_LEVEL   10

// Muestra un reloj (hora del juego, HH:MM) al abrir el menú de inicio.
#define FANROM_START_MENU_CLOCK       TRUE

// Excavación: capas que rompe el martillo en la casilla golpeada y en sus 8 vecinas.
// (El pico rompe 2 en la golpeada y 1 en las 4 adyacentes, como en la base.)
#define FANROM_MINING_HAMMER_LAYERS   2

// Excavación: probabilidad (de 100) de cada rareza por objeto enterrado. Lo que sobra es "muy raro" (Tablas).
// Común: Fragmentos, Esferas, Escama Corazón. Poco común: rocas de clima, Piedra Dura/Eterna, Revivir...
// Raro: piedras evolutivas, fósiles, Revivir Máximo. Muy raro: las 16 Tablas.
#define FANROM_MINING_CHANCE_COMMON     55
#define FANROM_MINING_CHANCE_UNCOMMON   30
#define FANROM_MINING_CHANCE_RARE       12

// Prueba: incluir tilesets y mapas de Kanto (FRLG) en la ROM de Hoenn.
#define FANROM_INCLUDE_KANTO          TRUE

#endif // GUARD_CONFIG_FANROM_H
