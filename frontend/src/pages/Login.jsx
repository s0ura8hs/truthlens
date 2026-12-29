import { useState } from "react";
import { api, setToken } from "../api.js";
export default function Login(){
  const [email,setEmail]=useState(""); const [password,setPassword]=useState(""); const [msg,setMsg]=useState("");
  async function run(){ try{ const r=await api("/auth/login",{method:"POST",body:JSON.stringify({email,password})}); setToken(r.token); setMsg("Done. Go to Checker."); }catch(e){ setMsg(e.message); } }
  return (<main><h1>Login</h1><input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)}/>
  <input type="password" placeholder="password" value={password} onChange={e=>setPassword(e.target.value)}/>
  <button onClick={run}>Login</button><p>{msg}</p></main>);
}
