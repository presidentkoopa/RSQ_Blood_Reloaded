# HANDOFF (2026-12-16)

## UNDONE (next session, 2026-12-17 05:00; owner's order: GNRC, WoS, then the rest)
- Today's code is built and audited but NOT loaded in the engine: gun.zs AltHas/AltSpend, Flare Gun break action (one
  flare; starburst = the loaded flare and 7 from the reserve), Incinerator fuel canister (50), Tesla Cannon coil-housing
  battery (100). Load check, then `python3 tools/build.py --pk3`, deliver.
- Engine launches need the owner's word each time (owner 2026-12-17: "code fixes only"; auto mode blocked a launch). Ask
  for one batched load check, then build the pk3 and deliver to C:\Users\Command\Desktop\WEAPONTEST.
- The rig robot does not know a tank with nothing to rack (A_NONE) or the battery going in downward. Teach it first.
- No reload by design (owner): Pitchfork (melee), Spray Can, Life Leech.

2026-12-17, the owner's charter (moving parts and a real hand reload on every gun with ammo; melee and the Spray Can
don't reload, owner): Flare Gun breaks open for one flare (barrel cut from the mesh; the flare is Bloom's
tools/make_flare_shell.py output; the starburst: the loaded flare and 7 from the reserve); Incinerator: its fuel canister
(50); Tesla Cannon: the coil housing on top is the battery (100). Alt costs paid from what is loaded (gun.zs AltHas /
AltSpend, shared with Golden Souls and Bloom). mesh.py merges a second MD3 (Bloom's). Built and audited; not yet loaded
in the engine.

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

Agent C pass (2026-12-17). Owner rule (VR_WEAPONSET_LESSONS.md section 0): parent's sounds and damage exact, the rest ours; choices noted here.
- Tommy Gun: open bolt (A_OPEN), as a real Thompson: cocked once, stays back between shots; after a dry reload the hand cocks it.
- Shared gun code (also GS and Bloom, identical): DirectReady / CustomAttack / DirectSpend / AfterShot hooks, missile random spread
  (rMisAngRnd, rMisPitRnd, rMisOfsRnd, rMisHgtRnd as the parent's A_FireCustomMissile), bursts (rBurst, rBurstRest), the fire sound
  every N shots (rSoundEvery) and cut on release (rStopOnRelease), a parent-exact melee path (up to four A_FireBullets + A_Punch),
  a shot counter for the rig. special.zs holds the weapons whose own code is more than a gun's.
- Spray Can (new): SprayCanFire every 3 tics, +-1 spread, Spray/ALT at the start and every 20 bursts, cut on release; the near burn
  is BloodyHell.acs script 617 ported (RSQBL_Burn: after 15 bursts a target within 280 units ahead burns 5 every 9 tics, 29 times,
  after 14 tics). Choice: held upright, the nozzle on top. Not ported: its alt (the lit can thrown, power held) - left for a
  later pass; the empty can is not taken away (the parent's Pitchfork did that through RemoveSpray).
- Life Leech (new): 10-tic wind-up with LLFire, LifeLeechShot every 5 tics, +-8 / +-4 spread, light and twinkles; cost is script 603
  ported (one Essence, or with none 4 Spirit Armor and 2 of your health). Choices: held like a wand, skull forward (aimed with the
  staff); dual off by default. Not ported: its alt (planted as a sentry: the parent keeps that in ACS globals) - later pass.
- Pitchfork (new): Blood's own stab (2-tic wind-up, four short bullets at its angles, damage and range, A_Punch, 12 tics). Choices:
  the trigger stabs where the fork points; the model is ours (no side view exists), from its first-person sprite's colours
  (tools/cube_guns.py pitchfork_model); dual off by default.
- Models for the three: Blood's own voxels (SPRY, LLSPA) in both looks, the Pitchfork ours.
- Left: Voodoo Doll, the dynamite family (TNT bundle, proximity, remote; they stand down for RSQ Grenade like the series' grenades),
  the Spray Can's and Life Leech's alt fires.

RSQ Wheel (owner, 2026-12-17: every weapon on the Wheel): each class names the parent's own pickup art as Inventory.Icon (our
weapons spawn on TNT1 and draw their model at run time, so the Wheel had no card art); the Pitchfork its first-person sprite.

Rig status (2026-12-17, owner: no more rig launches without his permission): c_blood (all reloads both hands, every weapon both
looks) and c_blood2 (Pitchfork 5 stabs / 70 tics, Life Leech 12-13 shots) pass; w_blood: Wheel 10 cards for 8 weapons. The
last build (Icon lines) was loaded by w_blood only.
