'use strict';
function checkSize(label, measured, target, tolerance=.03) {
 if (![measured,target,tolerance].every(Number.isFinite) || target<=0 || measured<=0 || tolerance<0 || Math.abs(measured-target)>Math.max(.002,target*tolerance))
  throw Error(label+' measured '+measured+' m, expected '+target+' m');
}
function validateScale(d) {
 const a=d.standing_height,b=d.Bantay,y=d.yard,h=d.house,r=d.room;
 const requireSize=(ok,label)=>{if(!ok)throw Error('Check '+label)};
 requireSize(d.units==='metres','units');
 requireSize(Object.values(a).every(n=>n>0&&n+.12<h.door_height),'person and door clearance');
 requireSize(b.shoulder>0&&b.shoulder<b.crown&&b.crown<a.Lia&&a.Lia<a['Kuya Rod'],'standing heights');
 requireSize(y.gate_top>=2*b.crown&&y.post_height>y.gate_top&&y.gate_gap>0&&y.gate_gap<.06&&y.clear_width>=h.door_width,'gate');
 requireSize(h.sill+h.window_height<h.ceiling&&h.ceiling>h.door_height,'house');
 requireSize(r.bowl_height<b.shoulder*.3&&r.underbed_clearance<r.mattress_top&&r.table>r.seat,'room');
 requireSize(d.street.pole>d.street.min_wire,'wire');
}
if(typeof module!=='undefined'){
 module.exports={checkSize,validateScale};
 if(require.main===module){validateScale(require('./scale.json'));console.log('Scale relationships OK')}
}
