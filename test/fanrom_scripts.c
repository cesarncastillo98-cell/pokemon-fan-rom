// Pruebas de la lógica de los NPCs de intercambio de la cueva de prueba (pokemon-fan-rom).
// Se prueban las rutinas "Core" de data/maps/FanromTestCave/scripts.inc, que no muestran mensajes.
// Los menús y textos de los NPCs no se pueden probar aquí (requieren el overworld).
// Ejecutar: make check TESTS="fan-rom"
#include "global.h"
#include "decoration_inventory.h"
#include "event_data.h"
#include "item.h"
#include "constants/decorations.h"
#include "test/overworld_script.h"
#include "test/test.h"

static void FanRom_ResetState(void)
{
    ClearBag();
    ClearDecorationInventories();
    FlagClear(FLAG_UNUSED_0x021);
    FlagClear(FLAG_UNUSED_0x022);
    FlagClear(FLAG_UNUSED_0x023);
}

// ---------------- 1. Fragmentos -> piedra ----------------
TEST("fan-rom: Fragmentos sin suficientes no dan piedra")
{
    FanRom_ResetState();
    AddBagItem(ITEM_RED_SHARD, 2);
    VarSet(VAR_0x8005, ITEM_RED_SHARD);
    VarSet(VAR_0x8006, ITEM_FIRE_STONE);
    RUN_OVERWORLD_SCRIPT(
        call FanromTestCave_EventScript_CoreShardForStone;
    );
    EXPECT_EQ(VarGet(VAR_RESULT), 1);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_RED_SHARD), 2);
    EXPECT(!CheckBagHasItem(ITEM_FIRE_STONE, 1));
}

TEST("fan-rom: 3 Fragmentos del mismo color dan su piedra")
{
    enum Item shard = ITEM_NONE, stone = ITEM_NONE;
    PARAMETRIZE { shard = ITEM_RED_SHARD;    stone = ITEM_FIRE_STONE; }
    PARAMETRIZE { shard = ITEM_BLUE_SHARD;   stone = ITEM_WATER_STONE; }
    PARAMETRIZE { shard = ITEM_YELLOW_SHARD; stone = ITEM_THUNDER_STONE; }
    PARAMETRIZE { shard = ITEM_GREEN_SHARD;  stone = ITEM_LEAF_STONE; }
    FanRom_ResetState();
    AddBagItem(shard, 4);
    VarSet(VAR_0x8005, shard);
    VarSet(VAR_0x8006, stone);
    RUN_OVERWORLD_SCRIPT(
        call FanromTestCave_EventScript_CoreShardForStone;
    );
    EXPECT_EQ(VarGet(VAR_RESULT), 0);
    EXPECT_EQ(CountTotalItemQuantityInBag(shard), 1);
    EXPECT_EQ(CountTotalItemQuantityInBag(stone), 1);
}

// ---------------- 2. MTs ----------------
TEST("fan-rom: 1 Fragmento de cada color da las 3 MTs en orden y luego ya no")
{
    FanRom_ResetState();
    AddBagItem(ITEM_RED_SHARD, 4);
    AddBagItem(ITEM_BLUE_SHARD, 4);
    AddBagItem(ITEM_YELLOW_SHARD, 4);
    AddBagItem(ITEM_GREEN_SHARD, 4);

    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreShardTM;);
    EXPECT_EQ(VarGet(VAR_RESULT), 0);
    EXPECT_EQ(VarGet(VAR_0x8006), ITEM_TM_STEALTH_ROCK);
    EXPECT(CheckBagHasItem(ITEM_TM_STEALTH_ROCK, 1));

    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreShardTM;);
    EXPECT_EQ(VarGet(VAR_RESULT), 0);
    EXPECT_EQ(VarGet(VAR_0x8006), ITEM_TM_ROCK_SLIDE);
    EXPECT(CheckBagHasItem(ITEM_TM_ROCK_SLIDE, 1));

    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreShardTM;);
    EXPECT_EQ(VarGet(VAR_RESULT), 0);
    EXPECT_EQ(VarGet(VAR_0x8006), ITEM_TM_EARTHQUAKE);
    EXPECT(CheckBagHasItem(ITEM_TM_EARTHQUAKE, 1));

    // Se cobró 1 de cada color por MT
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_RED_SHARD), 1);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_BLUE_SHARD), 1);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_YELLOW_SHARD), 1);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_GREEN_SHARD), 1);

    // Cuarta vez: ya no hay MTs y no cobra
    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreShardTM;);
    EXPECT_EQ(VarGet(VAR_RESULT), 3);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_RED_SHARD), 1);
}

TEST("fan-rom: la MT pide un Fragmento de cada color")
{
    FanRom_ResetState();
    AddBagItem(ITEM_RED_SHARD, 5);
    AddBagItem(ITEM_BLUE_SHARD, 5);
    AddBagItem(ITEM_YELLOW_SHARD, 5); // falta el verde
    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreShardTM;);
    EXPECT_EQ(VarGet(VAR_RESULT), 1);
    EXPECT(!CheckBagHasItem(ITEM_TM_STEALTH_ROCK, 1));
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_RED_SHARD), 5);
    EXPECT(!FlagGet(FLAG_UNUSED_0x021));
}

// ---------------- 3. Esferas -> decoraciones ----------------
TEST("fan-rom: Esferas se cambian por decoraciones y llegan al PC")
{
    FanRom_ResetState();
    AddBagItem(ITEM_RED_SPHERE, 10);

    // Fire Cushion por 2
    VarSet(VAR_0x8005, ITEM_RED_SPHERE);
    VarSet(VAR_0x8006, 2);
    VarSet(VAR_0x8007, DECOR_FIRE_CUSHION);
    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreSphereTrade;);
    EXPECT_EQ(VarGet(VAR_RESULT), 0);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_RED_SPHERE), 8);
    EXPECT(CheckHasDecoration(DECOR_FIRE_CUSHION));

    // Red Tent por 10: no alcanza con 8
    VarSet(VAR_0x8006, 10);
    VarSet(VAR_0x8007, DECOR_RED_TENT);
    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreSphereTrade;);
    EXPECT_EQ(VarGet(VAR_RESULT), 1);
    EXPECT_EQ(CountTotalItemQuantityInBag(ITEM_RED_SPHERE), 8);
    EXPECT(!CheckHasDecoration(DECOR_RED_TENT));
}

TEST("fan-rom: 5 Esferas de cada color dan el Glitter Mat")
{
    FanRom_ResetState();
    AddBagItem(ITEM_RED_SPHERE, 5);
    AddBagItem(ITEM_BLUE_SPHERE, 5);
    AddBagItem(ITEM_GREEN_SPHERE, 5);
    AddBagItem(ITEM_YELLOW_SPHERE, 4); // falta una amarilla
    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreGlitterMat;);
    EXPECT_EQ(VarGet(VAR_RESULT), 1);
    EXPECT(!CheckHasDecoration(DECOR_GLITTER_MAT));

    AddBagItem(ITEM_YELLOW_SPHERE, 1);
    RUN_OVERWORLD_SCRIPT(call FanromTestCave_EventScript_CoreGlitterMat;);
    EXPECT_EQ(VarGet(VAR_RESULT), 0);
    EXPECT(CheckHasDecoration(DECOR_GLITTER_MAT));
    EXPECT(!CheckBagHasItem(ITEM_RED_SPHERE, 1));
    EXPECT(!CheckBagHasItem(ITEM_YELLOW_SPHERE, 1));
}
