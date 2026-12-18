// Logica pura del quiz di Latino (nomi della 1ª declinazione + analisi dei verbi). Niente React né storage, per i test.
import { shuffle } from './quizLogic';

export type Nome = { lemma: string; significato: string; tipo: 'f' | 'm' | 'plurale'; proprio?: boolean };
export type Coniugazione = '1ª' | '2ª' | '3ª' | '4ª' | 'mista';
export type Voce = 'attivo' | 'passivo';
export type VerboQuiz = { lemma: string; traduzione: string; coniugazione: Coniugazione; attivo: string[]; passivo: string[] };
export type Analisi = { persona: number; coniugazione: Coniugazione; voce: Voce };

export type DomandaQuiz =
  | { id: string; tipo: 'nome'; nome: Nome; opzioni: string[]; corretta: number }
  | { id: string; tipo: 'verbo'; forma: string; divisa: string; verbo: VerboQuiz; opzioni: Analisi[]; corretta: number };

export const PERSONE = ['1ª sing.', '2ª sing.', '3ª sing.', '1ª plur.', '2ª plur.', '3ª plur.'];
export const etichetta = (a: Analisi) => `${PERSONE[a.persona]} · ${a.coniugazione === 'mista' ? 'coniug. mista' : `${a.coniugazione} coniug.`} · ${a.voce}`;
const stessa = (a: Analisi, b: Analisi) => a.persona === b.persona && a.coniugazione === b.coniugazione && a.voce === b.voce;

/** Coniugazioni che si confondono davvero con quella giusta. La mista non è mai proposta come «3ª» (alcuni libri la chiamano così). */
const VICINE: Record<Coniugazione, Coniugazione[]> = { '1ª': ['2ª'], '2ª': ['3ª', '1ª'], '3ª': ['2ª', '4ª'], '4ª': ['3ª', 'mista'], mista: ['4ª'] };

const piano = (t: string) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const parole = (t: string) => new Set(piano(t).split(/[\s,/]+/).filter((w) => w.length > 2));
const radice = (lemma: string) => piano(lemma.split(',')[0]);

/** Due significati si sovrappongono se condividono una parola, o se uno contiene il nome latino dell'altro (cura → «diligenza, cura»). */
export function sovrapposti(a: Nome, b: Nome) {
  const pa = parole(a.significato), pb = parole(b.significato);
  return [...pa].some((w) => pb.has(w)) || pb.has(radice(a.lemma)) || pa.has(radice(b.lemma));
}

export function domandaNome(nome: Nome, tutti: readonly Nome[], trappole: readonly string[][], rnd = Math.random): DomandaQuiz {
  const ok = (x: Nome) => x.lemma !== nome.lemma && !x.proprio && !sovrapposti(nome, x);
  const trappola = trappole.filter((t) => t.includes(nome.lemma)).flatMap((t) => t.filter((l) => l !== nome.lemma));
  const scelte: Nome[] = shuffle(tutti.filter((x) => trappola.includes(x.lemma) && ok(x)), rnd).slice(0, 1);
  for (const x of shuffle(tutti.filter(ok), rnd)) {
    if (scelte.length === 2) break;
    if (!scelte.includes(x) && !scelte.some((y) => sovrapposti(x, y))) scelte.push(x);
  }
  const opzioni = shuffle([nome.significato, ...scelte.map((x) => x.significato)], rnd);
  return { id: `n:${nome.lemma}`, tipo: 'nome', nome, opzioni, corretta: opzioni.indexOf(nome.significato) };
}

/** Tre analisi: la giusta e due che cambiano un solo elemento (persona, coniugazione o voce). */
export function domandaVerbo(verbo: VerboQuiz, voce: Voce, persona: number, rnd = Math.random): DomandaQuiz {
  const giusta: Analisi = { persona, coniugazione: verbo.coniugazione, voce };
  const altraPersona = [persona < 3 ? persona + 3 : persona - 3, persona % 3 === 2 ? persona - 1 : persona + 1];
  const candidati: Analisi[][] = [
    altraPersona.map((p) => ({ ...giusta, persona: p })),
    [{ ...giusta, voce: voce === 'attivo' ? 'passivo' : 'attivo' }],
    VICINE[verbo.coniugazione].map((c) => ({ ...giusta, coniugazione: c })),
  ];
  // Prima un candidato da due tipi diversi, così le opzioni restano simili ma non uguali.
  const [a, b] = shuffle(candidati, rnd);
  const distrattori = [shuffle(a, rnd)[0], shuffle(b, rnd)[0]];
  const opzioni = shuffle([giusta, ...distrattori], rnd);
  const divisa = verbo[voce][persona];
  return { id: `v:${divisa}`, tipo: 'verbo', forma: divisa.replace('-', ''), divisa, verbo, opzioni, corretta: opzioni.findIndex((o) => stessa(o, giusta)) };
}

export type Filtro = 'tutto' | 'nomi' | 'verbi';

/** Tutte le domande possibili, come chiavi da cui generare la domanda al momento (le opzioni cambiano a ogni giro). */
export function chiavi(nomi: readonly Nome[], verbi: readonly VerboQuiz[], filtro: Filtro) {
  const n = filtro === 'verbi' ? [] : nomi.filter((x) => !x.proprio).map((nome) => ({ id: `n:${nome.lemma}`, nome }));
  const v = filtro === 'nomi' ? [] : verbi.flatMap((verbo) => (['attivo', 'passivo'] as Voce[]).flatMap((voce) =>
    verbo[voce].map((f, persona) => ({ id: `v:${f}`, verbo, voce, persona }))));
  return { nomi: n, verbi: v };
}

/** Un giro misto: metà nomi e metà verbi (se ce ne sono abbastanza), poi mescolati. */
export function creaGiro(
  pool: ReturnType<typeof chiavi>, n: number, tutti: readonly Nome[], trappole: readonly string[][], rnd = Math.random,
): DomandaQuiz[] {
  const metaNomi = pool.verbi.length ? Math.min(pool.nomi.length, Math.ceil(n / 2)) : n;
  const kn = shuffle(pool.nomi, rnd).slice(0, metaNomi);
  const kv = shuffle(pool.verbi, rnd).slice(0, n - kn.length);
  const extra = shuffle(pool.nomi, rnd).filter((x) => !kn.includes(x)).slice(0, n - kn.length - kv.length);
  return shuffle([
    ...[...kn, ...extra].map((k) => domandaNome(k.nome, tutti, trappole, rnd)),
    ...kv.map((k) => domandaVerbo(k.verbo, k.voce, k.persona, rnd)),
  ], rnd);
}
