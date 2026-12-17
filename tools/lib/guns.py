"""guns.py: the set's one gun table. MESH: how each source mesh becomes gun-frame parts. GUN: what each gun is and does
(numbers are ZBloody Hell's own, actors/Weapons/*.txt of v1915)."""
import os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = os.path.join(REPO, 'meshes') + '/'

# src, frame: the MD3 and its frame. length_cm: the real length the mesh is scaled to (x extent of the surfaces not in
# not_length). grip: the controller's place in the normalised frame (cm: x from the rear end, y from the bore's middle,
# z from the lowest point). parts: part name -> source surface indices; what is left over is the body.
MESH = {
 'sawedoff': dict(src=M + 'shotgun/shotgun.md3', frame=3, length_cm=56.0, not_length=[2, 3], drop=[3], grip=(14.7, 0, 1.5),
                  parts={'barrels': [1], 'shell': [2]}),
 # the drum and the cocking knob are loose pieces inside surface 0 (mesh.py cut): new surfaces 10 and 11
 'tommygun': dict(src=M + 'tommygun/tommygun.md3', frame=3, length_cm=86.0, grip=(35.5, 0, 11.0),
                  cut={10: (0, (44.0, 51.5, -12, 12, -1, 23)), 11: (0, (31.5, 34.0, -1.5, 1.5, 25.5, 29))},
                  parts={'mag': [10], 'bolt': [11]}),
 'flaregun': dict(src=M + 'flaregun/flaregun.md3', frame=3, length_cm=25.0, grip=(5.7, 0, 3.3), cut={10: (0, (8.0, 25.5, -5, 5, 7.5, 15.5))},
                  merge={11: M + 'flaregun/flare.md3'}, not_length=[11], parts={'barrels': [10], 'flare': [11]}),	# the barrel tips down on its hinge; the flare: Bloom's tools/make_flare_shell.py (a 12-gauge flare shell)
 # weapons with no model of their own: their cube gun from Blood's voxel is the model in both looks (cube_parts.json grip)
 'pitchfork': dict(src=M + 'cube/pitchfork.md3', length_cm=110.0, cube_only=True, parts={}),
 'spraycan':  dict(src=M + 'cube/spraycan.md3', length_cm=6.5, cube_only=True, parts={}),
 'lifeleech': dict(src=M + 'cube/lifeleech.md3', length_cm=60.0, cube_only=True, parts={}),
 'napalm':   dict(src=M + 'napalm/napalm.md3', frame=3, length_cm=78.0, grip=(17.6, 0, 8.6), parts={'mag': [1]}),	# the fuel canister under it
 'tesla':    dict(src=M + 'teslagun/teslagun.md3', frame=4, length_cm=92.0, grip=(20.0, 0, 7.0), cut={10: (0, (35.0, 58.0, -8, 8, 15.0, 33.5))},
                  parts={'mag': [10]}),	# the coil housing on top lifts out: the battery
}

# which texture a surface wears when the MD3 does not say
SKIN = {'napalm': {None: 'napalm1.png'}, 'tesla': {None: 'tesla1.png'}}
BODY_SKIN = {}

# ---- what each gun is and does -------------------------------------------------------------------------------------
# parent: ZBloody Hell's class. slot / order: its Player.WeaponSlot and SelectionOrder. reserve / loaded: its ammo classes.
# fire: its A_FireBullets (spread x, spread y, pellets, damage) or its projectile. tics: its whole fire time.
# hold: the off hand's hold frame for the part it carries (lib/holds.py).  buzz: kick haptics (strength, tics, both hands).
G = {}
def gun(key, **k): k['key'] = key; G[key] = k

# The Pitchfork (Blood's Pitchfork Fire): no ammunition; a 2-tic wind-up, then Blood's own four short bullets and A_Punch (the
# gun's melee path: angles -4, 4, 10 at 8, 8, 5 damage within 60, and 12 at 4 x 4 within 64), then 12 tics. In VR the trigger
# stabs where the fork points (owner, 2026-12-17: the parent's damage and sounds, the rest ours). The model is ours.
gun('pitchfork', icon='PITCA0', cls='RSQBL_Pitchfork', parent='Pitchfork', spr='QBPF', tag='Pitchfork', slot=1, order=2400, flags='', base='RSQBL_ForkBase',
    msg='', obit='%o was poked by %k', puff='PitchforkPuff',
    reserve='None', loaded=None, cap=0, kind='direct', tics=12, auto=True,
    more={'rTics': '12', 'rAuto': 'true', 'rPreRefire': 'true', 'rPuff': "'PitchforkPuff'", 'rPreTics': '2', 'rMeleeShots': '4', 'rMeleePunch': 'true', 'rMeleeAng[0]': '-4', 'rMeleeAng[1]': '4', 'rMeleeAng[2]': '10', 'rMeleeAng[3]': '12',
          'rMeleeN[0]': '-1', 'rMeleeN[1]': '-1', 'rMeleeN[2]': '-1', 'rMeleeN[3]': '4', 'rMeleeDmg[0]': '8', 'rMeleeDmg[1]': '8', 'rMeleeDmg[2]': '5', 'rMeleeDmg[3]': '4',
          'rMeleeFlags[0]': 'FBF_EXPLICITANGLE | FBF_NORANDOM', 'rMeleeFlags[1]': 'FBF_EXPLICITANGLE | FBF_NORANDOM', 'rMeleeFlags[2]': 'FBF_EXPLICITANGLE | FBF_NORANDOM', 'rMeleeFlags[3]': '0',
          'rMeleeRange[0]': '60', 'rMeleeRange[1]': '60', 'rMeleeRange[2]': '60', 'rMeleeRange[3]': '64'},
    snd=dict(draw='rsqbl/draw'), kick=0.02, buzz=(0.5, 4, False), dual='Pitchfork', dual_default=False)
gun('sawedoff', floor='SOSP', cls='RSQBL_Sawedoff', parent='Sawedoff', spr='QBSO', tag='Sawed Off', slot=3, order=80, flags='',
    msg='You got the Sawed off!', obit="%o chewed on %k's Sawed off.", puff='ZBBulletPuff',
    reserve='Shell', loaded=None, cap=2, kind='break', per_load=0, hold='X', held='shell',
    bullets=('dsSAWFIR', 7.2, 6.4, 10, 5), tics=9, auto=False, casing=None, break_case='ShotgunCasing',
    alt=('ALT_BOTH', dict(rAltSpreadXY=7.2, rAltSpreadZ=6.4, rAltBullets=20, sFireBoth='"SAWNALT"')),
    snd=dict(open='rsqbl/breakopen', close='rsqbl/breakclose', load='rsqbl/shellin', eject='rsqbl/shellout', draw='rsqbl/draw'),
    kick=0.04, buzz=(0.8, 8, True), dual='Sawed Off', also=['DoubleSawedoff'])
# the Tommy Gun fires from an open bolt, as a real Thompson does (owner's list, 2026-12-16): cock it once, it stays back
gun('tommygun', floor='TOMP', cls='RSQBL_Tommygun', parent='Tommygun', spr='QBTG', tag='Tommy Gun', slot=4, order=200, flags='',
    msg='You got the Tommy Gun!', obit="%o sung %k's tommy tune", puff='ZBulletPuffT',
    reserve='Clip', loaded=None, cap=50, kind='mag', action='A_OPEN', hold='A', held='mag', bolt_travel=5.0, lock_back=False,
    bullets=('weapons/chngun', 4.0, 3.0, 1, 6), tics=3, auto=True, casing='TommygunCasing', case_flat='TommygunCasing', eject='right',
    alt=('ALT_SPRAY', dict(rAltSpreadXY=12.0, rAltSpreadZ=1.8, rAltBullets=1, rAltTics=2)),
    snd=dict(magout='rsqbl/magout', magin='rsqbl/magin', back='rsqbl/boltback', fwd='rsqbl/boltfwd', draw='rsqbl/draw'),
    kick=0.012, buzz=(0.4, 3, False), dual='Tommy Gun', also=['DoubleTommyGun'])
gun('flaregun', floor='FGRN', cls='RSQBL_FlareGun', parent='FlareGun', spr='QBFG', tag='Flare Gun', slot=2, order=80, flags='',
    msg='Picked up Flare Gun', obit="%o was cooked by %k's Flare Gun.",
    # breaks open for one flare by hand (a real flare pistol); the starburst: the loaded flare and 7 more from the reserve
    reserve='Flares', loaded=None, cap=1, kind='break', per_load=1, hold='X', held='flare', break_case=None,
    missile=('dsFLRFIR', 'FlareFire'), tics=18, auto=False,
    alt=('ALT_MISSILE', dict(rAltProjectile="'FlareAlt2'", rAltCost=8, rAltTics=23, rAltInTics=3, rAltCount=8, rAltRingYaw=8.0, rAltRingPitch=16.0,
                             rAltOnce='true', sAlt='"dsFLRFIR"')),
    snd=dict(open='rsqbl/breakopen', close='rsqbl/breakclose', load='rsqbl/shellin', eject='rsqbl/shellout', draw='rsqbl/draw'),
    kick=0.03, buzz=(0.6, 6, False), dual='Flare Gun', also=['DoubleFlareGun'])
# The Spray Can (actors/Weapons/SprayCan.txt): a SprayCanFire every 3 tics while held, the angle and side and height each
# +-1, Spray/ALT at the start and every 20 bursts, cut on release; the near burn (script 617) is special.zs RSQBL_SprayBase.
gun('spraycan', floor='SPRY', cls='RSQBL_SprayCan', parent='Spraycan', spr='QBSC', tag='Spray Can', slot=7, order=600, flags='', base='RSQBL_SprayBase',
    msg='Picked up an Aerosol Can', obit="%o was toasted by %k's Aerosol Can!",
    reserve='SprayCanister', loaded=None, cap=0, kind='direct', muzzle_top=True,
    missile=('Spray/ALT', 'SprayCanFire'), tics=3, auto=True,
    more=dict(rMisAngRnd='1.0', rMisOfsRnd='1.0', rMisHgtRnd='1.0', rSoundEvery='20', rStopOnRelease='true'),
    snd=dict(draw='rsqbl/draw'), kick=0.0, buzz=(0.2, 3, False), dual='Spray Can')
# The Life Leech (actors/Weapons/LifeLeech.txt): a 10-tic wind-up with LLFire, then a LifeLeechShot every 5 tics, +-8 degrees
# across and +-4 up and down; its cost (script 603), light and twinkles are special.zs RSQBL_LeechBase. Held like a wand,
# the skull forward.
gun('lifeleech', floor='LLSP', cls='RSQBL_LifeLeech', parent='LifeLeech', spr='QBLL', tag='Life Leech', slot=9, order=500, flags='', base='RSQBL_LeechBase',
    msg='Picked up the Life Leech', obit="%o had %p soul sucked dry by %k.",
    reserve='EssencePower', loaded=None, cap=0, kind='direct',
    missile=('', 'LifeLeechShot'), tics=5, auto=True,
    more=dict(rMisAngRnd='8.0', rMisPitRnd='4.0', rPreTics='10', sPre='"LLFire"', rPreRefire='true', rPreOnce='true'),
    snd=dict(draw='rsqbl/draw'), kick=0.01, buzz=(0.4, 4, False), dual='Life Leech', dual_default=False)
gun('napalm', floor='NLAG', cls='RSQBL_Napalm', parent='NapalmLauncher', spr='QBNL', tag='Incinerator', slot=5, order=900, flags='',
    msg='You got the Incinerator!', obit='%k Blew %o with napalm',
    # a 50-load fuel canister under it, swapped by hand (its alt takes 12 from it)
    reserve='GasolineCan', loaded=None, cap=50, kind='mag', action='A_NONE', hold='K', held='mag',
    missile=('dsnapalm', 'NapalmRocket2'), tics=17, auto=False,
    alt=('ALT_MISSILE', dict(rAltProjectile="'NapalmRocketAlt1'", rAltCost=12, rAltTics=21, rAltInTics=1, rAltOnce='true', sAlt='"dsnaplm2"')),
    snd=dict(magout='rsqbl/magout', magin='rsqbl/magin', draw='rsqbl/draw'), kick=0.05, buzz=(0.9, 10, True), dual='Incinerator', also=['DoubleNapalmLauncher'])
gun('tesla', floor='TSPI', cls='RSQBL_Tesla', parent='TeslaRifle', spr='QBTS', tag='Tesla Cannon', slot=8, order=75, flags='',
    msg='Picked up Tesla Cannon', obit='%o was overcharged by %k.',
    # a 100-charge battery, the coil housing on top, lifted out and set back by hand (its big ball takes 35 from it)
    reserve='TeslaCharge', loaded=None, cap=100, kind='mag', action='A_NONE', hold='G', held='mag',
    missile=('TESLFIR', 'TeslaProjectile'), tics=3, auto=True,
    alt=('ALT_MISSILE', dict(rAltProjectile="'TeslaBallBig'", rAltCost=35, rAltTics=16, rAltInTics=38, rAltOnce='true', sAlt='"TESLWIX"', sAltIn='"TESLWI"')),
    snd=dict(magout='rsqbl/celout', magin='rsqbl/celin', draw='rsqbl/draw'), kick=0.015, buzz=(0.45, 3, False), dual='Tesla Cannon', also=['DoubleTesla'])
ORDER = ['pitchfork', 'sawedoff', 'tommygun', 'flaregun', 'spraycan', 'napalm', 'tesla', 'lifeleech']

# the set's own sounds, where ZBloody Hell has none for the action: RS CombatFX (rs_combatfx/sounds/<file>)
SOUNDS = {
 'rsqbl/dry': 'shared/dry/DRYFIRE.wav',
 'rsqbl/magout': 'rifle/magout/LMGOUT.ogg',
 'rsqbl/magin': 'rifle/magin/LMGIN.ogg',
 'rsqbl/boltback': 'shared/cycle/RCOCK.ogg',
 'rsqbl/boltfwd': 'shared/cycle/RCOCK.ogg',
 'rsqbl/breakclose': 'breakaction/close/DSDBCLS.ogg',
 'rsqbl/shellin': 'breakaction/unsorted/SSGINS1.ogg',
 'rsqbl/shellout': 'breakaction/open/SSGOPEN2.ogg',
 'rsqbl/draw': 'shared/draw/WEAPDRAW.ogg',
 'rsqbl/breakopen': 'breakaction/open/SSGOPEN.ogg',
 'rsqbl/railon': 'pistol/magin/PSRLFIN.ogg',
 'rsqbl/pouch': 'pistol/pickup/PISTPKUP.wav',
 'rsqbl/magfloor': 'pistol/magdrop/DeagleMagToss.wav',
 'rsqbl/kick': 'melee/unsorted/SWING1.ogg',
 'rsqbl/kickhit': 'melee/unsorted/PUNCH.ogg',
 'rsqbl/celout': 'shared/magout/PCOUT.ogg',		# a battery out (the Tesla Cannon), as Bloom's
 'rsqbl/celin': 'shared/magin/PCIN.ogg',
}

def _cube_grip():
    import json
    try: info = json.load(open(M + 'cube/cube_parts.json'))
    except OSError: return
    for key, spec in MESH.items():
        if spec.get('cube_only') and key in info:
            L = spec['length_cm']; f = info[key]['grip_frac']; spec['grip'] = (f[0] * L, 0, f[1] * L)
_cube_grip()

def cube_mesh():
    """THE CUBE LOOK's meshes (tools/cube_guns.py): same gun, same length, its own parts and grip."""
    import json
    info = json.load(open(M + 'cube/cube_parts.json'))
    out = {}
    for key, spec in MESH.items():
        if key not in info: continue
        i = info[key]; t = i['parts']; L = spec['length_cm']
        c = dict(src=M + 'cube/%s.md3' % key, length_cm=L)
        c['grip'] = (i['grip_frac'][0] * L, 0, i['grip_frac'][1] * L)
        c['parts'] = {n: [t[n]] for n in {'sawedoff': ('barrels', 'shell'), 'tommygun': ('mag', 'bolt'), 'flaregun': ('barrels', 'flare'), 'napalm': ('mag',), 'tesla': ('mag',)}.get(key, ())}
        out[key] = c
    return out
