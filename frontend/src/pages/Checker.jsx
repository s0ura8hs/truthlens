import { useState } from "react";
import { api, verdictColor, scoreLabel } from "../api.js";
export default function Checker(){
  const [text,setText]=useState(""); const [result,setResult]=useState(null); const [error,setError]=useState("");
  async function run(){ try{ setResult(await api("/check",{method:"POST",body:JSON.stringify({text})})); }catch(e){ setError(e.message); } }
  return (<main><h1>Checker</h1><p>Paste AI text and get a support score for every claim.</p>
  <textarea value={text} onChange={e=>setText(e.target.value)} rows={8} cols={70}/>
  <button onClick={run}>Check</button>{error&&<p>{error}</p>}
  {result&&<section><h2>{scoreLabel(result.overall_score)} ({result.overall_score})</h2>
  {result.claims.map((c,i)=><p key={i} style={{color:verdictColor(c.verdict)}}>{c.claim} - {c.verdict} ({c.support})</p>)}</section>}
  </main>);
}
