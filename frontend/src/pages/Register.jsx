import { useState } from "react";
import { api, setToken } from "../api.js";
export default function Register(){
  const [email,setEmail]=useState(""); const [password,setPassword]=useState(""); const [msg,setMsg]=useState("");
  async function run(){ try{ const r=await api("/auth/register",{method:"POST",body:JSON.stringify({email,password})}); setToken(r.token); setMsg("Done. Go to Checker."); }catch(e){ setMsg(e.message); } }
  return (<main><h1>Register</h1><input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)}/>
  <input type="password" placeholder="password" value={password} onChange={e=>setPassword(e.target.value)}/>
  <button onClick={run}>Register</button><p>{msg}</p></main>);
}
