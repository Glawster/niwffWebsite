/* NIWFF shared primary navigation.
 * One menu definition for every public page and PHP workflow screen
 * (requirement 006). Pages provide an empty <nav id="site-nav"> and a
 * #nav-toggle button; this script renders the menu and wires keyboard,
 * mouse and touch behaviour. Rules and Safeguarding are fixed entries and
 * must never be filtered by visitor preferences. */
"use strict";
(function(){
 const NAV=[
  {href:"/",label:"Home"},
  {href:"/find-a-club/",label:"Find a Club"},
  {href:"/competitions/",label:"Events"},
  {id:"federation",label:"The Federation",children:[
   {href:"/about/",label:"About Us"},
   {href:"/news/",label:"News"},
   {href:"/gallery/",label:"Photo Albums"},
   // Team pages live below /international-teams/ and highlight this entry.
   {href:"/international-teams/",label:"International Teams",prefix:true},
   {href:"/rules/",label:"Rules"},
   {href:"/resources/",label:"Resources & Documents"},
   {href:"/useful-links/",label:"Useful Links"}
  ]},
  {href:"/safeguarding/",label:"Safeguarding"}
 ];

 const nav=document.getElementById("site-nav");
 const toggle=document.getElementById("nav-toggle");
 if(!nav)return;

 // Compare paths without trailing slashes so /about and /about/ match.
 const trim=(p)=>p.replace(/\/+$/,"")||"/";
 const path=trim(window.location.pathname);
 const isCurrent=(item)=>{
  const target=trim(item.href);
  return path===target||(item.prefix===true&&path.startsWith(target+"/"));
 };

 // Build links with DOM APIs so labels such as "Resources & Documents" need no escaping.
 function linkCreate(item){
  const a=document.createElement("a");
  a.href=item.href;a.textContent=item.label;
  if(isCurrent(item))a.setAttribute("aria-current","page");
  return a;
 }

 // A group is a disclosure button controlling a list of links, not an ARIA
 // menu: links stay in the normal Tab order and work the same on touch.
 function groupCreate(item){
  const group=document.createElement("div");
  group.className="nav-group";
  const button=document.createElement("button");
  button.type="button";button.className="nav-group-toggle";
  button.setAttribute("aria-expanded","false");
  button.setAttribute("aria-controls","nav-"+item.id);
  button.innerHTML='<span></span> <span class="nav-caret" aria-hidden="true">▾</span>';
  button.firstChild.textContent=item.label;
  const list=document.createElement("ul");
  list.className="nav-submenu";list.id="nav-"+item.id;list.hidden=true;
  item.children.forEach((child)=>{
   const li=document.createElement("li");
   li.appendChild(linkCreate(child));
   list.appendChild(li);
  });
  if(item.children.some(isCurrent))group.classList.add("is-current");
  group.append(button,list);
  groupBind(group,button,list);
  return group;
 }

 function groupSet(button,list,open){
  button.setAttribute("aria-expanded",String(open));
  list.hidden=!open;
 }

 function groupBind(group,button,list){
  const links=()=>Array.from(list.querySelectorAll("a"));
  button.addEventListener("click",()=>groupSet(button,list,list.hidden));
  // ArrowDown opens the group and moves into it for keyboard users.
  button.addEventListener("keydown",(e)=>{
   if(e.key==="ArrowDown"){e.preventDefault();groupSet(button,list,true);links()[0].focus();}
  });
  list.addEventListener("keydown",(e)=>{
   const items=links(),index=items.indexOf(document.activeElement);
   if(e.key==="ArrowDown"||e.key==="ArrowUp"){
    e.preventDefault();
    const step=e.key==="ArrowDown"?1:-1;
    items[(index+step+items.length)%items.length].focus();
   }
  });
  // Escape closes the group and returns focus to its button.
  group.addEventListener("keydown",(e)=>{
   if(e.key==="Escape"&&!list.hidden){e.stopPropagation();groupSet(button,list,false);button.focus();}
  });
  // Close when focus or a click/tap moves outside the group.
  group.addEventListener("focusout",(e)=>{
   if(e.relatedTarget&&!group.contains(e.relatedTarget))groupSet(button,list,false);
  });
  document.addEventListener("click",(e)=>{
   if(!group.contains(e.target))groupSet(button,list,false);
  });
 }

 nav.replaceChildren(...NAV.map((item)=>item.children?groupCreate(item):linkCreate(item)));

 // Narrow screens: the Menu button shows or hides the whole navigation.
 if(toggle){
  toggle.addEventListener("click",()=>{
   const open=nav.classList.toggle("open");
   toggle.setAttribute("aria-expanded",String(open));
  });
  nav.addEventListener("keydown",(e)=>{
   if(e.key==="Escape"&&nav.classList.contains("open")){
    nav.classList.remove("open");toggle.setAttribute("aria-expanded","false");toggle.focus();
   }
  });
 }
})();
