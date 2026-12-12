"use strict";
// No third-party scripts, storage, HTML interpolation, or external fetches.
const el=id=>document.getElementById(id);
const node=(tag,text,cls)=>{
  const n=document.createElement(tag);
  if(text!==undefined)n.textContent=String(text);
  if(cls)n.className=cls;
  return n;
};
const field=(name,label,options={})=>({name,label,...options});
const select=(name,label,values,options={})=>field(name,label,{values,...options});
const limit=()=>field("limit","Maximum results",{type:"number",value:"20",min:1,max:100});
const offset=()=>field("offset","Offset",{type:"number",value:"0",min:0,max:100000});
const recorded=()=>field("recorded_at","Recorded revision (optional full SHA)");
const entity=()=>field("entity_id","Entity ID");
const subject=()=>field("subject","Subject ID",{placeholder:"PHILL"});
const predicate=()=>field("predicate","Predicate",{placeholder:"race"});
const event=()=>field("event","Story event ID",{placeholder:"EVT-…",required:true});
const views=[
 {key:"search",title:"Search",description:"Literal full-text search across indexed evidence.",fields:[field("q","Search terms",{required:true,placeholder:"Name, skill, event…"}),select("kind","Source type",["","canon","reference","chapter","event_index","message","transcript_shard"]),select("role","Message role",["","user","assistant"]),field("package","Transcript package"),field("phrase","Exact phrase",{type:"checkbox"}),field("include_shared","Include shared sources",{type:"checkbox"}),limit()]},
 {key:"ranked-search",title:"Semantic & hybrid search",description:"Optional configured embedding provider. Combines relevance ranks, not raw scores. Query text is sent only to the host-selected provider.",fields:[field("q","Search query",{required:true}),select("mode","Ranking mode",["hybrid","semantic"]),select("lexical_weight","Lexical weight (hybrid only)",["0.5","0.2","0.3","0.4","0.6","0.7","0.8"]),select("kind","Source type",["","canon","reference","chapter","event_index","message","transcript_shard"]),select("role","Message role",["","user","assistant"]),field("package","Transcript package"),field("include_shared","Include shared sources",{type:"checkbox"}),field("allow_partial","Allow incomplete embedding coverage",{type:"checkbox"}),limit()]},
 {key:"entities",title:"Characters & identities",description:"Browse canon-local entities and their scoped aliases. Identity is not a complete profile.",fields:[field("name","Exact name or alias"),field("scope","Alias scope"),limit()]},
 {key:"profile",title:"Character profile",description:"Indexed current sheet and stat-sheet routes, plus evidence coverage. Not a merged biography.",fields:[{...entity(),required:true},field("scope","Alias scope"),field("limit","Sections per document",{type:"number",value:"50",min:1,max:100})]},
 {key:"events",title:"Events",description:"Indexed fights and experiments; participant labels are not proof of knowledge.",fields:[select("family","Family",["","fight","experiment"]),entity(),field("participant","Participant label"),field("tag","Tag"),field("event_id","Event ID"),field("status","Status"),limit()]},
 {key:"relationships",title:"Relationships",description:"Relationship evidence candidates, not automatically resolved relationship status.",fields:[entity(),field("other_id","Other entity ID"),limit()]},
 {key:"knowledge",title:"Current knowledge",description:"Explicit current knowledge assertions. Absence is unresolved.",fields:[entity(),field("fact_id","Fact ID"),field("q","Statement contains"),limit()]},
 {key:"temporal-nodes",title:"Timeline",description:"Indexed milestones and events. Listing order is not story chronology.",fields:[select("kind","Node type",["","milestone","chapter","fight","experiment"]),field("node_id","Node ID"),limit(),offset()]},
 {key:"chronology",title:"Event order",description:"Compare two nodes on a selected chronology basis.",fields:[field("left","Left node ID",{required:true}),field("right","Right node ID",{required:true}),select("basis","Basis",["story","chapter","transcript"])]},
 {key:"temporal-assertions",title:"Fact & skill history",description:"Reviewed historical intervals; enter a predicate such as skill.harvest.",fields:[subject(),predicate(),recorded(),limit(),offset()]},
 {key:"fact-at",title:"World state at event",description:"Query the supported fact value at an event boundary.",fields:[{...subject(),required:true},{...predicate(),required:true},event(),recorded()]},
 {key:"knowledge-history",title:"Disclosure history",description:"Reviewed holder-specific knowledge and belief transitions.",fields:[field("holder","Holder ID"),field("fact","Fact key"),recorded(),limit(),offset()]},
 {key:"knowledge-at",title:"Knowledge at event",description:"What is established for a character at that historical boundary?",fields:[field("holder","Holder ID",{required:true}),field("fact","Fact key",{required:true,placeholder:"phill-actual-a-race"}),event(),recorded()]},
 {key:"temporal-revisions",title:"Recorded revisions",description:"Archived projections; SHA listing order is not chronological.",noCanon:true,fields:[limit(),offset()]},
 {key:"compare-assertions",title:"Revision comparison",description:"Compare reviewed interval records between two archived SHAs.",fields:[field("before","Before SHA",{required:true}),field("after","After SHA",{required:true}),subject(),predicate(),limit(),offset()]},
 {key:"branch-history",title:"Canon ancestry",description:"Recorded historical fork provenance, not automatic inheritance.",noCanon:true,fields:[recorded()]},
 {key:"branch-matches",title:"Cross-canon matches",description:"Reviewed event alignments or common-source candidates.",fields:[field("node_id","Node ID"),field("other_canon","Other canon"),recorded(),limit(),offset()]},
 {key:"compare-branches",title:"Compare canons",description:"Independent queries. Unaligned events do not represent equal story times.",noCanon:true,fields:[field("left_canon","Left canon",{required:true}),field("left_event","Left event",{required:true}),field("right_canon","Right canon",{required:true}),field("right_event","Right event",{required:true}),{...subject(),required:true},{...predicate(),required:true},field("knowledge","Compare knowledge rather than world state",{type:"checkbox"}),recorded()]}
];
let token="",health=null,active=views[0],generation=0,sourceGeneration=0,controller=null,sourceController=null;
let lastParams=null,lastNext=null;
function clear(n){n.replaceChildren();}
function details(label,data){const d=node("details");d.append(node("summary",label),node("pre",JSON.stringify(data,null,2)));return d;}
function showError(target,message){target.replaceChildren(node("p",message,"message"));}
function invalidate(){
  generation++;sourceGeneration++;
  if(controller)controller.abort();
  if(sourceController)sourceController.abort();
  controller=null;sourceController=null;lastParams=null;lastNext=null;
  el("pagination").hidden=true;el("submit").disabled=false;
  clear(el("results"));el("status").textContent="";
  el("inspector").replaceChildren(node("p","Open a search result to inspect its exact indexed record and provenance."));
}
function lock(message="Locked"){
  invalidate();token="";health=null;el("workspace").hidden=true;el("unlock").hidden=false;
  el("token").value="";el("revision").textContent="";clear(el("canon"));clear(el("fields"));
  el("view-title").textContent="";el("view-description").textContent="";el("connection").textContent=message;
}
async function request(endpoint,params,signal){
  const q=new URLSearchParams(params||{});
  const response=await fetch("/v1/"+endpoint+(q.size?"?"+q.toString():""),{
    method:"GET",headers:{Authorization:"Bearer "+token,Accept:"application/json"},
    cache:"no-store",credentials:"same-origin",redirect:"error",signal
  });
  const answer=await response.json();
  if(!response.ok){
    const e=new Error(answer.error?.message||"Request failed.");
    e.status=response.status;throw e;
  }
  if(answer.authority!=="discovery_only"||!answer.indexed_commit||!answer.data)
    throw new Error("Unexpected API response.");
  if(health&&answer.indexed_commit!==health.commit)throw new Error("Index revision mismatch; reconnect.");
  return answer.data;
}
function openView(key,prefill={}){
  const view=views.find(v=>v.key===key);
  if(!view)return;
  active=view;
  invalidate();
  el("view-title").textContent=active.title;
  el("view-description").textContent=active.description+(active.noCanon?" Uses explicit/global canon scope.":"")+(key==="ranked-search"&&health?.semantic?.available?" Configured space: "+health.semantic.model+".":"");
  const nav=el("navigation");
  for(const b of nav.children)b.setAttribute("aria-current",b.dataset.key===key?"page":"false");
  const fields=el("fields");clear(fields);
  for(const spec of active.fields){
    const label=node("label",spec.label);let input;
    if(spec.values){
      input=node("select");
      for(const v of spec.values){const o=node("option",v||"Any");o.value=v;input.append(o);}
    }else{
      input=node("input");input.type=spec.type||"text";
      if(spec.placeholder)input.placeholder=spec.placeholder;
      if(spec.min!==undefined)input.min=String(spec.min);
      if(spec.max!==undefined)input.max=String(spec.max);
      if(input.type==="text")input.maxLength=1024;
    }
    input.name=spec.name;input.required=!!spec.required;input.autocomplete="off";
    if(input.type==="checkbox")input.checked=prefill[spec.name]===true;
    else if(prefill[spec.name]!==undefined)input.value=String(prefill[spec.name]);
    else if(spec.value!==undefined)input.value=spec.value;
    label.append(input);fields.append(label);
  }
  el("submit").textContent=key==="search"?"Search":"Query";
}
function collect(){
  const p={};
  if(!active.noCanon)p.canon=el("canon").value;
  for(const input of el("query-form").elements){
    if(!input.name)continue;
    if(input.type==="checkbox"){if(input.checked)p[input.name]="true";}
    else if(input.value.trim())p[input.name]=input.value.trim();
  }
  return p;
}
function titleFor(item){
  return item.title||item.name||item.assertion_id||item.transition_id||item.node_id||item.event_id||
    item.entity_id||item.fact_id||item.commit_sha||(item.left_id&&item.right_id?item.left_id+" ↔ "+item.right_id:null)||
    item.left_node||item.child||"Evidence record";
}
function action(parent,label,fn){const b=node("button",label,"secondary");b.type="button";b.addEventListener("click",fn);parent.append(b);}
function renderRow(item,view,params){
  const r=node("article",undefined,"result");r.append(node("h3",titleFor(item)));
  const desc=[item.canon||item.canon_scope,item.kind,item.status,item.authority,item.classification,item.role].filter(Boolean);
  if(desc.length)r.append(node("p",desc.join(" · "),"meta"));
  if(item.path||item.source_path)r.append(node("p",(item.path||item.source_path)+(item.line_start?" · lines "+item.line_start+"–"+item.line_end:""),"meta"));
  if(item.state)r.append(node("p",item.state,"state"));
  if(item.value!==undefined)r.append(node("p",JSON.stringify(item.value,null,2),"value"));
  if(item.belief!==undefined&&item.belief!==null)r.append(node("p","Belief: "+JSON.stringify(item.belief),"value"));
  if(item.excerpt||item.evidence&&typeof item.evidence==="string")r.append(node("p",item.excerpt||item.evidence));
  if(item.aliases?.length)r.append(node("p","Aliases: "+item.aliases.map(a=>a.label+(a.scope?" ("+a.scope+")":"")).join(", ")));
  if(item.valid_from!==undefined)r.append(node("p","From "+(item.valid_from||"unknown")+" · Until "+(item.valid_until||item.end_kind),"meta"));
  const actions=node("div",undefined,"actions");
  if(view==="search"||view==="ranked-search")action(actions,"Inspect source",()=>inspect(item,params));
  if(view==="ranked-search"&&item.matched_channels){
    r.append(node("p","Matched channels: "+item.matched_channels.join(" + "),"meta"));
    if(item.channel_ranks)r.append(node("p",Object.entries(item.channel_ranks).map(([key,value])=>key+" rank "+value).join(" · "),"meta"));
  }
  if(view==="entities"){
    action(actions,"Open profile",()=>{openView("profile",{entity_id:item.entity_id,scope:params.scope});run(collect());});
    action(actions,"Relationships",()=>openView("relationships",{entity_id:item.entity_id}));
    action(actions,"Knowledge",()=>openView("knowledge",{entity_id:item.entity_id}));
    action(actions,"History",()=>openView("temporal-assertions",{subject:item.entity_id}));
    action(actions,"Events",()=>openView("events",{entity_id:item.entity_id}));
  }
  if((view==="events"&&item.event_id)||(view==="temporal-nodes"&&item.node_id&&item.kind!=="chapter")){
    const id=item.node_id||item.event_id;
    action(actions,"World state",()=>openView("fact-at",{event:id}));
    action(actions,"Knowledge at event",()=>openView("knowledge-at",{event:id}));
  }
  if(view==="temporal-assertions"&&item.valid_from)action(actions,"Query at start",()=>openView("fact-at",{subject:item.subject,predicate:item.predicate,event:item.valid_from,recorded_at:params.recorded_at}));
  if(view==="knowledge-history")action(actions,"Query at transition",()=>openView("knowledge-at",{holder:item.holder_id,fact:item.fact_key,event:item.event_id,recorded_at:params.recorded_at}));
  if(actions.children.length)r.append(actions);
  r.append(details("Structured evidence and provenance",item));return r;
}
function renderProfile(data,params){
  const card=node("div",undefined,"panel");
  const who=data.identity;
  card.append(node("h2",who.name),node("p",who.entity_id+" · "+data.canon,"meta"),
    node("p",who.independent_personhood?"Indexed independent person":"Indexed projection or non-independent identity","meta"));
  if(who.origin_id)card.append(node("p","Origin: "+who.origin_id,"meta"));
  if(who.aliases?.length)card.append(node("p","Aliases: "+who.aliases.map(a=>a.label+(a.scope?" ("+a.scope+")":"")).join(", ")));
  const counts=node("div",undefined,"profile-counts");
  const links=[
    ["relationship_pairs","Relationship pairs","relationships",{entity_id:who.entity_id}],
    ["knowledge_assertions","Current knowledge facts","knowledge",{entity_id:who.entity_id}],
    ["historical_assertions","Historical intervals","temporal-assertions",{subject:who.entity_id}],
    ["knowledge_transitions","Knowledge transitions","knowledge-history",{holder:who.entity_id}],
    ["indexed_events","Indexed events","events",{entity_id:who.entity_id}]
  ];
  for(const [key,label,view,prefill] of links){
    const b=node("button",undefined,"secondary count-card");
    b.type="button";b.append(node("strong",data.counts[key]),node("span",label));
    b.addEventListener("click",()=>{openView(view,prefill);run(collect());});counts.append(b);
  }
  card.append(counts,node("p","Counts reflect indexed coverage only.","meta"));
  const result=el("results");result.append(card);
  if(!data.documents.length)result.append(node("p","No dedicated indexed sheet route. Use the identity and evidence views."));
  const roles={stat_sheet:"Authoritative stat-sheet route",current_mirror:"Current character mirror",
    historical_mirror:"Long-form historical mirror",superseded_mirror:"Older mirror — superseded for present status"};
  for(const doc of data.documents){
    const d=node("section",undefined,"panel");
    d.append(node("h3",roles[doc.role]||doc.role),node("p",doc.path,"meta"),
      node("p",doc.section_count+" indexed sections · "+doc.authority,"meta"));
    if(doc.role==="superseded_mirror"){
      d.append(node("p","Not used as a competing present-status source. Search historical evidence separately."));
    }else{
      const sectionList=node("div",undefined,"section-list");
      for(const s of doc.sections){
        const row=node("div",undefined,"section-row");
        row.append(node("span",s.title),node("span","Lines "+s.line_start+"–"+s.line_end,"meta"));
        action(row,"Inspect",()=>inspect(s,params));sectionList.append(row);
      }
      d.append(sectionList);
      if(doc.sections_truncated)d.append(node("p","Section list limited; use search to locate additional evidence.","meta"));
    }
    result.append(d);
  }
  result.append(details("Full profile response",data));
  el("status").textContent="Profile loaded.";
}
function pointEvidence(panel,data){
  const groups=[["matches","Supported intervals"],["support","Maximal supported transitions"],
    ["uncertain","Unresolved candidates"],["excluded","Excluded intervals"],
    ["future","Future transitions"],["superseded","Superseded transitions"],["proof","Order proof"]];
  for(const [key,label] of groups){
    const list=data[key];
    if(!Array.isArray(list)||!list.length)continue;
    const d=node("details");d.append(node("summary",label+" ("+list.length+")"));
    for(const row of list){
      const article=node("article",undefined,"result");
      article.append(node("h3",row.assertion_id||row.transition_id||((row.earlier_id&&row.later_id)?row.earlier_id+" → "+row.later_id:"Evidence")));
      if(row.evidence)article.append(node("p",row.evidence));
      if(row.source_path)article.append(node("p",row.source_path+(row.line_start?" · lines "+row.line_start+"–"+row.line_end:""),"meta"));
      article.append(details("Proof and metadata",row));d.append(article);
    }
    if(key==="matches"||key==="support"||key==="uncertain")d.open=true;
    panel.append(d);
  }
}

function render(data,view,params){
  const results=el("results");clear(results);
  if(data.interpretation)results.append(node("p",data.interpretation,"notice"));
  if(data.ordering)results.append(node("p",data.ordering,"notice"));
  if(view==="ranked-search"){
    results.append(node("p","Embedding model: "+data.model+" · "+data.ranking,"meta"));
    if(data.coverage)results.append(node("p",(data.coverage.complete?"Complete":"PARTIAL")+" vector coverage: "+data.coverage.embedded+" / "+data.coverage.chunks+" chunks",data.coverage.complete?"notice":"message"));
  }
  if(data.commit)results.append(node("p","Result revision: "+data.commit,"meta"));
  if(view==="profile"){renderProfile(data,params);return;}
  const rows=data.results||data.changes||data.lineage;
  const panel=node("div",undefined,"panel");
  if(Array.isArray(rows)){
    if(!rows.length)panel.append(node("p","No matching indexed evidence. This does not prove absence."));
    for(const item of rows)panel.append(renderRow(item,view,params));
    el("status").textContent=rows.length+" returned results"+(data.pagination?" of "+data.pagination.total:".");
  }else{
    if(data.state)panel.append(node("h3",data.state,"state"));
    if(data.relation)panel.append(node("h3",data.relation,"state"));
    if(data.alignment)panel.append(node("h3",data.alignment,"state"));
    if(data.value!==undefined&&data.value!==null)panel.append(node("p",JSON.stringify(data.value,null,2),"value"));
    if(data.belief!==undefined&&data.belief!==null)panel.append(node("p","Belief: "+JSON.stringify(data.belief),"value"));
    if(data.reason)panel.append(node("p",data.reason));
    pointEvidence(panel,data);
    panel.append(details("Full result, evidence and uncertainty",data));
    el("status").textContent="Query complete.";
  }
  results.append(panel);
  if(Array.isArray(rows))results.append(details("Full response",data));
  const page=data.pagination;
  const supportsOffset=active.fields.some(f=>f.name==="offset");
  const next=page?page.next_offset:(supportsOffset&&Array.isArray(rows)&&rows.length===Number(params.limit||20)?Number(params.offset||0)+rows.length:null);
  lastNext=next;
  const offsetInput=el("query-form").elements.namedItem("offset");
  if(offsetInput)offsetInput.value=String(params.offset||0);
  el("pagination").hidden=!supportsOffset;
  el("prev").disabled=Number(params.offset||0)===0;
  el("next").disabled=next===null||next>100000;
}
async function run(params){
  if(!health)return;
  invalidate();const id=generation,view=active.key;
  const local=new AbortController();controller=local;
  el("submit").disabled=true;el("status").textContent="Querying pinned index…";
  try{
    const data=await request(view,params,local.signal);
    if(id!==generation)return;
    lastParams={...params};render(data,view,params);
  }catch(e){
    if(id!==generation||e.name==="AbortError")return;
    if(e.status===401||e.status===409){lock("Reconnect required");showError(el("login-error"),e.message);return;}
    showError(el("results"),e.message);el("status").textContent="Query failed.";
  }finally{if(id===generation)el("submit").disabled=false;}
}
async function inspect(item,params){
  if(sourceController)sourceController.abort();
  const id=++sourceGeneration, local=new AbortController();sourceController=local;
  const target=el("inspector");target.replaceChildren(node("p","Opening exact indexed record…"));
  try{
    const data=await request("record",{canon:params.canon,path:item.path,locator:item.locator,
      include_shared:params.include_shared||"false"},local.signal);
    if(id!==sourceGeneration)return;
    const r=data.record;
    if(r.blob!==item.blob)throw new Error("Source revision mismatch.");
    target.replaceChildren(node("h3",r.title||r.locator),node("p",r.path,"meta"),
      node("p","Lines "+r.line_start+"–"+r.line_end+" · "+r.authority+" · "+(r.classification||"document"),"meta"),
      node("p","Blob "+r.blob,"meta"),node("div",r.body,"source-text"),
      details("Exact source metadata",{...r,body:undefined}));
    if(window.matchMedia("(max-width:1100px)").matches)target.scrollIntoView({block:"start"});
  }catch(e){if(id===sourceGeneration&&e.name!=="AbortError"){if(e.status===401||e.status===409){lock("Reconnect required");showError(el("login-error"),e.message);}else showError(target,e.message);}}
}
el("login-form").addEventListener("submit",async e=>{
  e.preventDefault();clear(el("login-error"));token=el("token").value;el("token").value="";
  const button=e.target.querySelector("button");button.disabled=true;
  try{
    const info=await request("health");
    health=info;el("connection").textContent="Pinned index";
    const ranked=el("navigation").querySelector('[data-key="ranked-search"]');
    ranked.disabled=!info.semantic?.available;
    ranked.title=info.semantic?.available?"Configured semantic search":(info.semantic?.reason||"Semantic search unavailable");
    el("revision").textContent=info.commit;clear(el("canon"));
    for(const c of info.canons){const o=node("option",c);o.value=c;el("canon").append(o);}
    el("canon").value=info.primary;el("unlock").hidden=true;el("workspace").hidden=false;openView("search");
  }catch(error){token="";showError(el("login-error"),error.message);}
  finally{button.disabled=false;}
});
for(const v of views){const b=node("button",v.title);b.type="button";b.dataset.key=v.key;b.addEventListener("click",()=>openView(v.key));el("navigation").append(b);}
el("lock").addEventListener("click",()=>lock());
el("canon").addEventListener("change",()=>{openView(active.key);});
el("query-form").addEventListener("submit",e=>{e.preventDefault();run(collect());});
el("prev").addEventListener("click",()=>{if(lastParams)run({...lastParams,offset:Math.max(0,Number(lastParams.offset||0)-Number(lastParams.limit||20))});});
el("next").addEventListener("click",()=>{if(lastParams&&lastNext!==null)run({...lastParams,offset:lastNext});});

// Do not retain secrets or evidence when restored from back/forward cache.
window.addEventListener("pagehide",()=>lock());
