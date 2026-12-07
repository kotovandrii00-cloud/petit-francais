export const VERSION = 1;
export function normalize(value) {
  return String(value ?? '').normalize('NFC').toLocaleLowerCase('fr')
    .replace(/[’‘`]/g, "'").replace(/œ/g, 'oe').replace(/æ/g, 'ae')
    .replace(/\s*'\s*/g, "'").replace(/\s+/g, ' ').trim()
    .replace(/[.!?…]+$/g, '').trim();
}
export function grade(value, answers) {
  const n = normalize(value);
  if (!n) return { correct: false, accent: false };
  const correct = answers.some(a => normalize(a) === n);
  const bare = s => normalize(s).normalize('NFD').replace(/\p{M}/gu, '');
  return { correct, accent: !correct && answers.some(a => bare(a) === bare(value)) };
}
export function complete(q, answer) {
  return q.replace('___', answer).replace(/\s*\([^)]*\)/g, '')
    .replace(/([’'])\s+/g, '$1').replace(/\s+([.!?])/g, '$1').trim();
}
export function conjugate(verb, tense, feminine = false) {
  const impEnd = ['ais', 'ais', 'ait', 'ions', 'iez', 'aient'];
  const futureEnd = ['ai', 'as', 'a', 'ons', 'ez', 'ont'];
  const auxAvoir = ['ai', 'as', 'a', 'avons', 'avez', 'ont'];
  const auxEtre = ['suis', 'es', 'est', 'sommes', 'êtes', 'sont'];
  const aller = ['vais', 'vas', 'va', 'allons', 'allez', 'vont'];
  if (tense === 'present') return verb.present;
  if (tense === 'future') return futureEnd.map(e => verb.future + e);
  if (tense === 'near') return aller.map(a => a + ' ' + verb.inf);
  if (tense === 'imperfect') return impEnd.map((e, i) => {
    let stem = verb.imp;
    if ([3,4].includes(i)) {
      if (verb.inf === 'manger') stem = 'mang';
      if (verb.inf === 'commencer') stem = 'commenc';
    }
    return stem + e;
  });
  if (tense === 'past') return auxAvoir.map((a, i) => {
    if (verb.aux !== 'être') return a + ' ' + verb.pp;
    return auxEtre[i] + ' ' + verb.pp + (feminine ? 'e' : '') + (i >= 3 ? 's' : '');
  });
  throw new Error('Unknown tense');
}
export function withSubject(form, index, feminine = false) {
  const subjects = ['je','tu',feminine?'elle':'il','nous','vous',feminine?'elles':'ils'];
  return index === 0 && /^[aàâeéèêëiîïoôuùûyhœ]/i.test(form) ? 'j’' + form : subjects[index] + ' ' + form;
}
export const freshState = () => ({ version: VERSION, answers: {}, mastered: [], words: {}, saved: [], days: {}, lastLesson: 1, settings: { rate: .85, voice: '' } });
export function validateState(raw) {
  if (!raw || typeof raw !== 'object' || raw.version !== VERSION || Array.isArray(raw)) throw new Error('Неизвестный формат файла прогресса');
  const s = freshState();
  if (!raw.answers || typeof raw.answers !== 'object' || Array.isArray(raw.answers)) throw new Error('Нет данных об ответах');
  for (const [k,v] of Object.entries(raw.answers)) {
    if (k.length > 100 || !v || typeof v.value !== 'string' || v.value.length > 3000 || typeof v.correct !== 'boolean') throw new Error('Повреждены данные ответов');
    s.answers[k] = {value: v.value, correct: v.correct};
  }
  s.mastered = Array.isArray(raw.mastered) ? [...new Set(raw.mastered.filter(x => typeof x === 'string' && x.length < 100))] : [];
  s.words = {};
  if (raw.words && typeof raw.words === 'object') for (const [k,v] of Object.entries(raw.words)) {
    if (v && Number.isFinite(v.level) && Number.isFinite(v.due)) s.words[k] = {level: Math.min(5,Math.max(0,Math.floor(v.level))), due: v.due};
  }
  s.saved = Array.isArray(raw.saved) ? raw.saved.filter(x=>x && typeof x.fr==='string' && typeof x.ru==='string' && x.fr.length<2000 && x.ru.length<5000).slice(0,1000) : [];
  if (raw.days && typeof raw.days==='object') for (const [k,v] of Object.entries(raw.days)) if (/^\d{4}-\d{2}-\d{2}$/.test(k) && Number.isFinite(v)) s.days[k]=Math.max(0,v);
  s.lastLesson = Number.isInteger(raw.lastLesson) ? Math.min(60, Math.max(1,raw.lastLesson)) : 1;
  if (raw.settings && typeof raw.settings==='object') s.settings = {rate: Number.isFinite(raw.settings.rate)?Math.min(1.2,Math.max(.5,raw.settings.rate)):.85, voice: typeof raw.settings.voice==='string'?raw.settings.voice:''};
  return s;
}
export function dayKey(date = new Date()) {
  return new Intl.DateTimeFormat('sv-SE', { timeZone:'Europe/Paris', year:'numeric', month:'2-digit', day:'2-digit' }).format(date);
}
export function reviewWord(previous, known, now = Date.now()) {
  const level = known ? Math.min(5,(previous?.level || 0)+1) : 0;
  return {level, due: now + (known ? [0,1,3,7,14,30][level]*86400000 : 600000)};
}
export function chunksUtf8(text, max = 480) {
  const result=[]; let current='';
  for (const char of text) {
    if (new TextEncoder().encode(current+char).length > max) { result.push(current); current=''; }
    current += char;
  }
  if (current) result.push(current);
  return result;
}
