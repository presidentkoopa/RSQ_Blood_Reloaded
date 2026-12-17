# RSQ Blood Reloaded

VR weapons for ZBloody Hell (Blood on Doom) on QuestZDoom 17.3. Part of the RSQ UBQ series. It loads on top of
ZBloody Hell, the way Brutal Wolf VR loads on top of its parent, and needs it underneath.

Load order: `_Blood_0a_ZBloody_Hell.wad`, `_Blood_0b_ZBloody_Hell_v1915.pk3`, `_Blood_0c_ZBloody_Hell_Caleb.pk3`,
`_Blood_0d_ZBloody_Hell_Patch.pk3`, then `pk3/RSQ_Blood_Reloaded_0.1.pk3`, then any RSQ series mods. Ermac's VR weapons
pack is not needed: this set carries its own copies of his meshes.

## Gun Look

Gun Look, at the top of the options menu, switches every gun between its own model and a cube gun made from Blood's own
pickup voxels (Monolith's, as ZBloody Hell ships them), each voxel split 512 ways with its edges rounded and every colour
kept. Both looks are in the one pk3 and each reloads against its own measurements; a gun changes look when the off hand
is empty and it is not firing. `tools/cube_guns.py` makes the meshes (`meshes/cube/`), reading the voxels from the parent
pk3 (`BLOOD_PK3`); `python3 tools/build.py` builds the cube tree too and merges it in (`tools/lib/lookmerge.py`).

## The guns (0.1)

| Blood weapon | In VR | Reload | Alt |
| --- | --- | --- | --- |
| Sawed Off | Ermac's mesh | Break open, two shells from the off hand | Both barrels |
| Tommy Gun | Ermac's mesh, drum cut out as its own part | Drum magazine by hand, 50 rounds | The sweeping spray |
| Flare Gun | Ermac's mesh | None, as in Blood | Eight-flare starburst, 8 flares |
| Incinerator | Ermac's mesh | None, as in Blood | The napalm bomb, 12 cans |
| Tesla Cannon | Ermac's mesh | None, as in Blood | The charged ball after its wind-up, 35 charges |

Every shot, projectile, damage figure and fire sound is ZBloody Hell's own. Reload sounds come from RS Combat FX, since
Blood has none. Pitchfork, dynamite (all three kinds), spray can, Life Leech and voodoo doll stay ZBloody Hell's own
weapons for now. On the floor the guns show ZBloody Hell's own pickup voxels. Dual wield: pick up a second copy, then
Dual. Blood's Guns Akimbo twins become the same VR gun.

Rebuild: `python3 tools/build.py --pk3` (audits every sound and model file first). `tools/gunview.py` draws part maps
(`docs/part_maps.png`).
