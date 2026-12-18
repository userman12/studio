import { describe, expect, it } from 'vitest';
import data from './data/latino.json';
import { chiavi, creaGiro, domandaNome, domandaVerbo, etichetta, sovrapposti, type Nome, type VerboQuiz } from './latinoLogic';

const NOMI = data.lessico.nomi as Nome[];
const TRAPPOLE = data.lessico.trappole;
const VERBI = data.temi.flatMap((t) => (t.verbi ?? []).map((v) => ({ ...v, coniugazione: (t as { coniugazione?: string }).coniugazione }))) as VerboQuiz[];

describe('domande sui nomi', () => {
  for (const nome of NOMI.filter((x) => !x.proprio)) {
    it(nome.lemma, () => {
      for (let i = 0; i < 30; i++) {
        const d = domandaNome(nome, NOMI, TRAPPOLE);
        if (d.tipo !== 'nome') throw new Error();
        expect(d.opzioni).toHaveLength(3);
        expect(new Set(d.opzioni).size).toBe(3);
        expect(d.opzioni[d.corretta]).toBe(nome.significato);
        const altri = d.opzioni.filter((_, k) => k !== d.corretta).map((s) => NOMI.find((x) => x.significato === s)!);
        for (const x of altri) expect(sovrapposti(nome, x), `${nome.lemma} / ${x.lemma}`).toBe(false);
      }
    });
  }
  it('cura non ha «diligenza, cura» tra i distrattori', () => {
    const cura = NOMI.find((x) => x.lemma === 'cura, -ae')!;
    for (let i = 0; i < 50; i++) expect(domandaNome(cura, NOMI, TRAPPOLE).opzioni).not.toContain('diligenza, cura');
  });
});

describe('domande sui verbi', () => {
  it('ogni coniugazione ha la sua etichetta', () => expect(VERBI.every((v) => v.coniugazione)).toBe(true));
  for (const v of VERBI) for (const voce of ['attivo', 'passivo'] as const) for (let p = 0; p < 6; p++) {
    it(v[voce][p], () => {
      for (let i = 0; i < 20; i++) {
        const d = domandaVerbo(v, voce, p);
        if (d.tipo !== 'verbo') throw new Error();
        const et = d.opzioni.map(etichetta);
        expect(new Set(et).size).toBe(3);
        expect(d.opzioni[d.corretta]).toEqual({ persona: p, coniugazione: v.coniugazione, voce });
        // Ogni distrattore cambia esattamente un elemento.
        d.opzioni.forEach((o, k) => {
          if (k === d.corretta) return;
          const diff = [o.persona !== p, o.coniugazione !== v.coniugazione, o.voce !== voce].filter(Boolean).length;
          expect(diff).toBe(1);
          expect(v.coniugazione === 'mista' && o.coniugazione === '3ª').toBe(false);
        });
      }
    });
  }
});

describe('giro misto', () => {
  it('10 domande: 5 nomi e 5 verbi, senza doppioni', () => {
    const g = creaGiro(chiavi(NOMI, VERBI, 'tutto'), 10, NOMI, TRAPPOLE);
    expect(g).toHaveLength(10);
    expect(g.filter((d) => d.tipo === 'nome')).toHaveLength(5);
    expect(new Set(g.map((d) => d.id)).size).toBe(10);
  });
  it('solo nomi esclude i nomi propri', () => {
    const c = chiavi(NOMI, VERBI, 'nomi');
    expect(c.verbi).toHaveLength(0);
    expect(c.nomi.some((k) => k.nome.proprio)).toBe(false);
  });
  it('le forme verbali sono tutte diverse', () => {
    const ids = chiavi(NOMI, VERBI, 'verbi').verbi.map((k) => k.id);
    expect(new Set(ids).size).toBe(ids.length);
  });
});
