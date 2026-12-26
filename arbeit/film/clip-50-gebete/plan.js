// node plan.js  -> plan.json (Zeiten fuer ton.py)
const fs=require('fs'),vm=require('vm'),c={module:{exports:{}},console};vm.createContext(c);const l=f=>fs.readFileSync(__dirname+'/'+f,'utf8');
vm.runInContext(l('zeit.js').replace('const TEXT','var TEXT').replace(/if\(typeof module[^\n]*/,'')+'\n'+l('zeiten.js').replace('const ZEITEN','var ZEITEN')+'\n'+l('film.js'),c);
fs.writeFileSync(__dirname+'/plan.json',JSON.stringify({...c.module.exports,T:c.TEXT.map(x=>[x.id,x.s,x.v||1])}));console.log('Laenge',c.module.exports.TOT);
