const fs=require('fs'),vm=require('vm'),assert=require('assert')
const elements={}
const context=vm.createContext({document:{querySelector:k=>elements[k]??={}},assert})
vm.runInContext(fs.readFileSync('Infosight.html','utf8').split('<script>')[1].split('</script>')[0],context)
vm.runInContext(`
for(let i=0;i<4;i++)$('#x'+i).value=0
for(page=0;page<12;page++)for(j=0;j<20;j++){
 render()
 assert(!/NaN|undefined/.test($('#content').innerHTML))
}
assert($('#simulation').innerHTML.includes('36,254'))
$('#x0').value=5;simulate();assert($('#simulation').innerHTML.includes('45,187'))
for(let [q,v] of Object.entries({'net profit':'8,501','employee count':'3,28,594','top sector':'28%','utilization':'83.0%','revenue':'46,402','operating profit':'9,743','unknown':'Try'})){
 $('#q').value=q;ask();assert($('#answer').innerHTML.includes(v),$('#answer').innerHTML)
}
assert(annual()[4][1].includes('1,78,650'))
`,context)
console.log('240 views, simulator, annual totals and 7 questions passed')
