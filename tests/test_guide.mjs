// Vérifie le HTML distribué, y compris le gestionnaire de téléchargement, sans réseau ni GPU.
import assert from "node:assert/strict";
import {readFileSync, readdirSync, existsSync} from "node:fs";
import vm from "node:vm";
const root = new URL("../",import.meta.url);
const read = path => readFileSync(new URL(path,root),"utf8");
const html = read("Guide.html");
const graphs = Object.fromEntries(readdirSync(new URL("workflows/",root))
    .filter(f=>f.endsWith(".json")).map(f=>[f.slice(0,2),JSON.parse(read("workflows/"+f))]));
const fields = Object.fromEntries(["preset","engine","source","notice","sourceRow","go"]
    .map(key=>[key,{value:"00",files:[],selectedOptions:[{textContent:"Exemple"}]}]));
let output, clicks=0;
const sandbox = {
    document:{getElementById:id=>fields[id],createElement:()=>({click(){clicks++;}})},
    Blob,URL:{createObjectURL(blob){output=blob;return "blob:exemple";}},setTimeout(){}
};
const script=html.split("<script>")[1].split("</script>")[0];
vm.runInNewContext(script+"\nglobalThis.test={presets,templates}",sandbox);
const {presets,templates}=JSON.parse(JSON.stringify(sandbox.test));
assert.equal(Object.keys(presets).length,6);
assert.equal(Object.keys(templates).length,8);
for(const [id,g] of [...Object.entries(presets),...Object.entries(templates)])assert.deepEqual(g,graphs[id]);
for(const [key,g] of Object.entries(graphs)){
    for(const n of g.nodes){
        for(const m of n.properties?.models??[]){
            assert.equal(m.name,n.widgets_values[0],key);
            assert.ok(m.url.endsWith("/"+m.name),key);
        }
    }
}
assert.equal(fields.sourceRow.hidden,true);
const blocks=g=>g.nodes.filter(n=>n.type.startsWith("AP"));
const locks=g=>g.nodes.find(n=>n.type==="APComposerV1").properties.atelier_cadenas??[];
for (const [key,source] of Object.entries(graphs)){
    if(key==="09")continue;
    for(const engine of Object.keys(templates)){
        for(const id of presets[key]?[key,"file"]:["file"]){
            fields.preset.value=id;
            fields.engine.value=engine;
            fields.source.files=[{text:async()=>JSON.stringify(source)}];
            fields.preset.onchange();
            assert.equal(fields.sourceRow.hidden,id!=="file");
            const before=clicks;
            await fields.go.onclick();
            assert.equal(clicks,before+1,fields.notice.textContent);
            const downloaded=JSON.parse(await output.text());
            assert.equal(blocks(downloaded).length,6);
            for(const n of blocks(source)){
                const to=blocks(downloaded).find(x=>x.type===n.type);
                assert.deepEqual(to.widgets_values,n.widgets_values,key+" → "+engine);
            }
            assert.deepEqual(locks(downloaded),locks(source));
            assert.deepEqual(downloaded.nodes.map(n=>n.type),templates[engine].nodes.map(n=>n.type));
            if(engine==="00") assert.ok(downloaded.nodes.every(n=>n.type.startsWith("AP")||["Note","PreviewAny"].includes(n.type)));
            if(["04","05","06"].includes(engine)) assert.match(fields.notice.textContent,/payante/);
        }
    }
}
const count=clicks;
fields.preset.value="file";
for(const bad of [[],[{text:async()=>"{}"}],[{text:async()=>"invalide"}]]){
    fields.source.files=bad;
    await fields.go.onclick();
    assert.equal(clicks,count);
    assert.match(fields.notice.textContent,/impossible/);
}
for(const file of ["README.md","docs/MODELES.md","docs/UTILISATION.md","Guide.html"]){
    const body=read(file).split("<script>")[0];
    for(const hit of body.matchAll(/(?:\]\(|(?:src|href)=")([^")\s]+)/g)){
        const path=hit[1];
        if(!path.startsWith("https:")&&!path.startsWith("#"))
            assert.ok(existsSync(new URL(path,new URL(file,root))),file+" → "+path);
    }
}
console.log("OK •",clicks,"exports simulés, cadenas et critères conservés, fichiers des modèles et liens internes vérifiés.");
