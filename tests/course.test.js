import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {normalize, grade, complete, conjugate, withSubject, freshState, validateState, reviewWord, dayKey, chunksUtf8} from '../dist/core.js';
const data=JSON.parse(readFileSync(new URL('../dist/content.json',import.meta.url)));

test('all 60 chapters have eight answerable exercises and a verified page',()=>{
 assert.equal(data.lessons.length,60);
 const ids=new Set();
 data.lessons.forEach((l,i)=>{
  assert.equal(l.id,i+1);assert.ok(l.rule.length>100);assert.ok(l.page>=8&&l.page<=148);assert.equal(l.exercises.length,8);
  l.exercises.forEach(e=>{assert.ok(!ids.has(e.id));ids.add(e.id);assert.ok(e.answers.length);e.answers.forEach(a=>{assert.ok(normalize(a));assert.equal(grade(a,e.answers).correct,true);});
   if(e.kind==='gap'){assert.equal((e.q.match(/___/g)||[]).length,1);const full=complete(e.q,e.answers[0]);assert.ok(!full.includes('___'));assert.ok(!/[’']\s/.test(full));}
   else{assert.ok(!e.answers[0].includes('('));assert.ok(!e.answers[0].includes('___'));}
  });
 });
 assert.equal(ids.size,480);
});
test('checking accepts typography and case, requires French accents and nonempty answers',()=>{
 assert.equal(grade("  J'AI   MANGÉ. ",['J’ai mangé']).correct,true);
 assert.equal(grade('coeur',['cœur']).correct,true);
 assert.deepEqual(grade('etes',['êtes']),{correct:false,accent:true});
 assert.equal(grade('est',['es']).correct,false);
 assert.equal(grade('', ['']).correct,false);
 assert.equal(grade('!',['?']).correct,false);
 assert.equal(grade("n'",['n’']).correct,true);
 assert.equal(complete('Elle ___ est pas là.',"n’"),'Elle n’est pas là.');
});
test('PDF links account for missing pages in the supplied grammar scan',()=>{
 assert.deepEqual(data.lessons.filter(l=>!l.pdfPage).map(l=>l.id),[42,47,48,60]);
 assert.equal(data.lessons[40].pdfPage,104);
 assert.equal(data.lessons[42].pdfPage,108);
 assert.equal(data.lessons[48].pdfPage,118);
 assert.equal(data.lessons[58].pdfPage,142);
 data.lessons.forEach(l=>assert.ok((l.pdfPage||l.relatedPdfPage)>0&&(l.pdfPage||l.relatedPdfPage)<=154));
});
test('all 39 verbs provide six forms across five tenses',()=>{
 assert.equal(data.verbs.length,39);
 data.verbs.forEach(v=>['present','past','imperfect','future','near'].forEach(t=>{
  const forms=conjugate(v,t);assert.equal(forms.length,6);forms.forEach(f=>assert.ok(typeof f==='string'&&f.length>0));
 }));
});
test('irregular stems, orthography, auxiliaries, and gender are correct',()=>{
 const v=inf=>data.verbs.find(v=>v.inf===inf);
 assert.deepEqual(conjugate(v('être'),'future'),['serai','seras','sera','serons','serez','seront']);
 assert.deepEqual(conjugate(v('aller'),'past',true),['suis allée','es allée','est allée','sommes allées','êtes allées','sont allées']);
 assert.equal(conjugate(v('manger'),'imperfect')[0],'mangeais');
 assert.equal(conjugate(v('manger'),'imperfect')[3],'mangions');
 assert.equal(conjugate(v('commencer'),'imperfect')[2],'commençait');
 assert.equal(conjugate(v('commencer'),'imperfect')[4],'commenciez');
 assert.equal(conjugate(v('devoir'),'past')[0],'ai dû');
 assert.equal(conjugate(v('acheter'),'future')[0],'achèterai');
 assert.equal(withSubject('ai travaillé',0),'j’ai travaillé');
 assert.equal(withSubject('sont parties',5,true),'elles sont parties');
});
test('28 vocabulary themes, 280 words, 6 dialogues have no missing fields',()=>{
 assert.equal(data.vocabulary.length,28);const words=data.vocabulary.flatMap(t=>t.words);assert.equal(words.length,280);assert.equal(new Set(words.map(w=>w.id)).size,280);
 words.forEach(w=>{assert.ok(w.fr&&w.ru);assert.ok(!/[А-Яа-я]/.test(w.fr));});
 assert.equal(data.dialogues.length,6);data.dialogues.forEach(d=>{assert.equal(d.lines.length,6);assert.equal(d.tasks.length,2);d.lines.forEach(([f,r])=>assert.ok(f&&r));});
});
test('progress round trips and rejects invalid imports',()=>{
 const s=freshState();s.answers['1-0']={value:'suis',correct:true};s.mastered=['1-0'];s.words['v1-0']={level:1,due:123};s.saved=[{fr:'bonjour',ru:'здравствуйте'}];s.days['2026-12-07']=3;
 assert.deepEqual(validateState(JSON.parse(JSON.stringify(s))),s);
 assert.throws(()=>validateState({version:2}));assert.throws(()=>validateState({...s,answers:{bad:{value:3}}}));
 assert.equal(validateState({...s,lastLesson:999}).lastLesson,60);
 assert.equal(validateState({...s,settings:{rate:99}}).settings.rate,1.2);
});
test('word review schedules and Paris calendar boundary',()=>{
 assert.deepEqual(reviewWord(null,true,0),{level:1,due:86400000});
 assert.deepEqual(reviewWord({level:2},true,0),{level:3,due:7*86400000});
 assert.deepEqual(reviewWord({level:3},false,0),{level:0,due:600000});
 assert.equal(dayKey(new Date('2026-12-07T23:30:00Z')),'2026-12-08');
});
test('translation chunks respect API UTF-8 byte limit without losing characters',()=>{
 const s='Écoutez ! Où est la bibliothèque ? '.repeat(60);const parts=chunksUtf8(s);
 assert.equal(parts.join(''),s);parts.forEach(p=>assert.ok(new TextEncoder().encode(p).length<=480));
});
