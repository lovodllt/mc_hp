"""Named gameplay checks, shared by the test launcher and package verifier."""
import re
CHECKS={
 'herbs':'STAND GROW PATCH SOUL HABITAT GATHER MOON GILLS THORNS SPREAD CLEAN CUT TRAP FREE_NET FIRE_TYPE CURSED SPOIL OUT BUFFS JUICE BITE LEASH',
 'brewing':'ROSTER TRADE DITTANY COLD HEAT_SOURCE BOIL ORDER NO_HAND STIR PAUSE DONE BOTTLE REMEDY DRINK',
 'drain':'WINDUP SIPHON NO_HEAL NO_REGEN SPLIT_HEAL SPLIT_MANA MANA_LOCK MELEE RELEASE',
 'bolt':'CLICK_WALL MINE_BAN FLYING_BOLT BOLT_HIT BOLT_LIMIT BOLT_GAP BOLT_BOUND',
 'combo':'ROLL BACK QUICK CD DISARMED SUMMONED',
 'effects':'FX_RECEIVED FX_LIGHT FX_FIRE FX_STAG FX_CURSE',
 'accio':'LAUNCH FLIGHT CATCH INTERCEPT SIZE BLOCKED BOUND_RETURN',
 'ranges':'LIMIT TOO_FAR COVER SELF SUMMON FIRE_SPAWN FIRE_LIMIT',
 'creative':'FREE REPEAT SURVIVAL',
 'loadout':'SLOTS DENY MIGRATE SWAP SEPARATE LUMOS',
 'creatures':'AI WALK WANDER HOSTILE',
 'fire':'FIRE_DIRECT',
 'lantern':'LANTERN',
 'wizard':'AIM DISARM_DAMAGE DISARM NO_REARM RECOVER',
 'gear':'EQUIPMENT PROPS RANDOM_HAND GUARD SECOND_HAND DROP DENIED KEPT RETURNED TWO_HAND_RECOVER PROP_OPTION',
 'impact':'WALL MISS_BODY BODY',
 'recovery':'WINDOW PATH RECOVER_BOOK VANILLA_GEAR',
}
def checks(key):
 if key in CHECKS:return CHECKS[key].split()
 if re.fullmatch(r'item:[a-z0-9_]+',key):return ['ITEM_'+key[5:]]
 raise ValueError('Unknown test '+key)
def verify_selected(names,report):
 if not names:raise ValueError('No test selected')
 lines=set(report.splitlines())
 for name in names:
  assert 'HP_ONLY '+name in lines,name
  for check in checks(name):assert 'HP_CHECK '+check+' true' in lines,check
 assert 'HP_FOCUS_COMPLETE' in lines
 assert not any(s.startswith('HP_CHECK ') and s.endswith(' false') for s in lines)
