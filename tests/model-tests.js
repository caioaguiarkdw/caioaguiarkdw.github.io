"use strict";
function runModelTests() {
  const result = [], model = TariffSimulator, base = model.defaults;
  const check = (name, pass) => result.push({ name, pass: !!pass });
  const near = (a,b,tolerance=1e-7) => Math.abs(a-b)<tolerance;
  const run = x => model.calculate({ ...base, ...x });
  check('Copel: recarga',near(run({}).low,.60506));
  check('Copel: pico',near(run({}).peak,1.24628));
  check('Copel: economia anual',near(run({}).annual,1157.16608));
  check('Copel: retorno simples',near(run({}).payback,17.283603750293132));
  check('Recarga inclui perdas uma vez',near(run({}).recharge,8/.9));
  check('Capacidade útil limita entrega',run({capacity:3,demand:8}).delivered===3);
  check('Consumo limita entrega',run({capacity:8,demand:3}).delivered===3);
  check('Potência e janela limitam entrega',run({capacity:100,demand:100}).delivered===9);
  check('Consumo restante preservado',run({capacity:100,demand:100}).remaining===91);
  check('Saldo inclui investimento uma vez',near(run({}).lifetimeBalance,run({}).annual*15-20000));
  check('Retorno fora do horizonte não é recuperação dentro dele',run({}).payback>model.base.years&&run({}).lifetimeBalance<0);
  check('Sem diferença, perdas impedem retorno',run({gap:0}).payback===null&&run({gap:0}).annual<0);
  check('Sem capacidade não há retorno',run({capacity:0}).payback===null);
  check('Sem consumo não há retorno',run({demand:0}).payback===null);
  check('Recarga zero não gera percentual infinito',run({gap:2*model.base.midpoint}).percentage===null);
  check('Limite de retorno com média fixa',near(run({gap:2*model.base.midpoint}).payback,5.358623980811153));
  for(const years of [10,7]){
    const t=model.target(base,years),r=run({gap:t.gap});
    check(`Meta ${years}: viável`,t.feasible);
    check(`Meta ${years}: retorno`,near(r.payback,years));
    check(`Meta ${years}: muda os dois preços`,r.low<.60506&&r.peak>1.24628);
  }
  check('Meta de cinco anos não aceita tarifa negativa',!model.target(base,5).feasible);
  check('Investimento-limite para cinco anos',near(model.target(base,5).maxInvestment,18661.5072));
  check('Meta sem energia não é viável',!model.target({...base,capacity:0},7).feasible);
  check('Sem número infinito',!run({investment:Infinity}).valid);
  check('Sem NaN',!run({gap:NaN}).valid);
  check('Sem string numérica',!run({capacity:'8'}).valid);
  check('Sem capacidade negativa',!run({capacity:-1}).valid);
  check('Sem investimento zero',!run({investment:0}).valid);
  check('Sem diferença acima do limite físico de tarifa não negativa',!run({gap:2*model.base.midpoint+.01}).valid);
  const sweep=Array.from({length:201},(_,i)=>run({gap:2*model.base.midpoint*i/200}));
  check('201 cenários mantêm média fixa',sweep.every(r=>r.valid&&near((r.low+r.peak)/2,model.base.midpoint)));
  check('201 cenários não têm preço negativo',sweep.every(r=>r.low>=0&&r.peak>=0));
  check('Economia cresce com diferença',sweep.every((r,i)=>i===0||r.annual>=sweep[i-1].annual));
  return result;
}
