const BASE = "http://localhost:8000";
export function getToken(){ return localStorage.getItem("truthlens_token"); }
export function setToken(t){ localStorage.setItem("truthlens_token", t); }
export function clearToken(){ localStorage.removeItem("truthlens_token"); }
export async function api(path, options={}){
  const res = await fetch(BASE+path, { headers:{"Content-Type":"application/json", ...(getToken()?{Authorization:"Bearer "+getToken()}:{})}, ...options });
  if(!res.ok) throw new Error("request failed "+res.status);
  return res.json();
}
export function verdictColor(v){
  if(v==="supported") return "green";
  if(v==="uncertain") return "orange";
  return "red";
}
export function scoreLabel(score){
  if(score>=0.45) return "Mostly supported";
  if(score>=0.2) return "Mixed, check claims";
  return "Likely hallucinated";
}
