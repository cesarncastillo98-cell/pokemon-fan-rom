FanromTestCave_MapScripts::
	.byte 0

FanromTestCave_EventScript_Wall1::
	lockall
	msgbox FanromTestCave_Text_Wall, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FanromTestCave_EventScript_WallEnd
	setflag FLAG_TEMP_11
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	special StartMining
	releaseall
	end

FanromTestCave_EventScript_Wall2::
	lockall
	msgbox FanromTestCave_Text_Wall, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FanromTestCave_EventScript_WallEnd
	setflag FLAG_TEMP_12
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	special StartMining
	releaseall
	end

FanromTestCave_EventScript_Wall3::
	lockall
	msgbox FanromTestCave_Text_Wall, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FanromTestCave_EventScript_WallEnd
	setflag FLAG_TEMP_13
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	special StartMining
	releaseall
	end

FanromTestCave_EventScript_WallEnd::
	releaseall
	end

FanromTestCave_EventScript_ShardCollector::
	lock
	faceplayer
	msgbox FanromTestCave_Text_ShardIntro, MSGBOX_DEFAULT
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, FanromTestCave_Text_OptRedShards, FanromTestCave_Text_OptBlueShards, FanromTestCave_Text_OptYellowShards, FanromTestCave_Text_OptGreenShards, FanromTestCave_Text_OptAllShards
	switch VAR_RESULT
	case 0, FanromTestCave_EventScript_ShardRed
	case 1, FanromTestCave_EventScript_ShardBlue
	case 2, FanromTestCave_EventScript_ShardYellow
	case 3, FanromTestCave_EventScript_ShardGreen
	case 4, FanromTestCave_EventScript_ShardTM
	goto FanromTestCave_EventScript_ShardBye

FanromTestCave_EventScript_ShardRed::
	setvar VAR_0x8005, ITEM_RED_SHARD
	setvar VAR_0x8006, ITEM_FIRE_STONE
	goto FanromTestCave_EventScript_ShardForStone

FanromTestCave_EventScript_ShardBlue::
	setvar VAR_0x8005, ITEM_BLUE_SHARD
	setvar VAR_0x8006, ITEM_WATER_STONE
	goto FanromTestCave_EventScript_ShardForStone

FanromTestCave_EventScript_ShardYellow::
	setvar VAR_0x8005, ITEM_YELLOW_SHARD
	setvar VAR_0x8006, ITEM_THUNDER_STONE
	goto FanromTestCave_EventScript_ShardForStone

FanromTestCave_EventScript_ShardGreen::
	setvar VAR_0x8005, ITEM_GREEN_SHARD
	setvar VAR_0x8006, ITEM_LEAF_STONE
	goto FanromTestCave_EventScript_ShardForStone

FanromTestCave_EventScript_ShardForStone::
	call FanromTestCave_EventScript_CoreShardForStone
	goto_if_eq VAR_RESULT, 1, FanromTestCave_EventScript_ShardNotEnough
	goto_if_eq VAR_RESULT, 2, FanromTestCave_EventScript_ShardBagFull
	goto FanromTestCave_EventScript_ShardReceived

FanromTestCave_EventScript_ShardTM::
	call FanromTestCave_EventScript_CoreShardTM
	goto_if_eq VAR_RESULT, 1, FanromTestCave_EventScript_ShardNotEnough
	goto_if_eq VAR_RESULT, 2, FanromTestCave_EventScript_ShardBagFull
	goto_if_eq VAR_RESULT, 3, FanromTestCave_EventScript_ShardNoMoreTMs
	goto FanromTestCave_EventScript_ShardReceived

@ ---- Lógica sin mensajes (se prueba en test/fanrom_scripts.c) ----
@ Entrada: VAR_0x8005 = Fragmento, VAR_0x8006 = piedra.
@ Salida VAR_RESULT: 0 = hecho, 1 = faltan Fragmentos, 2 = mochila llena.
FanromTestCave_EventScript_CoreShardForStone::
	checkitem VAR_0x8005, 3
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitemspace VAR_0x8006, 1
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet2
	removeitem VAR_0x8005, 3
	additem VAR_0x8006, 1
	setvar VAR_RESULT, 0
	return

@ Salida VAR_RESULT: 0 = hecho (VAR_0x8006 = MT entregada), 1 = faltan Fragmentos, 2 = mochila llena, 3 = ya no hay MTs.
FanromTestCave_EventScript_CoreShardTM::
	goto_if_unset FLAG_UNUSED_0x021, FanromTestCave_EventScript_CoreShardTM_Check
	goto_if_unset FLAG_UNUSED_0x022, FanromTestCave_EventScript_CoreShardTM_Check
	goto_if_unset FLAG_UNUSED_0x023, FanromTestCave_EventScript_CoreShardTM_Check
	setvar VAR_RESULT, 3
	return
FanromTestCave_EventScript_CoreShardTM_Check::
	checkitem ITEM_RED_SHARD, 1
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitem ITEM_BLUE_SHARD, 1
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitem ITEM_YELLOW_SHARD, 1
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitem ITEM_GREEN_SHARD, 1
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	setvar VAR_0x8006, ITEM_TM_EARTHQUAKE
	goto_if_set FLAG_UNUSED_0x022, FanromTestCave_EventScript_CoreShardTM_Give
	setvar VAR_0x8006, ITEM_TM_ROCK_SLIDE
	goto_if_set FLAG_UNUSED_0x021, FanromTestCave_EventScript_CoreShardTM_Give
	setvar VAR_0x8006, ITEM_TM_STEALTH_ROCK
FanromTestCave_EventScript_CoreShardTM_Give::
	checkitemspace VAR_0x8006, 1
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet2
	removeitem ITEM_RED_SHARD, 1
	removeitem ITEM_BLUE_SHARD, 1
	removeitem ITEM_YELLOW_SHARD, 1
	removeitem ITEM_GREEN_SHARD, 1
	additem VAR_0x8006, 1
	call_if_set FLAG_UNUSED_0x022, FanromTestCave_EventScript_CoreSetTM3
	call_if_set FLAG_UNUSED_0x021, FanromTestCave_EventScript_CoreSetTM2
	setflag FLAG_UNUSED_0x021
	setvar VAR_RESULT, 0
	return
FanromTestCave_EventScript_CoreSetTM3::
	setflag FLAG_UNUSED_0x023
	return
FanromTestCave_EventScript_CoreSetTM2::
	setflag FLAG_UNUSED_0x022
	return

FanromTestCave_EventScript_CoreRet1::
	setvar VAR_RESULT, 1
	return
FanromTestCave_EventScript_CoreRet2::
	setvar VAR_RESULT, 2
	return

FanromTestCave_EventScript_ShardReceived::
	bufferitemname STR_VAR_1, VAR_0x8006
	msgbox FanromTestCave_Text_ShardDeal, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message FanromTestCave_Text_ReceivedItem
	waitmessage
	waitfanfare
	goto FanromTestCave_EventScript_ShardBye

FanromTestCave_EventScript_ShardNoMoreTMs::
	msgbox FanromTestCave_Text_ShardNoMoreTMs, MSGBOX_DEFAULT
	goto FanromTestCave_EventScript_ShardBye

FanromTestCave_EventScript_ShardNotEnough::
	msgbox FanromTestCave_Text_ShardNotEnough, MSGBOX_DEFAULT
	goto FanromTestCave_EventScript_ShardBye
FanromTestCave_EventScript_ShardBagFull::
	msgbox FanromTestCave_Text_BagFull, MSGBOX_DEFAULT
FanromTestCave_EventScript_ShardBye::
	msgbox FanromTestCave_Text_ShardBye, MSGBOX_DEFAULT
	release
	end

FanromTestCave_EventScript_SphereTrader::
	lock
	faceplayer
	msgbox FanromTestCave_Text_SphereIntro, MSGBOX_DEFAULT
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, FanromTestCave_Text_OptRedSpheres, FanromTestCave_Text_OptBlueSpheres, FanromTestCave_Text_OptGreenSpheres, FanromTestCave_Text_OptYellowSpheres, FanromTestCave_Text_OptGlitterMat
	switch VAR_RESULT
	case 0, FanromTestCave_EventScript_SphereRed
	case 1, FanromTestCave_EventScript_SphereBlue
	case 2, FanromTestCave_EventScript_SphereGreen
	case 3, FanromTestCave_EventScript_SphereYellow
	case 4, FanromTestCave_EventScript_SphereGlitter
	goto FanromTestCave_EventScript_SphereBye

FanromTestCave_EventScript_SphereRed::
	setvar VAR_0x8005, ITEM_RED_SPHERE
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, FanromTestCave_Text_OfferRed0, FanromTestCave_Text_OfferRed1, FanromTestCave_Text_OfferRed2, FanromTestCave_Text_OfferRed3, FanromTestCave_Text_OfferRed4
	switch VAR_RESULT
	case 0, FanromTestCave_EventScript_OfferRed0
	case 1, FanromTestCave_EventScript_OfferRed1
	case 2, FanromTestCave_EventScript_OfferRed2
	case 3, FanromTestCave_EventScript_OfferRed3
	case 4, FanromTestCave_EventScript_OfferRed4
	goto FanromTestCave_EventScript_SphereBye

FanromTestCave_EventScript_OfferRed0::
	setvar VAR_0x8006, 2
	setvar VAR_0x8007, DECOR_FIRE_CUSHION
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferRed1::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_RED_BRICK
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferRed2::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_RED_BALLOON
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferRed3::
	setvar VAR_0x8006, 5
	setvar VAR_0x8007, DECOR_RED_POSTER
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferRed4::
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, DECOR_RED_TENT
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_SphereBlue::
	setvar VAR_0x8005, ITEM_BLUE_SPHERE
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, FanromTestCave_Text_OfferBlue0, FanromTestCave_Text_OfferBlue1, FanromTestCave_Text_OfferBlue2, FanromTestCave_Text_OfferBlue3, FanromTestCave_Text_OfferBlue4
	switch VAR_RESULT
	case 0, FanromTestCave_EventScript_OfferBlue0
	case 1, FanromTestCave_EventScript_OfferBlue1
	case 2, FanromTestCave_EventScript_OfferBlue2
	case 3, FanromTestCave_EventScript_OfferBlue3
	case 4, FanromTestCave_EventScript_OfferBlue4
	goto FanromTestCave_EventScript_SphereBye

FanromTestCave_EventScript_OfferBlue0::
	setvar VAR_0x8006, 2
	setvar VAR_0x8007, DECOR_WATER_CUSHION
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferBlue1::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_BLUE_BRICK
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferBlue2::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_BLUE_BALLOON
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferBlue3::
	setvar VAR_0x8006, 5
	setvar VAR_0x8007, DECOR_BLUE_POSTER
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferBlue4::
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, DECOR_BLUE_TENT
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_SphereGreen::
	setvar VAR_0x8005, ITEM_GREEN_SPHERE
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, FanromTestCave_Text_OfferGreen0, FanromTestCave_Text_OfferGreen1, FanromTestCave_Text_OfferGreen2, FanromTestCave_Text_OfferGreen3, FanromTestCave_Text_OfferGreen4
	switch VAR_RESULT
	case 0, FanromTestCave_EventScript_OfferGreen0
	case 1, FanromTestCave_EventScript_OfferGreen1
	case 2, FanromTestCave_EventScript_OfferGreen2
	case 3, FanromTestCave_EventScript_OfferGreen3
	case 4, FanromTestCave_EventScript_OfferGreen4
	goto FanromTestCave_EventScript_SphereBye

FanromTestCave_EventScript_OfferGreen0::
	setvar VAR_0x8006, 2
	setvar VAR_0x8007, DECOR_GRASS_CUSHION
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferGreen1::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_RED_PLANT
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferGreen2::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_TROPICAL_PLANT
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferGreen3::
	setvar VAR_0x8006, 5
	setvar VAR_0x8007, DECOR_GREEN_POSTER
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferGreen4::
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, DECOR_BIG_PLANT
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_SphereYellow::
	setvar VAR_0x8005, ITEM_YELLOW_SPHERE
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, FanromTestCave_Text_OfferYellow0, FanromTestCave_Text_OfferYellow1, FanromTestCave_Text_OfferYellow2, FanromTestCave_Text_OfferYellow3, FanromTestCave_Text_OfferYellow4
	switch VAR_RESULT
	case 0, FanromTestCave_EventScript_OfferYellow0
	case 1, FanromTestCave_EventScript_OfferYellow1
	case 2, FanromTestCave_EventScript_OfferYellow2
	case 3, FanromTestCave_EventScript_OfferYellow3
	case 4, FanromTestCave_EventScript_OfferYellow4
	goto FanromTestCave_EventScript_SphereBye

FanromTestCave_EventScript_OfferYellow0::
	setvar VAR_0x8006, 2
	setvar VAR_0x8007, DECOR_PIKA_CUSHION
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferYellow1::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_YELLOW_BRICK
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferYellow2::
	setvar VAR_0x8006, 3
	setvar VAR_0x8007, DECOR_YELLOW_BALLOON
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferYellow3::
	setvar VAR_0x8006, 5
	setvar VAR_0x8007, DECOR_THUNDER_MAT
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_OfferYellow4::
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, DECOR_PIKACHU_DOLL
	goto FanromTestCave_EventScript_SphereTrade

FanromTestCave_EventScript_SphereTrade::
	call FanromTestCave_EventScript_CoreSphereTrade
	goto FanromTestCave_EventScript_SphereResult

FanromTestCave_EventScript_SphereGlitter::
	call FanromTestCave_EventScript_CoreGlitterMat
FanromTestCave_EventScript_SphereResult::
	goto_if_eq VAR_RESULT, 1, FanromTestCave_EventScript_SphereNotEnough
	goto_if_eq VAR_RESULT, 2, FanromTestCave_EventScript_SphereNoSpace
	bufferdecorationname STR_VAR_1, VAR_0x8007
	msgbox FanromTestCave_Text_SphereDeal, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message FanromTestCave_Text_ReceivedDecor
	waitmessage
	waitfanfare
	goto FanromTestCave_EventScript_SphereBye

@ ---- Lógica sin mensajes (se prueba en test/fanrom_scripts.c) ----
@ Entrada: VAR_0x8005 = Esfera, VAR_0x8006 = costo, VAR_0x8007 = decoración.
@ Salida VAR_RESULT: 0 = hecho, 1 = faltan Esferas, 2 = sin espacio para decoraciones.
FanromTestCave_EventScript_CoreSphereTrade::
	checkitem VAR_0x8005, VAR_0x8006
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkdecorspace VAR_0x8007
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet2
	removeitem VAR_0x8005, VAR_0x8006
	adddecoration VAR_0x8007
	setvar VAR_RESULT, 0
	return

@ 5 Esferas de cada color -> Glitter Mat (VAR_0x8007). Misma salida que la anterior.
FanromTestCave_EventScript_CoreGlitterMat::
	setvar VAR_0x8007, DECOR_GLITTER_MAT
	checkitem ITEM_RED_SPHERE, 5
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitem ITEM_BLUE_SPHERE, 5
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitem ITEM_GREEN_SPHERE, 5
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkitem ITEM_YELLOW_SPHERE, 5
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet1
	checkdecorspace VAR_0x8007
	goto_if_eq VAR_RESULT, FALSE, FanromTestCave_EventScript_CoreRet2
	removeitem ITEM_RED_SPHERE, 5
	removeitem ITEM_BLUE_SPHERE, 5
	removeitem ITEM_GREEN_SPHERE, 5
	removeitem ITEM_YELLOW_SPHERE, 5
	adddecoration VAR_0x8007
	setvar VAR_RESULT, 0
	return

FanromTestCave_EventScript_SphereNotEnough::
	msgbox FanromTestCave_Text_SphereNotEnough, MSGBOX_DEFAULT
	goto FanromTestCave_EventScript_SphereBye
FanromTestCave_EventScript_SphereNoSpace::
	msgbox FanromTestCave_Text_DecorFull, MSGBOX_DEFAULT
FanromTestCave_EventScript_SphereBye::
	msgbox FanromTestCave_Text_SphereBye, MSGBOX_DEFAULT
	release
	end

FanromTestCave_Text_Wall:
	.string "Something is sparkling in the wall!\nWant to dig it out?$"

FanromTestCave_Text_ShardIntro:
	.string "I collect colored SHARDS.\pBring me 3 of one color and I'll\ngive you a matching stone.\pOne of each color gets you a TM!$"

FanromTestCave_Text_ShardDeal:
	.string "Deal! Here you go.$"

FanromTestCave_Text_ShardNotEnough:
	.string "You don't have enough SHARDS\nfor that.$"

FanromTestCave_Text_ShardNoMoreTMs:
	.string "I've already given you every TM\nI had. Thanks, though!$"

FanromTestCave_Text_ShardBye:
	.string "Come back with more SHARDS!$"

FanromTestCave_Text_BagFull:
	.string "Your BAG is full.$"

FanromTestCave_Text_SphereIntro:
	.string "Spheres! I trade SPHERES for\nSECRET BASE decorations.\pWhich color are you trading?$"

FanromTestCave_Text_SphereDeal:
	.string "Pleasure doing business!$"

FanromTestCave_Text_SphereNotEnough:
	.string "You don't have enough SPHERES\nfor that.$"

FanromTestCave_Text_DecorFull:
	.string "Your decoration storage is full.$"

FanromTestCave_Text_SphereBye:
	.string "Dig up more SPHERES and come back!$"

FanromTestCave_Text_ReceivedItem:
	.string "{PLAYER} received {STR_VAR_1}!$"

FanromTestCave_Text_ReceivedDecor:
	.string "{PLAYER} received {STR_VAR_1}!\nIt was sent to the PC.$"

FanromTestCave_Text_OptRedShards:
	.string "3 Red Shards$"

FanromTestCave_Text_OptBlueShards:
	.string "3 Blue Shards$"

FanromTestCave_Text_OptYellowShards:
	.string "3 Yellow Shards$"

FanromTestCave_Text_OptGreenShards:
	.string "3 Green Shards$"

FanromTestCave_Text_OptAllShards:
	.string "1 of each: TM$"

FanromTestCave_Text_OptRedSpheres:
	.string "Red Spheres$"

FanromTestCave_Text_OfferRed0:
	.string "Fire Cushion (2)$"

FanromTestCave_Text_OfferRed1:
	.string "Red Brick (3)$"

FanromTestCave_Text_OfferRed2:
	.string "Red Balloon (3)$"

FanromTestCave_Text_OfferRed3:
	.string "Red Poster (5)$"

FanromTestCave_Text_OfferRed4:
	.string "Red Tent (10)$"

FanromTestCave_Text_OptBlueSpheres:
	.string "Blue Spheres$"

FanromTestCave_Text_OfferBlue0:
	.string "Water Cushion (2)$"

FanromTestCave_Text_OfferBlue1:
	.string "Blue Brick (3)$"

FanromTestCave_Text_OfferBlue2:
	.string "Blue Balloon (3)$"

FanromTestCave_Text_OfferBlue3:
	.string "Blue Poster (5)$"

FanromTestCave_Text_OfferBlue4:
	.string "Blue Tent (10)$"

FanromTestCave_Text_OptGreenSpheres:
	.string "Green Spheres$"

FanromTestCave_Text_OfferGreen0:
	.string "Grass Cushion (2)$"

FanromTestCave_Text_OfferGreen1:
	.string "Red Plant (3)$"

FanromTestCave_Text_OfferGreen2:
	.string "Tropical Plant (3)$"

FanromTestCave_Text_OfferGreen3:
	.string "Green Poster (5)$"

FanromTestCave_Text_OfferGreen4:
	.string "Big Plant (10)$"

FanromTestCave_Text_OptYellowSpheres:
	.string "Yellow Spheres$"

FanromTestCave_Text_OfferYellow0:
	.string "Pika Cushion (2)$"

FanromTestCave_Text_OfferYellow1:
	.string "Yellow Brick (3)$"

FanromTestCave_Text_OfferYellow2:
	.string "Yellow Balloon (3)$"

FanromTestCave_Text_OfferYellow3:
	.string "Thunder Mat (5)$"

FanromTestCave_Text_OfferYellow4:
	.string "Pikachu Doll (10)$"

FanromTestCave_Text_OptGlitterMat:
	.string "Glitter Mat (5 each)$"
