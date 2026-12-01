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

#endif // GUARD_CONFIG_FANROM_H
