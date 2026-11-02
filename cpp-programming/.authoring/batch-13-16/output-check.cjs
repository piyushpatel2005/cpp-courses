const fs = require('fs');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const pending = [];
const assert = {equal(a,b,m) {if(a !== b) throw new Error(m ?? `Expected ${JSON.stringify(b)} but got ${JSON.stringify(a)}`);}};
new Function('OUTPUT','assert','test',input.tests)(input.output,assert,(name,fn)=>pending.push({name,fn}));
const results = pending.map(({name,fn})=>{try {fn();return {name,pass:true};} catch(e) {return {name,pass:false,error:e.message};}});
console.log(JSON.stringify(results));
