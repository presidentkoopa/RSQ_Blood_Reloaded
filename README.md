<h1 align="center"><img src="docs/img/title.gif" alt="Blood VR"></h1>

<p align="center"><b>ZBloody Hell in VR. Caleb's arsenal in your hands: break the Sawed Off, feed the Tommy Gun, burn them down.</b><br>
<sub>RSQ Blood Reloaded (RSQBL) · 0.1 · QuestZDoom 17.3</sub></p>

Project conceptualized, directed and coordinated by **PresidentKoopa**. All coding done by agentic **Claude**.

<p align="center"><img src="docs/img/armoury.png" alt="Every Blood VR weapon in its cube look, side and three-quarter" width="100%"></p>

<p align="center"><sub>Every weapon in its cube look (Gun Look's default), side and three-quarter, rendered from the pack's own
<code>meshes/cube</code> by <code>tools/readme_art/</code>. Not a game screenshot.</sub></p>

**[Install](#install)** · **[The guns](#the-guns)** · **[Reloading](#reloading)** · **[Gun Look](#gun-look)** ·
**[With the series](#with-the-series)** · **[Options](#options)** · **[Progress](#progress)** · **[Credits](#credits)**

| | |
|---|---|
| **Download** | [RSQ_Blood_Reloaded_0.1.pk3](https://github.com/presidentkoopa/RSQ_Blood_Reloaded/raw/main/pk3/RSQ_Blood_Reloaded_0.1.pk3) |
| **Plays on** | QuestZDoom 17.3. No engine changes, no ACS. |
| **Needs** | ZBloody Hell (Blood on Doom): its wad and three pk3s, loaded first. |
| **What it is** | A VR weapon pack for ZBloody Hell, built to the [RSQ UBQ Series](https://github.com/presidentkoopa/RSQ_UBQSeries) standard. |

<p align="center"><img src="docs/img/divider.png" alt=""></p>

- **Blood's own weapons, real in your hands.** Every shot, projectile, damage figure and fire sound is ZBloody Hell's.
- **Reload like you mean it.** The Sawed Off breaks open for two shells, the Tommy Gun takes its drum from your other
  hand and its bolt gets cocked.
- **Two looks, one switch.** Cube weapons made from Blood's own 3D pickup voxels (the default), or full 3D models. Both
  hands always match.
- **A weapon in each hand.** Pick up a second one and the Dual Wield key puts it in your off hand.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="install"></a><img src="docs/img/h2_install.gif" alt="Install">

```
_Blood_0a_ZBloody_Hell.wad  ->  _Blood_0b_ZBloody_Hell_v1915.pk3  ->  _Blood_0c_ZBloody_Hell_Caleb.pk3  ->  _Blood_0d_ZBloody_Hell_Patch.pk3  ->  RSQ_Blood_Reloaded_0.1.pk3  ->  RSQ series pk3s
```

- ZBloody Hell's weapons become the VR weapons by name, wherever they appear; its Guns Akimbo twins become the same VR gun.
- On the floor the weapons show ZBloody Hell's own pickup voxels.

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="the-guns"></a><img src="docs/img/h2_the-guns.gif" alt="The guns">

Numbers and behaviour from ZBloody Hell's own code (`tools/lib/guns.py` reads them into the build).

| Slot | Weapon | Fire | Second trigger | Holds | Reload by hand |
|---|---|---|---|---|---|
| 1 | **Pitchfork** | Blood's own stab where the fork points; hold to stab again | - | - | - |
| 2 | **Flare Gun** | a flare | **starburst**: eight flares at once, the loaded flare and 7 more | 1 | breaks open, one flare, flick it shut |
| 3 | **Sawed Off** | one barrel | **both barrels** | 2 | breaks open, a shell into each barrel, flick it shut |
| 4 | **Tommy Gun** | automatic, open bolt (a real Thompson's) | **the sweeping spray** | 50 | the drum, then cock the bolt if it ran dry |
| 5 | **Incinerator** | napalm | **the napalm bomb**, 12 from the canister | 50 | the fuel canister under it |
| 7 | **Spray Can** | the burning spray, while held | - | your cans | - |
| 8 | **Tesla Cannon** | tesla bolts | **the charged ball** after its wind-up, 35 from the battery | 100 | the coil housing on top lifts out: the battery |
| 9 | **Life Leech** | winds up, then streams; costs Essence, or Spirit Armor and your health | - | - | - |

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="reloading"></a><img src="docs/img/h2_reloading.gif" alt="Reloading">

- **By hand (VR Reloading on, the default).** Press Reload: the Tommy Gun's drum drops, or the Sawed Off breaks open.
  Pull your off trigger away from the gun to take a drum or shells, bring them to the gun, push them home. After a dry
  reload, take the Tommy Gun's bolt with your off hand and pull it back.
- **By button.** VR Reloading off, or a weapon in each hand: Reload does the whole reload. With two, one press reloads both.
- **By gesture.** Flick a gun down (or point it down and pull its trigger: Reload Gesture) and that gun reloads.

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="gun-look"></a><img src="docs/img/h2_gun-look.gif" alt="Gun Look">

**Gun Look**, at the top of the options, switches every weapon between **Cube** (the default) and **Original**, in both
hands at once. Each look reloads against its own measurements, and a weapon changes look once your off hand is empty and
it is not firing.

- **The cube weapons** are made from Blood's own pickup voxels (Monolith's, as ZBloody Hell ships them), so they have a
  real far side: each voxel split 512 ways with its edges rounded, every colour kept. The Tommy Gun is 87,943 faces.
- **The Pitchfork** has no voxel; its model is ours, from its first-person sprite.

`tools/cube_guns.py` makes the cube meshes (`meshes/cube/`), reading the voxels from ZBloody Hell's pk3 (`BLOOD_PK3`);
`python3 tools/build.py --pk3` builds both looks into the one pk3.

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="with-the-series"></a><img src="docs/img/h2_with-the-series.gif" alt="With the series">

- **RSQ Wheel**: every weapon has its card, from ZBloody Hell's own pickup art.
- **RSQ Grenade**: the quick grenade key throws RSQ Grenade's grenade when it is loaded.
- **The series' buttons**: kick, Dual Wield, Reload, the reload gesture.

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="options"></a><img src="docs/img/h2_options.gif" alt="Options">

Options > Blood VR Weapons. Every row has its tooltip in the menu.

<!-- GEN:options -->
**Blood VR Weapons**

| Option | Default | What it does |
|---|---|---|
| Gun Look | Cube | Shows your guns as their own models, or built from cubes like Blood's own voxels. |
| VR Hands | On | Shows your VR hands on the controllers. |
| Hand Skin Tone | As Drawn | Changes the color of your VR hands. |
| Off-Hand Ammo | On | Shows the loaded rounds of the gun in your off hand on the HUD. |
| **Reloading** | | |
| VR Reloading | On | Reload by hand: drop the magazine, take a new one and push it in. Off, the Reload button reloads the gun for you. |
| Reload Gesture | Flick Down | The move that reloads a gun by gesture: point it down and pull its trigger, or flick it down. |
| Magazine From | Anywhere | Where your off hand can take a fresh magazine: anywhere away from the gun, or low by your belt. |
| Rig Pouch Only | On | With the Tactical Rig loaded, every reload takes its ammo from the rig's pouch only. |
| Shells Per Insert | 4 | How many shells one push loads into the Over and Under. |
| Auto Slide Release | Off | A fresh magazine makes the gun ready to fire. Off, you pull the bolt yourself. |
| Dual Reload Gesture | On | With a gun in each hand, the reload gesture reloads the gun that makes it. |
| **Combat** | | |
| True Bullets | On | Your shots fly as real bullets with glowing trails. Off gives Blood's instant shots. |
| Ballistics | Max | Extra hit effects: chips, dust and sparks off what you hit. Stock is Blood's own. |
| VR Punching | On | A real punch with a free hand or the fists lands a hit. |
| **Weapons** | | |
| Alt-Fires | On | The second trigger fires both barrels, throws the spike bomb and switches the RailBow scope. |
| Recoil | On | Each gun kicks back in your hand when it fires. |
| Two-Hand Grip | QuestZDoom's own setting | Hold a gun with both hands to steady your aim. |
| **Casings** | | |
| Cases From The Port | On | Empty cases fly from each gun's ejection port. |

**Dual Wield**

| Option | Default | What it does |
|---|---|---|
| Dual Wield | On | The Dual button puts your gun's twin in your other hand. |
| Needs A Second Gun | On | You must pick up a second gun before you can carry a pair. |
| **Guns** | | |
| Pitchfork | Off | Lets you hold a Pitchfork in each hand. |
| Sawed Off | On | Lets you hold a Sawed Off in each hand. |
| Tommy Gun | On | Lets you hold a Tommy Gun in each hand. |
| Flare Gun | On | Lets you hold a Flare Gun in each hand. |
| Spray Can | On | Lets you hold a Spray Can in each hand. |
| Incinerator | On | Lets you hold an Incinerator in each hand. |
| Tesla Cannon | On | Lets you hold a Tesla Cannon in each hand. |
| Life Leech | Off | Lets you hold a Life Leech in each hand. |

**Test and Debug**

| Option | Default | What it does |
|---|---|---|
| **Reloading** | | |
| Point Down Angle | 85 (40 to 85) | How far below where you look a gun must point for Point Down, Shoot to reload instead of fire, in degrees. |
| Hip Pouch Depth | 0.35 (0.15 to 0.80) | How far below your eyes the low magazine spot sits, in meters. |
| **Bullets** | | |
| True Bullet Speed | 80.0 (20 to 400) | How fast your bullets fly. 80 is the standard. |
| **Debug** | | |
| Replace Weapons | On | Blood's weapons become the VR guns. Off keeps its own weapons. |
<!-- /GEN:options -->

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="progress"></a><img src="docs/img/h2_progress.gif" alt="Progress">

**About 80% of the pack's plan, 2026-12-17.**

| | |
|---|---|
| **Done** | Eight weapons with ZBloody Hell's own shots, damage and sounds; reloads by hand, by button and by gesture; the Tommy Gun's open bolt; dual wield; Gun Look; RSQ Wheel cards; tooltips on every option. |
| **Rig** | The rig's robot reloads the Sawed Off and Tommy Gun by hand in both hands and both looks; every weapon fires in both looks; the Pitchfork stabs and the Life Leech streams. |
| **Next** | The Voodoo Doll; the dynamite family (to stand down for RSQ Grenade); the Spray Can's lit-can throw and the Life Leech's sentry as second triggers. |

<p align="right"><a href="#install">top &uarr;</a></p>

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="credits"></a><img src="docs/img/h2_credits.gif" alt="Credits">

- **ZBloody Hell**: LordOZ_98, Pegg, Ivan, Joseph Otey and J.S Graham, Luigis and everyone in its CREDITS.txt. Blood's
  art and sounds are Monolith's. The pack ships none of ZBloody Hell's files and plays its sounds by name.
- **Meshes** (the Original look): iAmErmac's ZBloody Hell VR weapons pack.
- **Cube weapons**: Voxel CubeKit by TefMeister, with our voxel sampler.
- **Sounds** ZBloody Hell has none for (reloads, draw, dry fire): RS Combat FX.
- `CREDITS.txt` has the full list.
