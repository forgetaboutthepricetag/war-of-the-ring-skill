const fs=require('fs');const f=process.argv[2];const h=fs.readFileSync(f,'utf8');
const js=h.split('<script>')[1].split('</script>')[0];
function el(){return {children:[],style:{},textContent:'',append(...x){this.children.push(...x)},replaceChildren(){this.children=[]}}}
const q=el(),b=el();global.document={getElementById:i=>i==='q'?q:b,createElement:()=>el()};
let sent=null;global.sendPrompt=t=>{sent=t};
eval(js);
const steps=process.argv.slice(3);
function click(l){const e=b.children.find(c=>c.children.includes(l));if(!e)throw 'nicht gefunden: '+l+' in '+q.textContent;e.onclick()}
console.log('Frage:',q.textContent);for(const s of steps){if(sent)break;click(s);if(!sent)console.log('Frage:',q.textContent)}
console.log('Gesendet:',sent);
