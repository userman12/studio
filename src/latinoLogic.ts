// Logica pura del quiz di Latino (nomi della 1ª declinazione + analisi dei verbi). Niente React né storage, per i test.
import { shuffle } from './quizLogic';

export type Nome = { lemma: string; significato: string; tipo: 'f' | 'm' | 'plurale'; proprio?: boolean };
export type Coniugazione = '1ª' | '2ª' | '3ª' | '4ª' | 'mista';
export type Voce = 'attivo' | 'passivo';
export type VerboQuiz = { lemma: string; traduzione: string; coniugazione: Coniugazione; attivo: string[]; passivo: string[] };
export type Complemento = { nome: string; domanda: string; costruzione: string; esempio: string; traduzione: string; simili: string[] };
export type FraseComplemento = { frase: string; parte: string; complemento: string; traduzione: string };
export type Analisi = { persona: number; coniugazione: Coniugazione; voce: Voce };

export type DomandaQuiz =
  | { id: string; tipo: 'nome'; nome: Nome; opzioni: string[]; corretta: number }
  | { id: string; tipo: 'complemento'; frase: FraseComplemento; info: Complemento; opzioni: string[]; corretta: number }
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

/** La frase con la parte da analizzare; le opzioni sbagliate sono complementi che si confondono con quello giusto. */
export function domandaComplemento(frase: FraseComplemento, complementi: readonly Complemento[], rnd = Math.random): DomandaQuiz {
  const info = complementi.find((c) => c.nome === frase.complemento)!;
  const opzioni = shuffle([info.nome, ...shuffle(info.simili, rnd).slice(0, 2)], rnd);
  return { id: `c:${frase.frase}`, tipo: 'complemento', frase, info, opzioni, corretta: opzioni.indexOf(info.nome) };
}

export type Filtro = 'tutto' | 'nomi' | 'verbi' | 'complementi';

/** Tutte le domande possibili, come chiavi da cui generare la domanda al momento (le opzioni cambiano a ogni giro). */
export function chiavi(nomi: readonly Nome[], verbi: readonly VerboQuiz[], frasi: readonly FraseComplemento[], filtro: Filtro) {
  const tutto = filtro === 'tutto';
  const n = !tutto && filtro !== 'nomi' ? [] : nomi.filter((x) => !x.proprio).map((nome) => ({ id: `n:${nome.lemma}`, nome }));
  const v = !tutto && filtro !== 'verbi' ? [] : verbi.flatMap((verbo) => (['attivo', 'passivo'] as Voce[]).flatMap((voce) =>
    verbo[voce].map((f, persona) => ({ id: `v:${f}`, verbo, voce, persona }))));
  const c = !tutto && filtro !== 'complementi' ? [] : frasi.map((frase) => ({ id: `c:${frase.frase}`, frase }));
  return { nomi: n, verbi: v, complementi: c };
}

/** Un giro misto: le domande divise in parti uguali tra i tipi disponibili (il resto va ai tipi che ne hanno ancora), poi mescolate. */
export function creaGiro(
  pool: ReturnType<typeof chiavi>, n: number, tutti: readonly Nome[], trappole: readonly string[][], complementi: readonly Complemento[], rnd = Math.random,
): DomandaQuiz[] {
  const nomi = shuffle(pool.nomi, rnd), verbi = shuffle(pool.verbi, rnd), compl = shuffle(pool.complementi, rnd);
  const lunghezze = [nomi.length, verbi.length, compl.length];
  const quote = [0, 0, 0];
  for (let k = 0, giri = 0; k < n && giri < 3 * n + 3; giri++) {
    const g = giri % 3;
    if (quote[g] < lunghezze[g]) { quote[g]++; k++; }
  }
  return shuffle([
    ...nomi.slice(0, quote[0]).map((k) => domandaNome(k.nome, tutti, trappole, rnd)),
    ...verbi.slice(0, quote[1]).map((k) => domandaVerbo(k.verbo, k.voce, k.persona, rnd)),
    ...compl.slice(0, quote[2]).map((k) => domandaComplemento(k.frase, complementi, rnd)),
  ], rnd);
}
