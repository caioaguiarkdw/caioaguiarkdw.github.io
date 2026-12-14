/* Educational tariff arbitrage. Units are explicit; no equipment sizing. */
'use strict';
(() => {
  const base = Object.freeze({days:252, cyclesPerDay:1, years:15, efficiency:0.9, power:3, peakHours:3, midpoint:(0.60506+1.24628)/2});
  const defaults = Object.freeze({investment:20000, capacity:8, demand:8, gap:1.24628-0.60506});
  const limits = {investment:[100,1000000], capacity:[0,100], demand:[0,100], gap:[0,2*base.midpoint]};
  function calculate(p) {
    const errors=[];
    for(const [key,[min,max]] of Object.entries(limits)) if(typeof p[key]!=='number'||!Number.isFinite(p[key])||p[key]<min||p[key]>max+1e-10)errors.push(key);
    if(errors.length)return {valid:false,errors};
    const low=Math.max(0,base.midpoint-p.gap/2), peak=base.midpoint+p.gap/2;
    const delivered=Math.min(p.capacity,p.demand,base.power*base.peakHours);
    const recharge=delivered/base.efficiency, margin=peak-low/base.efficiency;
    const rechargeCost=recharge*low, avoided=delivered*peak, daily=avoided-rechargeCost, annual=daily*base.days;
    const payback=annual>0?p.investment/annual:null;
    const percentage=low>0?(peak/low-1)*100:null;
    const floor=delivered>0?p.investment/(delivered*base.days*2*base.midpoint):null;
    return {valid:true,low,peak,delivered,recharge,margin,rechargeCost,avoided,daily,annual,payback,percentage,floor,
      remaining:Math.max(0,p.demand-delivered),averageHousePower:p.demand/base.peakHours,
      lifetimeBalance:annual*base.years-p.investment};
  }
  function target(p,years){
    const r=calculate(p);
    if(!r.valid||r.delivered<=0||!Number.isFinite(years)||years<=0)return {feasible:false,reason:'no-energy'};
    const requiredMargin=p.investment/(r.delivered*base.days*years);
    const low=(2*base.midpoint-requiredMargin)/(1+1/base.efficiency),peak=2*base.midpoint-low;
    if(low < -1e-10)return {feasible:false,reason:'negative-recharge',maxInvestment:2*base.midpoint*r.delivered*base.days*years,floor:r.floor};
    return {feasible:true,low:Math.max(0,low),peak,gap:peak-Math.max(0,low),requiredMargin};
  }
  globalThis.TariffSimulator=Object.freeze({base,defaults,limits,calculate,target});
})();
