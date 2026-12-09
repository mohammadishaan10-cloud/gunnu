const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{
  const P=path.resolve(__dirname,'..');
  const tpl=fs.readFileSync(P+'/compositions/lyrics.html','utf8').replace(/^<template>/,'').replace(/<\/template>\s*$/,'').replace(/<script>[\s\S]*<\/script>/,'');
  const html=`<!doctype html><html><head><meta charset="utf-8"><base href="file://${P}/"><style>body{margin:0;width:1080px;height:1920px;background:#000}</style></head><body>${tpl}</body></html>`;
  fs.writeFileSync('/tmp/claude-0/s/296096028584/scratchpad/measure.html',html);
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file:///tmp/claude-0/s/296096028584/scratchpad/measure.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
  const r=await p.evaluate(()=>[...document.querySelectorAll('.lyr-group')].map(g=>{g.style.visibility='visible';const k=g.querySelector('.lyr-key');const inn=g.querySelector('.lyr-inner');
    const kids=[...inn.children];const h=kids.reduce((a,c)=>a+c.getBoundingClientRect().height,0);
    const lines=[...g.querySelectorAll('.lyr-line,.lyr-urdu')].map(l=>Math.round(l.scrollWidth));
    return {id:g.id,keyW:k?Math.round(k.scrollWidth):0,keyFont:k?parseFloat(k.style.fontSize):0,stackH:Math.round(h),lineW:lines,fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).join('|')}}));
  console.log(JSON.stringify(r)); await b.close();})();
