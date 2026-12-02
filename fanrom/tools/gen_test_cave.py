"""Genera el mapa de prueba FanromTestCave: 3 paredes de excavación,
Coleccionista de Fragmentos y Comerciante de Esferas (ver fanrom/FASE2_EXCAVACION.md)."""
import json, sys
ROOT = sys.argv[1]
M = 'FanromTestCave'
P = f'{M}_EventScript'

walls = [(5, 3, 'FLAG_TEMP_11'), (8, 3, 'FLAG_TEMP_12'), (4, 5, 'FLAG_TEMP_13')]
objs = []
for i, (x, y, flag) in enumerate(walls, 1):
    objs.append({"graphics_id": "OBJ_EVENT_GFX_BREAKABLE_ROCK", "x": x, "y": y, "elevation": 3,
                 "movement_type": "MOVEMENT_TYPE_NONE", "movement_range_x": 0, "movement_range_y": 0,
                 "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                 "script": f"{P}_Wall{i}", "flag": flag})
objs.append({"graphics_id": "OBJ_EVENT_GFX_HIKER", "x": 9, "y": 7, "elevation": 3,
             "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
             "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
             "script": f"{P}_ShardCollector", "flag": "0"})
objs.append({"graphics_id": "OBJ_EVENT_GFX_EXPERT_F", "x": 6, "y": 9, "elevation": 3,
             "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
             "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
             "script": f"{P}_SphereTrader", "flag": "0"})

mapj = {
    "id": "MAP_FANROM_TEST_CAVE", "name": M, "layout": "LAYOUT_GRANITE_CAVE_STEVENS_ROOM",
    "music": "MUS_PETALBURG_WOODS", "region": "REGION_HOENN", "region_map_section": "MAPSEC_GRANITE_CAVE",
    "requires_flash": False, "weather": "WEATHER_NONE", "map_type": "MAP_TYPE_UNDERGROUND",
    "allow_cycling": True, "allow_escaping": True, "allow_running": True, "show_map_name": True,
    "battle_scene": "MAP_BATTLE_SCENE_NORMAL", "connections": None, "object_events": objs,
    "warp_events": [{"x": 7, "y": 3, "elevation": 3, "dest_map": "MAP_RUSTBORO_CITY", "dest_warp_id": "3"}],
    "coord_events": [], "bg_events": []}
json.dump(mapj, open(f'{ROOT}/data/maps/{M}/map.json', 'w'), indent=2)

S = []
w = S.append
w(f'{M}_MapScripts::\n\t.byte 0\n')
# ---- paredes ----
for i, (_, _, flag) in enumerate(walls, 1):
    w(f'''{P}_Wall{i}::
	lockall
	msgbox {M}_Text_Wall, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {P}_WallEnd
	setflag {flag}
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	special StartMining
	releaseall
	end
''')
w(f'''{P}_WallEnd::
	releaseall
	end
''')
# ---- Coleccionista de Fragmentos ----
stones = [('RED', 'Red', 'FIRE_STONE'), ('BLUE', 'Blue', 'WATER_STONE'),
          ('YELLOW', 'Yellow', 'THUNDER_STONE'), ('GREEN', 'Green', 'LEAF_STONE')]
w(f'''{P}_ShardCollector::
	lock
	faceplayer
	msgbox {M}_Text_ShardIntro, MSGBOX_DEFAULT
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, {", ".join(f"{M}_Text_Opt{c}Shards" for _, c, _ in stones)}, {M}_Text_OptAllShards
	switch VAR_RESULT
''' + ''.join(f'\tcase {i}, {P}_Shard{c}\n' for i, (_, c, _) in enumerate(stones)) + f'''	case 4, {P}_ShardTM
	goto {P}_ShardBye
''')
for C, c, stone in stones:
    w(f'''{P}_Shard{c}::
	setvar VAR_0x8005, ITEM_{C}_SHARD
	setvar VAR_0x8006, ITEM_{stone}
	goto {P}_ShardForStone
''')
w(f'''{P}_ShardForStone::
	checkitem VAR_0x8005, 3
	goto_if_eq VAR_RESULT, FALSE, {P}_ShardNotEnough
	checkitemspace VAR_0x8006, 1
	goto_if_eq VAR_RESULT, FALSE, {P}_ShardBagFull
	removeitem VAR_0x8005, 3
	msgbox {M}_Text_ShardDeal, MSGBOX_DEFAULT
	giveitem VAR_0x8006
	goto {P}_ShardBye

{P}_ShardTM::
	goto_if_unset FLAG_UNUSED_0x021, {P}_ShardTMCheck
	goto_if_unset FLAG_UNUSED_0x022, {P}_ShardTMCheck
	goto_if_unset FLAG_UNUSED_0x023, {P}_ShardTMCheck
	msgbox {M}_Text_ShardNoMoreTMs, MSGBOX_DEFAULT
	goto {P}_ShardBye

{P}_ShardTMCheck::
''' + ''.join(f'''	checkitem ITEM_{C}_SHARD, 1
	goto_if_eq VAR_RESULT, FALSE, {P}_ShardNotEnough
''' for C, _, _ in stones) + f'''	goto_if_unset FLAG_UNUSED_0x021, {P}_ShardTM1
	goto_if_unset FLAG_UNUSED_0x022, {P}_ShardTM2
	goto {P}_ShardTM3

{P}_ShardTM1::
	setvar VAR_0x8006, ITEM_TM_STEALTH_ROCK
	call {P}_ShardGiveTM
	goto_if_eq VAR_RESULT, FALSE, {P}_ShardBagFull
	setflag FLAG_UNUSED_0x021
	goto {P}_ShardBye
{P}_ShardTM2::
	setvar VAR_0x8006, ITEM_TM_ROCK_SLIDE
	call {P}_ShardGiveTM
	goto_if_eq VAR_RESULT, FALSE, {P}_ShardBagFull
	setflag FLAG_UNUSED_0x022
	goto {P}_ShardBye
{P}_ShardTM3::
	setvar VAR_0x8006, ITEM_TM_EARTHQUAKE
	call {P}_ShardGiveTM
	goto_if_eq VAR_RESULT, FALSE, {P}_ShardBagFull
	setflag FLAG_UNUSED_0x023
	goto {P}_ShardBye

@ Entrega la MT de VAR_0x8006 a cambio de 1 Fragmento de cada color. VAR_RESULT = FALSE si la mochila está llena.
{P}_ShardGiveTM::
	checkitemspace VAR_0x8006, 1
	goto_if_eq VAR_RESULT, FALSE, {P}_Return
''' + ''.join(f'\tremoveitem ITEM_{C}_SHARD, 1\n' for C, _, _ in stones) + f'''	msgbox {M}_Text_ShardDeal, MSGBOX_DEFAULT
	giveitem VAR_0x8006
	setvar VAR_RESULT, TRUE
{P}_Return::
	return

{P}_ShardNotEnough::
	msgbox {M}_Text_ShardNotEnough, MSGBOX_DEFAULT
	goto {P}_ShardBye
{P}_ShardBagFull::
	msgbox {M}_Text_BagFull, MSGBOX_DEFAULT
{P}_ShardBye::
	msgbox {M}_Text_ShardBye, MSGBOX_DEFAULT
	release
	end
''')
# ---- Comerciante de Esferas ----
offers = {
    'Red':    [('FIRE_CUSHION', 'Fire Cushion', 2), ('RED_BRICK', 'Red Brick', 3), ('RED_BALLOON', 'Red Balloon', 3), ('RED_POSTER', 'Red Poster', 5), ('RED_TENT', 'Red Tent', 10)],
    'Blue':   [('WATER_CUSHION', 'Water Cushion', 2), ('BLUE_BRICK', 'Blue Brick', 3), ('BLUE_BALLOON', 'Blue Balloon', 3), ('BLUE_POSTER', 'Blue Poster', 5), ('BLUE_TENT', 'Blue Tent', 10)],
    'Green':  [('GRASS_CUSHION', 'Grass Cushion', 2), ('RED_PLANT', 'Red Plant', 3), ('TROPICAL_PLANT', 'Tropical Plant', 3), ('GREEN_POSTER', 'Green Poster', 5), ('BIG_PLANT', 'Big Plant', 10)],
    'Yellow': [('PIKA_CUSHION', 'Pika Cushion', 2), ('YELLOW_BRICK', 'Yellow Brick', 3), ('YELLOW_BALLOON', 'Yellow Balloon', 3), ('THUNDER_MAT', 'Thunder Mat', 5), ('PIKACHU_DOLL', 'Pikachu Doll', 10)],
}
colors = list(offers)
w(f'''{P}_SphereTrader::
	lock
	faceplayer
	msgbox {M}_Text_SphereIntro, MSGBOX_DEFAULT
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, {", ".join(f"{M}_Text_Opt{c}Spheres" for c in colors)}, {M}_Text_OptGlitterMat
	switch VAR_RESULT
''' + ''.join(f'\tcase {i}, {P}_Sphere{c}\n' for i, c in enumerate(colors)) + f'''	case 4, {P}_SphereGlitter
	goto {P}_SphereBye
''')
for c in colors:
    w(f'''{P}_Sphere{c}::
	setvar VAR_0x8005, ITEM_{c.upper()}_SPHERE
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, {", ".join(f"{M}_Text_Offer{c}{j}" for j in range(5))}
	switch VAR_RESULT
''' + ''.join(f'\tcase {j}, {P}_Offer{c}{j}\n' for j in range(5)) + f'\tgoto {P}_SphereBye\n')
    for j, (dec, _, cost) in enumerate(offers[c]):
        w(f'''{P}_Offer{c}{j}::
	setvar VAR_0x8006, {cost}
	setvar VAR_0x8007, DECOR_{dec}
	goto {P}_SphereTrade
''')
w(f'''{P}_SphereTrade::
	checkitem VAR_0x8005, VAR_0x8006
	goto_if_eq VAR_RESULT, FALSE, {P}_SphereNotEnough
	checkdecorspace VAR_0x8007
	goto_if_eq VAR_RESULT, FALSE, {P}_SphereNoSpace
	removeitem VAR_0x8005, VAR_0x8006
	msgbox {M}_Text_SphereDeal, MSGBOX_DEFAULT
	givedecoration VAR_0x8007
	goto {P}_SphereBye

{P}_SphereGlitter::
''' + ''.join(f'''	checkitem ITEM_{c.upper()}_SPHERE, 5
	goto_if_eq VAR_RESULT, FALSE, {P}_SphereNotEnough
''' for c in colors) + f'''	setvar VAR_0x8007, DECOR_GLITTER_MAT
	checkdecorspace VAR_0x8007
	goto_if_eq VAR_RESULT, FALSE, {P}_SphereNoSpace
''' + ''.join(f'\tremoveitem ITEM_{c.upper()}_SPHERE, 5\n' for c in colors) + f'''	msgbox {M}_Text_SphereDeal, MSGBOX_DEFAULT
	givedecoration VAR_0x8007
	goto {P}_SphereBye

{P}_SphereNotEnough::
	msgbox {M}_Text_SphereNotEnough, MSGBOX_DEFAULT
	goto {P}_SphereBye
{P}_SphereNoSpace::
	msgbox {M}_Text_DecorFull, MSGBOX_DEFAULT
{P}_SphereBye::
	msgbox {M}_Text_SphereBye, MSGBOX_DEFAULT
	release
	end
''')
# ---- textos (inglés, como el resto del juego base) ----
T = {
    'Wall': "Something is sparkling in the wall!\\nWant to dig it out?",
    'ShardIntro': "I collect colored SHARDS.\\pBring me 3 of one color and I'll\\ngive you a matching stone.\\pOne of each color gets you a TM!",
    'ShardDeal': "Deal! Here you go.",
    'ShardNotEnough': "You don't have enough SHARDS\\nfor that.",
    'ShardNoMoreTMs': "I've already given you every TM\\nI had. Thanks, though!",
    'ShardBye': "Come back with more SHARDS!",
    'BagFull': "Your BAG is full.",
    'SphereIntro': "Spheres! I trade SPHERES for\\nSECRET BASE decorations.\\pWhich color are you trading?",
    'SphereDeal': "Pleasure doing business!",
    'SphereNotEnough': "You don't have enough SPHERES\\nfor that.",
    'DecorFull': "Your decoration storage is full.",
    'SphereBye': "Dig up more SPHERES and come back!",
}
for k, v in T.items():
    w(f'{M}_Text_{k}:\n\t.string "{v}$"\n')
for _, c, stone in stones:
    w(f'{M}_Text_Opt{c}Shards:\n\t.string "3 {c} Shards$"\n')
w(f'{M}_Text_OptAllShards:\n\t.string "1 of each: TM$"\n')
for c in colors:
    w(f'{M}_Text_Opt{c}Spheres:\n\t.string "{c} Spheres$"\n')
    for j, (_, name, cost) in enumerate(offers[c]):
        w(f'{M}_Text_Offer{c}{j}:\n\t.string "{name} ({cost})$"\n')
w(f'{M}_Text_OptGlitterMat:\n\t.string "Glitter Mat (5 each)$"\n')
open(f'{ROOT}/data/maps/{M}/scripts.inc', 'w').write('\n'.join(S))
print('ok')
