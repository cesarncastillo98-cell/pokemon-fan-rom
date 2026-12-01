// Prueba de pokemon-fan-rom: dinero por Pokémon salvaje derrotado.
#include "global.h"
#include "test/battle.h"

WILD_BATTLE_TEST("fan-rom: derrotar un Pokémon salvaje da nivel x 10 de dinero")
{
    u32 level = 0;
    PARAMETRIZE { level = 5; }
    PARAMETRIZE { level = 20; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Level(50); }
        OPPONENT(SPECIES_CATERPIE) { Level(level); HP(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        MESSAGE("The wild Caterpie fainted!");
        if (level == 5)
            MESSAGE("You got ¥50 for winning!");
        else
            MESSAGE("You got ¥200 for winning!");
    }
}
