# HANDOFF (2026-12-16)

0.1: five guns (Sawed Off, Tommy Gun, Flare Gun, Incinerator, Tesla Cannon) built from tools/lib/guns.py on the code of
RSQ Golden Souls Reloaded (prefix RSQBL). One rig run on doom2 + ZBloody Hell 0b/0c/0d + RSQ Grenade, god mode
(no RSQ Controls in rig runs: its first-start questions pause the game): loads with no script error; every gun fired
its own Blood sound and shot (ShotgunCasing, TommygunCasing, FlareFire, NapalmRocket2, TeslaProjectile); alts: sawed-off
last barrel, tommy spray (about 32 shots in 50 tics), eight FlareAlt2 once, one NapalmRocketAlt1, TESLWI wind-up then
one TeslaBallBig; reloads start (break open, drum out); kick on every gun; Dual: the off-hand sawed-off fired;
RSQ Grenade threw. Not shown: a whole hand reload to full, left hand.

New in the gun code for Blood: ALT_SPRAY, rAltCount ring shots, rAltOnce, rFloorSpr (the parent's pickup voxel on the
floor), mesh.py cut (loose pieces of a surface as parts: the tommy drum and cocking knob). Empty guns click once a pull.

Choices the owner may change: tommy drum 50 rounds; reload sounds from RS Combat FX (tools/lib/guns.py SOUNDS); real
lengths sawed-off 56, tommy 86, flare 25, incinerator 78, tesla 92 cm; Guns Akimbo twins map to the same VR gun.

Next: Pitchfork (VR contact melee), dynamite family (the series' throw), spray can, Life Leech, voodoo doll; a hand-
reload rig test; then Bloom, which reuses these guns.

Reload by hand (2026-12-16): the rig robot (RSQ_UBQSeries tools/wskit/rig/run_robot.py) reloads every
hand-reload gun from empty to full with the off hand, right- and left-handed, then fires. See that README for counts.

Dual-wield reloads (2026-12-16, rig gs_dualreload): the Reload button now answers QuestZDoom's three reload buttons
(BT_RELOAD, BT_MAINHANDRELOAD, BT_OFFHANDRELOAD) as WoS does. With a gun in each hand one press reloads both (AK47s 0 -> 30
each); the Flick Down gesture reloads only the gun that flicked (off-hand AK 0 -> 30, main left at 0).

Gun Look (2026-12-16, owner: cube models as a menu option, maximum detail): tools/cube_guns.py makes every gun of cubes from
Blood's own pickup voxels (ZBloody Hell's KVX, read from the pk3 at build time): each voxel split 512 ways with its outside
edges rounded, every colour kept. Faces: Tommy Gun 87943, Incinerator 36880, Tesla 23063, Sawed Off 21766, Flare Gun 16678.
build.py builds the cube tree and merges it in (tools/lib/lookmerge.py, sprites QZ + the gun's two letters); gun.zs CheckLook,
rsqbl_look. Rig robot, both hands: Sawed Off 0 -> 2 and Tommy Gun 0 -> 50 by hand in both looks (robot_bl_orig, robot_bl_cube).

Gun Look default is Cube (owner, 2026-12-16), Cube listed first in the menu. Next (owner): FX Lab: Guns looks on the cube guns (see Bloom HANDOFF).

Rig robot, cube look, both hands (2026-12-16, robot_*_c2): every hand reload passes, 29 of 30 test shots fired (the last, a Tommy
Gun loaded and chambered, never saw its trigger press: the rig's slow software GL; the test shot now holds 20 tics).

Actions and menus (2026-12-17): Auto Slide Release is off by default (series standard): after a dry reload the off hand pulls
the charging handle, slide or bolt; the rig robot racks every such gun in both hands and it chambers and fires. The Test and
Debug page now shows its tooltips (it lacked the tooltip menu class).
