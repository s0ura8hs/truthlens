import test from "node:test";
import assert from "node:assert";
import { verdictColor, scoreLabel } from "../src/api.js";

test("supported is green", ()=>assert.equal(verdictColor("supported"),"green"));
test("uncertain is orange", ()=>assert.equal(verdictColor("uncertain"),"orange"));
test("hallucination is red", ()=>assert.equal(verdictColor("likely hallucination"),"red"));
test("high score label", ()=>assert.equal(scoreLabel(0.9),"Mostly supported"));
test("mid score label", ()=>assert.equal(scoreLabel(0.3),"Mixed, check claims"));
test("low score label", ()=>assert.equal(scoreLabel(0.05),"Likely hallucinated"));
for(let i=0;i<13;i++){
  test("score label range "+i, ()=>{ const s=i/20; assert.ok(typeof scoreLabel(s)==="string"); });
}
