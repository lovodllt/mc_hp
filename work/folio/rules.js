// Scalar sweep along the knockback direction. Gaps are measured from the target's back face in blocks.
function resolveCast(cfg, hit, armed, gap, roll, chance) {
 const disarm=cfg.id==='disarm'
 const eligible=disarm&&hit&&armed
 const travel=!disarm&&hit?cfg.pushBlocks:0
 const obstacle=travel>0&&Number.isFinite(gap)&&gap>=0&&gap<=travel
 const distance=obstacle?gap:travel
 const collision=obstacle?cfg.pushTime*(1-Math.sqrt(1-gap/travel)):Infinity
 return {hit,armed,eligible,ejected:eligible&&roll<chance,distance,collision,obstacle}
}
function knockState(cfg,outcome,dt) {
 const u=Math.min(1,Math.max(0,dt/(cfg.pushTime||1)))
 const elapsed=dt-outcome.collision
 return {blocks:Math.min(outcome.distance,(cfg.pushBlocks||0)*u*(2-u)),elapsed,
   stunned:outcome.obstacle&&elapsed>=0&&elapsed<cfg.stunSeconds}
}
