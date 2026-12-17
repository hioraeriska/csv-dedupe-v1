import os

ENTRY = r'''// main.mjs - one-pass whole-line CSV dedupe
import {readFileSync,writeFileSync,readdirSync} from 'node:fs';
let [input,output]=process.argv.slice(2); // else /input/<id>.in below
if(!input){const id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);
  input=`/input/${id}.in`;output=`/output/${id}.out`;}
// latin1: exact bytes, CRLF intact, no UTF-8 decode.
const text=readFileSync(input,'latin1'),seen=new Set();
let end=text.indexOf('\n');if(end<0)end=text.length;
const kept=text.length?[text.slice(0,end)]:[]; // header once, undeduped
// One indexOf scan, one Set probe per row; final newline adds no row.
for(let start=end+1;start<text.length;start=end+1){
  end=text.indexOf('\n',start);if(end<0)end=text.length;
  const row=text.slice(start,end),n=seen.size;
  seen.add(row);if(seen.size>n)kept.push(row);
}
writeFileSync(output,kept.length?kept.join('\n')+'\n':'','latin1');
'''

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
