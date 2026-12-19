// Exécuter avec Node.js et Python depuis la racine du projet.
import { readFileSync, readdirSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { strict as assert } from "node:assert";
import vm from "node:vm";
const root = fileURLToPath(new URL("../", import.meta.url));
const source = readFileSync(root+"js/atelier.js", "utf8");
const schema = JSON.parse(execFileSync(process.env.PYTHON || "python",["-B","-X","utf8","-c",`
import importlib.util,sys,json
s=importlib.util.spec_from_file_location("aptest","__init__.py")
m=importlib.util.module_from_spec(s)
sys.modules["aptest"]=m
s.loader.exec_module(m)
print(json.dumps({t:n.INPUT_TYPES() for t,n in m.NODE_CLASS_MAPPINGS.items()}))
`], {cwd:root,encoding:"utf8"}));
let hooks, changes=0;
const notices=[];
const app={registerExtension:h=>hooks=h,canvas:{},extensionManager:{toast:{add:n=>notices.push(n)}}};
// Les tests ouvrent le même panneau que ComfyUI sans charger de moteur d’image.
class Element {
    constructor(tag) { this.tag=tag; this.children=[]; this.events={}; }
    append(child){this.children.push(child);child.parent=this;}
    setAttribute(key,value){this[key]=value;}
    addEventListener(event,handler){this.events[event]=handler;}
    showModal(){this.open=true;}
    close(){this.open=false;this.events.close();}
    remove(){this.parent.children=this.parent.children.filter(n=>n!==this);}
    all(){return [this,...this.children.flatMap(el=>el.all())];}
    click(){assert.ok(!this.disabled);this.events.click();}
}
const document={body:new Element("body"),createElement:tag=>new Element(tag)};
const onScreen = label => {
    const b=document.body.all().find(el=>el.tag==="button" && (el.textContent===label || el.title?.startsWith(label+" · ")));
    assert.ok(b,label);
    return b;
};
vm.runInNewContext(source.replace(/^import .*$/m,""),{app,document});
for(const [name,input] of Object.entries(schema)) hooks.beforeRegisterNodeDef(null,{name,input});
let cases=0;
for (const file of readdirSync(root+"workflows").filter(f=>f.endsWith(".json"))){
    const g=JSON.parse(readFileSync(root+"workflows/"+file,"utf8"));
    const nodes=new Map(g.nodes.map(n=>[n.id,n]));
    for (const n of g.nodes) {
        n.graph={beforeChange(){changes++},afterChange(){changes--}};
        n.getInputNode=i=>nodes.get(g.links.find(e=>e[0]===n.inputs[i].link)?.[1]);
        n.widgets=[];
        if(schema[n.type]){
            const initial=[...n.widgets_values];
            for(const [name,[type]] of Object.entries(schema[n.type].required)){
                if(String(type).startsWith("AP_")) continue;
                n.widgets.push({name,value:initial.shift(),type:Array.isArray(type)?"combo":type});
            }
            if(n.type==="APComposerV1") n.widgets.push({name:"control_after_generate",value:"randomize"});
        }
        n.addWidget=(type,name,value,callback,options)=>{
            const w={type,name,value,callback,options};
            n.widgets.push(w);
            return w;
        };
        hooks.nodeCreated(n);
        hooks.loadedGraphNode(n);
    }
    const c=g.nodes.find(n=>n.type==="APComposerV1");
    if(!c) continue;
    const [locks,...buttons]=c.widgets.filter(w=>w.type==="button");
    assert.equal(buttons.length,3);
    assert.ok([locks,...buttons].every(b=>b.options.serialize===false && b.serialize===false));
    const widgets=g.nodes.flatMap(n=>n.widgets).filter(w=>w.type!=="button");
    const get=()=>Object.fromEntries(widgets.map(w=>[w.name,w.value]));
    const original=get();
    const saved=JSON.stringify(g.nodes.filter(n=>!schema[n.type]));
    if(file.startsWith("13_") || file.startsWith("17_")){
        locks.callback();
        assert.equal(onScreen("Type")["aria-pressed"],"true");
        assert.equal(onScreen("Genre")["aria-pressed"],"true");
        onScreen("Valider et tirer au hasard").click();
        assert.equal(get().type,"Humain");
        assert.equal(get().genre,"Femme");
        for (const key of c.properties.atelier_cadenas) assert.equal(get()[key],original[key]);
        buttons[2].callback();
        assert.deepEqual(get(),original);
        locks.callback();
        onScreen("Tout déverrouiller").click();
        onScreen("Valider").click();
        notices.length=0;
    }
    buttons[0].callback();
    for(const w of widgets) {
        if(w.name==="format local")assert.equal(w.value,original[w.name]);
        else if(w.name==="control_after_generate")assert.equal(w.value,"fixed");
        else assert.equal(w.value,w.type==="combo"?"— Libre —":w.type==="STRING"?"":0);
    }
    buttons[2].callback();
    assert.deepEqual(get(),original);
    for(let i=0;i<30;i++){
        buttons[1].callback();
        const draw=get();
        assert.ok(draw.âge>=18 && draw.âge<=80);
        assert.ok(draw.tirage>0);
        assert.equal(draw["format local"],original["format local"]);
        assert.ok(!Object.values(draw).includes("Au hasard")&&!Object.values(draw).includes("— Libre —"));
        for(const w of widgets.filter(w=>w.type==="STRING"))assert.equal(w.value,"");
        buttons[2].callback();
        assert.deepEqual(get(),original);
    }
    assert.equal(changes,0);
    assert.equal(notices.length,0);
    const set=(name,value)=>{widgets.find(w=>w.name===name).value=value;};
    set("type","Humain");set("genre","Femme");set("personnage","Jenny");set("âge",35);
    set("cornes","Bélier");set("ailes","Cristal");
    const start=get();
    locks.callback();
    assert.equal(document.body.all().filter(e=>e.className==="field").length,56);
    onScreen("Garder type et genre").click();
    onScreen("Personnage").click();
    onScreen("Âge").click();
    onScreen("Valider et tirer au hasard").click();
    assert.equal(document.body.children.length,0);
    c.properties=JSON.parse(JSON.stringify(c.properties));
    assert.deepEqual(c.properties.atelier_cadenas,["type","âge","genre","personnage"]);
    const variations=new Set();
    for(let i=0;i<30;i++) {
        const draw=get();
        for(const key of ["type","genre","âge","personnage","format local"])assert.equal(draw[key],start[key]);
        assert.equal(draw.cornes,"Sans cornes");
        assert.equal(draw.ailes,"Sans ailes");
        assert.equal(draw.surface,"Peau humaine");
        assert.equal(draw.pilosité,"Sans barbe");
        variations.add(draw.style);
        buttons[1].callback();
    }
    assert.ok(variations.size>1);
    locks.callback();
    assert.equal(onScreen("Type")["aria-pressed"],"true");
    onScreen("Tout déverrouiller").click();
    onScreen("Annuler").click();
    const beforeReset=get();
    buttons[0].callback();
    assert.equal(get().genre,"Femme");
    assert.equal(get().âge,35);
    assert.equal(get().personnage,"Jenny");
    assert.equal(get().style,"— Libre —");
    buttons[2].callback();
    assert.deepEqual(get(),beforeReset);
    locks.callback();
    onScreen("Tout verrouiller").click();
    onScreen("Valider et tirer au hasard").click();
    assert.deepEqual(get(),beforeReset);
    assert.equal(c.properties.atelier_cadenas.length,56);
    locks.callback();
    onScreen("Déverrouiller le bloc").click();
    onScreen("Valider").click();
    assert.equal(c.properties.atelier_cadenas.length,49);
    locks.callback();
    onScreen("Tout déverrouiller").click();
    onScreen("Valider").click();
    assert.equal(c.properties.atelier_cadenas,undefined);
    set("âge",14); set("type","Humain");set("ailes","Plumes");set("yeux","Au hasard");
    locks.callback();
    for(const field of ["Type","Âge","Ailes","Yeux"])onScreen(field).click();
    onScreen("Valider").click();
    const seed=get().tirage;
    for(let i=0;i<10;i++) {
        buttons[1].callback();
        assert.ok(!get().style.startsWith("Pin-Up"));
        assert.equal(get().tirage,seed);
        assert.equal(get().ailes,"Plumes");
        assert.equal(get().yeux,"Au hasard");
    }
    set("style","Aquarelle");
    locks.callback();
    onScreen("Style").click();
    onScreen("Valider").click();
    buttons[2].callback();
    assert.equal(get().style,"Aquarelle");
    assert.equal(changes,0);
    notices.length=0;
    for(const [name,value] of Object.entries(original)) set(name,value);
    c.inputs[0].link=null;
    buttons[0].callback();
    assert.equal(notices.length,1);
    notices.length=0;
    assert.deepEqual(get(),original);
    assert.equal(JSON.stringify(g.nodes.filter(n=>!schema[n.type])),saved);
    cases++;
}
assert.equal(cases,17);
console.log("OK •",cases,"workflows,",30*cases,"tirages complets et autant de variantes avec cadenas.");

const formats=schema.APSceneV1.required["format local"][0];
const combo=(name,value,values)=>({name,value,options:{values}});
const format=combo("format local",formats[0],formats);
const bySize=(w,h)=>formats.find(x=>x.endsWith(w+" × "+h));
const scene={type:"APSceneV1",widgets:[format],graph:{beforeChange(){changes++},afterChange(){changes--}},
    addWidget(type,name,value,callback,options){
        const button={type,name,value,callback,options};
        this.widgets.push(button);
        return button;
    }
};
hooks.nodeCreated(scene);
hooks.loadedGraphNode(scene);
assert.equal(scene.widgets.length,2);
assert.equal(scene.widgets[1].serialize,false);
const apply=scene.widgets[1].callback;
let targets=[];
const composer={type:"APComposerV1",getOutputNodes:()=>targets};
scene.getOutputNodes=()=>[composer];
const ratios="1:1 2:3 3:2 3:4 4:3 4:5 5:4 9:16 16:9 21:9 1:4 4:1 1:8 8:1".split(" ");
const nano={type:"GeminiNanoBanana3", widgets:[combo("resolution","2K"),combo("resolution.aspect_ratio","auto",ratios)]};
targets=[nano];
for(const r of ratios){
    format.value=formats.find(x=>x.includes(" "+r+" ·"));
    assert.ok(format.value);
    apply();
    assert.equal(nano.widgets[1].value,r);
    assert.equal(nano.widgets[0].value,"2K");
}
format.value=bySize(576,1728);
apply();
assert.equal(nano.widgets[1].value,"8:1");
const sizes="1024x1024 1024x1536 1536x1024 2048x2048 2048x1152 1152x2048 3840x2160 2160x3840 Custom".split(" ");
const gpt={type:"OpenAIGPTImageNodeV2",widgets:[combo("model.size","auto",sizes),combo("model.custom_width",1024),combo("model.custom_height",1024)]};
targets=[gpt];
for(const size of sizes.slice(0,-1)){
    format.value=bySize(...size.split("x"));
    apply();
    assert.equal(gpt.widgets[0].value,size);
}
format.value=bySize(864,1536);
apply();
assert.deepEqual(gpt.widgets.map(x=>x.value),["Custom",864,1536]);
format.value=bySize(512,2048);
apply();
assert.deepEqual(gpt.widgets.map(x=>x.value),["Custom",864,1536]);
const preset=combo("model.size_preset","(2K) 2048x2048 (1:1)",["(1K) 736x1312 (9:16)","(2K) 1600x2848 (9:16)"]);
targets=[{type:"ByteDanceSeedreamNodeV3",widgets:[preset]}];
format.value=bySize(1152,2048);
apply();
assert.equal(preset.value,"(2K) 1600x2848 (9:16)");
targets=[nano,gpt];
apply();
assert.equal(nano.widgets[1].value,"8:1");
assert.equal(gpt.widgets[0].value,"Custom");
targets=[nano];
nano.inputs=[{name:"resolution.aspect_ratio",link:2}];
apply();
assert.equal(nano.widgets[1].value,"8:1");
assert.equal(changes,0);
console.log("OK • Nano Banana, GPT Image, Seedream et refus sans écrasement.");
