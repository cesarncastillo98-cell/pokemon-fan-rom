// Pruebas automáticas de los cambios propios de pokemon-fan-rom.
// Ejecutar: make check TESTS="fan-rom"
#include "global.h"
#include "item.h"
#include "new_game.h"
#include "pokemon.h"
#include "test/test.h"

static enum Species FanRom_EvoTarget(enum Species species, u32 level, enum Item heldItem)
{
    struct Pokemon mon;
    bool32 canStopEvo = TRUE;
    CreateMon(&mon, species, level, 0, OTID_STRUCT_PLAYER_ID);
    SetMonData(&mon, MON_DATA_HELD_ITEM, &heldItem);
    return GetEvolutionTargetSpecies(&mon, EVO_MODE_NORMAL, ITEM_NONE, NULL, &canStopEvo, CHECK_EVO);
}

TEST("fan-rom: tasa shiny 65/65536 (~1/1008)")
{
    EXPECT_EQ(SHINY_ODDS, 65);
}

// Nota: el entorno de pruebas reactiva todas las especies (include/config/test.h),
// así que aquí se verifica la configuración del juego, no gSpeciesInfo.
TEST("fan-rom: configuración solo con Gen 1-4")
{
    EXPECT(P_GEN_4_POKEMON);
    EXPECT(!P_GEN_5_POKEMON);
    EXPECT(!P_GEN_6_POKEMON);
    EXPECT(!P_GEN_7_POKEMON);
    EXPECT(!P_GEN_8_POKEMON);
    EXPECT(!P_GEN_9_POKEMON);
}

TEST("fan-rom: evoluciones por intercambio simples al nivel 36")
{
    enum Species from = SPECIES_NONE, to = SPECIES_NONE;
    PARAMETRIZE { from = SPECIES_KADABRA;  to = SPECIES_ALAKAZAM; }
    PARAMETRIZE { from = SPECIES_MACHOKE;  to = SPECIES_MACHAMP; }
    PARAMETRIZE { from = SPECIES_GRAVELER; to = SPECIES_GOLEM; }
    PARAMETRIZE { from = SPECIES_HAUNTER;  to = SPECIES_GENGAR; }
    EXPECT_EQ(FanRom_EvoTarget(from, 35, ITEM_NONE), SPECIES_NONE);
    EXPECT_EQ(FanRom_EvoTarget(from, 36, ITEM_NONE), to);
}

TEST("fan-rom: evoluciones por intercambio con objeto al subir de nivel equipándolo")
{
    enum Species from = SPECIES_NONE, to = SPECIES_NONE;
    enum Item item = ITEM_NONE;
    PARAMETRIZE { from = SPECIES_ONIX;     item = ITEM_METAL_COAT;     to = SPECIES_STEELIX; }
    PARAMETRIZE { from = SPECIES_SCYTHER;  item = ITEM_METAL_COAT;     to = SPECIES_SCIZOR; }
    PARAMETRIZE { from = SPECIES_SEADRA;   item = ITEM_DRAGON_SCALE;   to = SPECIES_KINGDRA; }
    PARAMETRIZE { from = SPECIES_POLIWHIRL;item = ITEM_KINGS_ROCK;     to = SPECIES_POLITOED; }
    PARAMETRIZE { from = SPECIES_SLOWPOKE; item = ITEM_KINGS_ROCK;     to = SPECIES_SLOWKING; }
    PARAMETRIZE { from = SPECIES_PORYGON;  item = ITEM_UPGRADE;        to = SPECIES_PORYGON2; }
    PARAMETRIZE { from = SPECIES_PORYGON2; item = ITEM_DUBIOUS_DISC;   to = SPECIES_PORYGON_Z; }
    PARAMETRIZE { from = SPECIES_ELECTABUZZ; item = ITEM_ELECTIRIZER;  to = SPECIES_ELECTIVIRE; }
    PARAMETRIZE { from = SPECIES_MAGMAR;   item = ITEM_MAGMARIZER;     to = SPECIES_MAGMORTAR; }
    PARAMETRIZE { from = SPECIES_RHYDON;   item = ITEM_PROTECTOR;      to = SPECIES_RHYPERIOR; }
    PARAMETRIZE { from = SPECIES_DUSCLOPS; item = ITEM_REAPER_CLOTH;   to = SPECIES_DUSKNOIR; }
    PARAMETRIZE { from = SPECIES_CLAMPERL; item = ITEM_DEEP_SEA_TOOTH; to = SPECIES_HUNTAIL; }
    PARAMETRIZE { from = SPECIES_CLAMPERL; item = ITEM_DEEP_SEA_SCALE; to = SPECIES_GOREBYSS; }
    PARAMETRIZE { from = SPECIES_FEEBAS;   item = ITEM_PRISM_SCALE;    to = SPECIES_MILOTIC; }
    // Sin el objeto no llega a esa evolución (puede tener otra, p. ej. Slowpoke -> Slowbro)
    EXPECT_NE(FanRom_EvoTarget(from, 50, ITEM_NONE), to);
    EXPECT_EQ(FanRom_EvoTarget(from, 50, item), to);
}

TEST("fan-rom: el Buscapelea se entrega al iniciar partida nueva")
{
    NewGameInitData();
    EXPECT(CheckBagHasItem(ITEM_VS_SEEKER, 1));
}


TEST("fan-rom: las Esferas existen y no se pueden vender")
{
    enum Item item = ITEM_NONE;
    PARAMETRIZE { item = ITEM_RED_SPHERE; }
    PARAMETRIZE { item = ITEM_BLUE_SPHERE; }
    PARAMETRIZE { item = ITEM_GREEN_SPHERE; }
    PARAMETRIZE { item = ITEM_YELLOW_SPHERE; }
    EXPECT_EQ(GetItemPrice(item), 0);
    EXPECT_EQ(GetItemPocket(item), POCKET_ITEMS);
}
