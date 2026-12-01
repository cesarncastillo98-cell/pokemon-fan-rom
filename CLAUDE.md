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
- Tamaño de ROM con todas las generaciones activas: 80.65 % de 32 MB (30-nov-2026).

## Ya disponible en la base (por activar o ajustar)
- Minijuego de excavación: `src/mining_minigame.c`, `include/config/mining_minigame.h`.
- Buscapelea: `I_VS_SEEKER_CHARGING` en `include/config/item.h` (ver `docs/tutorials/vs_seeker.md`).
- Día/noche: `OW_ENABLE_DNS`, `OW_TIME_OF_DAY_ENCOUNTERS` en `include/config/overworld.h`.
- Generaciones: `P_GEN_5_POKEMON` … `P_GEN_9_POKEMON` en `include/config/species_enabled.h`.
