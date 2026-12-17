// RSQ Blood Reloaded: the weapons whose own code is more than a gun's (tools/lib/guns.py base=...). Each port is of Blood's
// own code in ZBloody Hell (actors/Weapons/*.txt, acssrc/BloodyHell.acs), cited where it is used. No ACS: the scripts the
// parent runs are ported here.

// The Spray Can (actors/Weapons/SprayCan.txt Fire / BurnTarget): a stream of SprayCanFire, and after fifteen bursts a
// target in front of the nozzle within 280 units catches fire (BurnTarget runs BloodyHell.acs script 617 (14, 28, 5)).
class RSQBL_SprayBase : RSQBL_Gun abstract
{
	int burnCheck;		// the parent's BurnCheck count: one a burst
	override void AfterShot(Actor shooter)
	{
		burnCheck++;
		let pm = PlayerPawn(shooter);
		if (!pm || burnCheck < 15) return;
		// A_JumpIfCloser(280) / A_JumpIfTargetInLOS: what the nozzle points at, within 280 units (the VR aim)
		Vector3 dir = pm.OverrideAttackPosDir ? (bOffhandWeapon ? pm.OffhandDir(pm, pm.angle, pm.pitch) : pm.AttackDir(pm, pm.angle, pm.pitch)) : (cos(pm.pitch) * cos(pm.angle), cos(pm.pitch) * sin(pm.angle), -sin(pm.pitch));
		Vector3 from = pm.OverrideAttackPosDir ? (bOffhandWeapon ? pm.OffhandPos : pm.AttackPos) : pm.Pos + (0, 0, pm.player.viewheight);
		FLineTraceData d;
		double ang = atan2(dir.y, dir.x), pit = -atan2(dir.z, dir.xy.Length());
		pm.LineTrace(ang, 280, pit, TRF_THRUHITSCAN, from.z - pm.pos.z, data: d);
		let v = d.HitActor;
		if (!v || !v.bShootable || v == pm) return;
		burnCheck = 0;
		RSQBL_Burn.Start(v, 14, 28, 5);
	}
}

// BloodyHell.acs script 617 (DelayTime, Duration, DPS): after DelayTime tics (unless it has 20 health or less, or is a player
// holding the Pitchfork), every 9 tics, Duration + 1 times, a target with more than DPS + 1 health is set alight
// (YouAreOnFireSir) and takes DPS fire damage (Thing_Damage's 14, MOD_LAVA, is GZDoom's 'Fire'). No source, as the script.
class RSQBL_Burn : Thinker
{
	Actor victim;
	int wait, left, step, dps;
	static void Start(Actor v, int delay, int duration, int dps)
	{
		let b = new('RSQBL_Burn');
		b.victim = v; b.wait = delay; b.left = duration + 1; b.dps = dps;
	}
	override void Tick()
	{
		if (!victim || victim.health <= 0) { Destroy(); return; }
		if (wait > 0)
		{
			if (--wait > 0) return;
			if (victim.FindInventory('Pitchfork') || victim.health <= 20) { Destroy(); return; }
		}
		if (++step < 9) return;
		step = 0;
		if (victim.health >= dps + 2)
		{
			class<Actor> f = RSQBL_Util.ClsActor('YouAreOnFireSir');
			if (f) Actor.Spawn(f, victim.pos, ALLOW_REPLACE);
			victim.DamageMobj(null, null, dps, 'Fire');
		}
		if (--left <= 0) Destroy();
	}
}

// The Life Leech (actors/Weapons/LifeLeech.txt Fire): LifeLeechShot with its spread (the gun's missile path), its light and
// three twinkles each shot, and BloodyHell.acs script 603 for the cost: one Essence, or with none, 4 Spirit Armor if there
// is any and 2 health of yours either way ("In blood you lose hp with or without armor and staff hurts armor").
class RSQBL_LeechBase : RSQBL_Gun abstract
{
	override bool DirectReady() { return true; }	// it never runs dry: with no Essence it feeds on you
	override void DirectSpend()
	{
		if (!Owner) return;
		let ess = Owner.FindInventory('EssencePower');
		if (ess && ess.Amount >= 1) { ess.Amount--; return; }
		let sa = Owner.FindInventory('SpiritArmor');
		if (sa && sa.Amount > 0) sa.Amount = max(0, sa.Amount - 4);
		Owner.DamageMobj(null, null, 2, 'None');
	}
	override void AfterShot(Actor shooter)
	{
		class<Actor> lt = RSQBL_Util.ClsActor('LifeLeechLightSpawner2');
		class<Actor> tw = RSQBL_Util.ClsActor('LifeLeechTwinkle');
		if (lt) shooter.A_SpawnItemEx(lt, 0, 0, 0);
		if (tw) for (int i = 0; i < 3; i++) shooter.A_SpawnItemEx(tw, frandom(-3, 3), frandom(-5, 5), frandom(40, 50));
	}
}

// The Pitchfork (Blood's Pitchfork Fire): no ammunition; its stab is the gun's melee path with Blood's own four short
// A_FireBullets and A_Punch (guns.py). In VR the stab goes where the fork points.
class RSQBL_ForkBase : RSQBL_Gun abstract
{
	override bool DirectReady() { return true; }
	override void DirectSpend() {}
}
