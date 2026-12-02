# Proyecto: pokemon-fan-rom

Fan ROM no comercial de Pokémon construida sobre **pokeemerald-expansion** (RHH), a su vez basada en la descompilación `pret/pokeemerald`. Objetivo: unir Kanto, Johto, Hoenn y Sinnoh con Pokémon de Gen I–IV.

- Lineamientos completos: `fanrom/LINEAMIENTOS.md`
- Plan por fases: `fanrom/PLAN.md`
- Idioma de trabajo con el autor (César): español.

## Reglas
- Nunca subir ROMs (`*.gba`, `*.nds`) ni assets extraídos de juegos comerciales. Se distribuye solo como parche.
- Preferir cambios de configuración (`include/config/*.h`) antes que modificar código del motor.
- Cada cambio debe compilar (`make -j$(nproc)`) antes de hacer commit; anotar el % de ROM usado cuando cambie.
- Para actualizar la base: `git remote add RHH https://github.com/rh-hideout/pokeemerald-expansion` y seguir `INSTALL.md` → "Updating pokeemerald-expansion".

## Registro de cambios del proyecto
- Shiny: `SHINY_ODDS 65` en `include/constants/pokemon.h` (≈1/1008).
- Buscapelea activado: `I_VS_SEEKER_CHARGING = FLAG_UNUSED_0x020`; se entrega provisionalmente al iniciar partida (`src/new_game.c`).
- Dinero por Pokémon salvaje derrotado: nivel × `FANROM_WILD_MONEY_PER_LEVEL` (`include/config/fanrom.h`); cambios en `src/battle_main.c` y `Cmd_getmoneyreward`.
- Reloj HH:MM al abrir el menú: `ShowClockWindow` en `src/start_menu.c`, toggle `FANROM_START_MENU_CLOCK`.
- Configuración propia del proyecto: `include/config/fanrom.h`.
- Generaciones 5–9 desactivadas en `include/config/species_enabled.h` (solo 493 especies).
- Evoluciones por intercambio: simples → `EVO_LEVEL 36`; con objeto → subir de nivel equipando el objeto (`EVO_LEVEL 0` + `IF_HOLD_ITEM`). Archivos `src/data/pokemon/species_info/gen_[1-4]_families.h`. Se conservan las alternativas `EVO_ITEM` de la base.
- Tamaño de ROM: 80.66 % con Gen 1–9 → **54.50 %** con Gen 1–4 (30-nov-2026).

- Excavación: martillo según diseño, sin repetidos, 24 objetos nuevos con gráficos propios, fósiles de Kanto/Hoenn tras la Pokédex Nacional. Generador: `fanrom/tools/gen_mining_sprites_gba.py` (estilo GBA, el vigente). Ver `fanrom/FASE2_EXCAVACION.md`.
- Esferas Roja/Azul/Verde/Amarilla: objetos nuevos `ITEM_*_SPHERE` (874–877), precio 0 (no se venden), solo para intercambios; salen como objetos comunes en la excavación. Gráficos: `fanrom/tools/gen_spheres.py`.

- MTs nuevas: Trampa Rocas (TM51) y Avalancha (TM52) en `include/constants/tms_hms.h`.
- Mapa de prueba `MAP_FANROM_TEST_CAVE` con paredes de excavación y NPCs de intercambio (`fanrom/tools/gen_test_cave.py`). Acceso: menú de depuración → warp.

## Pruebas
- Pruebas propias: `test/fanrom.c`, `test/fanrom_scripts.c` (lógica de los NPCs de intercambio: rutinas `Core*` sin mensajes) y `test/battle/fanrom_money.c`. 13 pruebas (1-dic-2026). Ejecutar `make check TESTS="fan-rom"`.
- Suite completa (30-nov-2026): 5662 PASS, 1 FAIL esperado (`test/save.c` "SaveBlock1 is backwards compatible": el tamaño del guardado cambia al desactivar generaciones; partidas de la base original no son compatibles).
- El entorno de pruebas reactiva todas las especies (`include/config/test.h`).
- Slowpoke: el orden de evoluciones se cambió para que Slowking (Roca del Rey) tenga prioridad sobre Slowbro.

## Ya disponible en la base (por activar o ajustar)
- Minijuego de excavación: `src/mining_minigame.c`, `include/config/mining_minigame.h`.
- Buscapelea: `I_VS_SEEKER_CHARGING` en `include/config/item.h` (ver `docs/tutorials/vs_seeker.md`).
- Día/noche: `OW_ENABLE_DNS`, `OW_TIME_OF_DAY_ENCOUNTERS` en `include/config/overworld.h`.
- Generaciones: `P_GEN_5_POKEMON` … `P_GEN_9_POKEMON` en `include/config/species_enabled.h`.
