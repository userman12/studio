// Latino: sezione in italiano (Teoria + Quiz). Distinta da Latin.tsx, che è in spagnolo.
import { useEffect, useMemo, useRef, useState } from 'react';
import { NavLink, Outlet } from 'react-router-dom';
import data from './data/latino.json';
import { Md } from './App';
import { leer, useProgreso, vacio } from './store';
import { mejorPuntuacion, registrarRespuesta } from './quizLogic';
import { chiavi, creaGiro, etichetta, PERSONE, type Complemento, type Coniugazione, type DomandaQuiz, type FraseComplemento, type Filtro, type Nome, type VerboQuiz } from './latinoLogic';
import s from './ui.module.css';

type Verbo = {
  lemma: string; traduzione: string;
  /** Sei forme, dalla 1ª singolare alla 3ª plurale. */
  attivo: string[]; passivo: string[];
  tradAttivo?: string[]; tradPassivo?: string[];
  /** Indici delle persone segnate con l'asterisco. */
  eccezioni?: number[];
};
type Tabella = { titolo: string; colonne: string[]; righe: string[][] };
type Frase = { latino: string; traduzione: string; analisi: string[] };
type Tema = {
  id: string; gruppo: string; titolo: string; coniugazione?: Coniugazione;
  testo?: string[]; verbi?: Verbo[]; tabelle?: Tabella[]; frasi?: Frase[];
  lessico?: 'nomi' | 'genere' | 'aggettivi';
};
type Dati = {
  id: string; nombre: string; fonte: string; gruppi: { id: string; titolo: string }[]; temi: Tema[];
  complementi: Complemento[]; frasiComplementi: FraseComplemento[];
  lessico: { nomi: Nome[]; aggettivi: { lemma: string; significato: string }[]; trappole: string[][] };
};
export const LATINO = data as unknown as Dati;
export const VERBI_LATINO: VerboQuiz[] = LATINO.temi.flatMap((t) => (t.verbi ?? []).map((v) => ({ ...v, coniugazione: t.coniugazione! })));
const NOMI = LATINO.lessico.nomi;
export const migliorLatino = () => mejorPuntuacion(leer('latino').historial);

export function Latino() {
  const tab = ({ isActive }: { isActive: boolean }) => (isActive ? s.tabActive : s.tab);
  return (
    <div className={s.latin} lang="it">
      <h1 className={s.pageTitle}><mark className={s.hl}>{LATINO.nombre}</mark></h1>
      <p className={`${s.small} ${s.muted}`}>Presente indicativo e prima declinazione</p>
      <nav className={s.tabs2} aria-label="Sezioni">
        <NavLink to="teoria" className={tab}>Teoria</NavLink>
        <NavLink to="quiz" className={tab}>Quiz</NavLink>
      </nav>
      <Outlet />
    </div>
  );
}

export function TeoriaLatino() {
  return (
    <div className={s.stack}>
      {LATINO.gruppi.map((g) => (
        <section key={g.id} className={s.stack}>
          <h2 className={s.latinoGruppo}>{g.titolo}</h2>
          {LATINO.temi.filter((t) => t.gruppo === g.id).map((t) => (
            <details key={t.id} className={s.tema}>
              <summary className={s.temaSummary}>{t.titolo}{t.verbi && <span className={s.count}>{t.verbi.length}</span>}</summary>
              <div className={s.latinoCorpo}>
                {t.testo?.map((p) => <p key={p}><Md text={p} /></p>)}
                {t.tabelle?.map((x) => <TabellaSemplice key={x.titolo} t={x} />)}
                {t.verbi?.map((v) => <TabellaVerbo key={v.lemma} v={v} />)}
                {t.lessico && <Lessico quale={t.lessico} />}
                {t.frasi && <Frasi frasi={t.frasi} />}
              </div>
            </details>
          ))}
        </section>
      ))}
      <p className={s.fuente}>{LATINO.fonte}</p>
    </div>
  );
}

function TabellaSemplice({ t }: { t: Tabella }) {
  return (
    <section>
      <h3>{t.titolo}</h3>
      <div className={s.latinoScorre}><table className={s.table}>
        <thead><tr>{t.colonne.map((c) => <th key={c} scope="col">{c}</th>)}</tr></thead>
        <tbody>{t.righe.map((r, j) => <tr key={j}>{r.map((c, i) => <td key={i}>{c}</td>)}</tr>)}</tbody>
      </table></div>
    </section>
  );
}

function TabellaVerbo({ v }: { v: Verbo }) {
  return (
    <section>
      <h3><span lang="la">{v.lemma}</span> <span className={s.latinoTrad}>= {v.traduzione}</span></h3>
      <table className={`${s.table} ${s.latinoVerbo}`}>
        <thead><tr><th scope="col">Persona</th><th scope="col">Attivo</th><th scope="col">Passivo</th></tr></thead>
        <tbody>
          {PERSONE.map((p, i) => (
            <tr key={p}>
              <th scope="row">{p}{v.eccezioni?.includes(i) && ' *'}</th>
              <td><span lang="la">{v.attivo[i]}</span>{v.tradAttivo && <small className={s.latinoForma}>{v.tradAttivo[i]}</small>}</td>
              <td><span lang="la">{v.passivo[i]}</span>{v.tradPassivo && <small className={s.latinoForma}>{v.tradPassivo[i]}</small>}</td>
            </tr>
          ))}
        </tbody>
      </table>
      {v.eccezioni && <p className={`${s.small} ${s.muted}`}>* = eccezione</p>}
    </section>
  );
}

function ElencoParole({ titolo, voci }: { titolo: string; voci: { lemma: string; significato: string }[] }) {
  return (
    <section>
      <h3>{titolo} <span className={s.latinoTrad}>({voci.length})</span></h3>
      <table className={`${s.table} ${s.latinoLessico}`}>
        <tbody>{voci.map((x) => <tr key={x.lemma}><td lang="la">{x.lemma}</td><td>{x.significato}</td></tr>)}</tbody>
      </table>
    </section>
  );
}

function Lessico({ quale }: { quale: 'nomi' | 'genere' | 'aggettivi' }) {
  if (quale === 'aggettivi') return <ElencoParole titolo="Aggettivi del lessico di base" voci={LATINO.lessico.aggettivi} />;
  if (quale === 'genere') return (
    <>
      <ElencoParole titolo="Nomi maschili" voci={NOMI.filter((x) => x.tipo === 'm')} />
      <ElencoParole titolo="Solo plurali o con significato diverso al plurale" voci={NOMI.filter((x) => x.tipo === 'plurale')} />
    </>
  );
  return <ElencoParole titolo="Nomi femminili" voci={NOMI.filter((x) => x.tipo === 'f')} />;
}

function Frasi({ frasi }: { frasi: Frase[] }) {
  return (
    <ol className={s.latinoFrasi}>
      {frasi.map((f) => (
        <li key={f.latino}>
          <p className={s.aperta} lang="la">{f.latino}</p>
          <details>
            <summary className={s.mostra}>Mostra traduzione e analisi</summary>
            <p><strong>{f.traduzione}</strong></p>
            <ul className={s.latinoAnalisi}>{f.analisi.map((a) => <li key={a}>{a}</li>)}</ul>
          </details>
        </li>
      ))}
    </ol>
  );
}

/* ---------------- Quiz ---------------- */

const DIMENSIONI = [10, 20, 30] as const;
type Giro = { domande: DomandaQuiz[]; risposte: (number | null)[]; idx: number };

export function QuizLatino() {
  const [prog, update] = useProgreso('latino');
  const [n, setN] = useState<(typeof DIMENSIONI)[number]>(10);
  const [filtro, setFiltro] = useState<Filtro>('tutto');
  const [soloErrori, setSoloErrori] = useState(false);
  const [giro, setGiro] = useState<Giro | null>(null);
  const [fine, setFine] = useState<Giro | null>(null);

  const tutte = useMemo(() => chiavi(NOMI, VERBI_LATINO, LATINO.frasiComplementi, filtro), [filtro]);
  const pool = useMemo(() => (soloErrori
    ? { nomi: tutte.nomi.filter((k) => k.id in prog.errores), verbi: tutte.verbi.filter((k) => k.id in prog.errores), complementi: tutte.complementi.filter((k) => k.id in prog.errores) }
    : tutte), [tutte, soloErrori, prog.errores]);
  const disponibili = pool.nomi.length + pool.verbi.length + pool.complementi.length;
  const nErrori = [...tutte.nomi, ...tutte.verbi, ...tutte.complementi].filter((k) => k.id in prog.errores).length;
  const migliore = mejorPuntuacion(prog.historial);

  const inizia = () => {
    if (!disponibili) return;
    const domande = creaGiro(pool, Math.min(n, disponibili), NOMI, LATINO.lessico.trappole, LATINO.complementi);
    setFine(null);
    setGiro({ domande, risposte: domande.map(() => null), idx: 0 });
  };

  if (giro) {
    const d = giro.domande[giro.idx];
    const scelta = giro.risposte[giro.idx];
    const ultima = giro.idx === giro.domande.length - 1;
    const rispondi = (k: number) => {
      if (scelta != null) return;
      update((prev) => ({ ...prev, errores: registrarRespuesta(prev.errores, d.id, k === d.corretta) }));
      setGiro({ ...giro, risposte: giro.risposte.map((r, i) => (i === giro.idx ? k : r)) });
    };
    const avanti = () => {
      if (!ultima) return setGiro({ ...giro, idx: giro.idx + 1 });
      const corrette = giro.domande.filter((x, i) => giro.risposte[i] === x.corretta).length;
      update((prev) => ({ ...prev, historial: [...prev.historial, { fecha: new Date().toISOString(), modo: soloErrori ? 'repaso' : 'practica', correctas: corrette, total: giro.domande.length }] }));
      setFine(giro);
      setGiro(null);
    };
    return <Domanda key={giro.idx} d={d} scelta={scelta} n={giro.idx + 1} tot={giro.domande.length} ultima={ultima}
      onRispondi={rispondi} onAvanti={avanti} onEsci={() => { if (confirm('Uscire dal quiz? Questo giro non verrà salvato.')) setGiro(null); }} />;
  }

  if (fine) {
    const sbagliate = fine.domande.filter((x, i) => fine.risposte[i] !== x.corretta);
    const giuste = fine.domande.length - sbagliate.length;
    return (
      <div className={s.stack}>
        <div className={s.card}>
          <div className={s.score}>{Math.round((100 * giuste) / fine.domande.length)}%</div>
          <p style={{ margin: '8px 0 0' }}>{giuste} risposte giuste su {fine.domande.length}</p>
        </div>
        {sbagliate.length > 0 && (
          <div className={s.card}>
            <h3 style={{ marginBottom: 12 }}>Da ripassare</h3>
            <ul className={s.stack} style={{ margin: 0, paddingLeft: 20 }}>
              {sbagliate.map((x) => <li key={x.id}><Soluzione d={x} /></li>)}
            </ul>
          </div>
        )}
        <div className={s.row}>
          <button type="button" className={s.btn} onClick={() => setFine(null)}>Cambia opzioni</button>
          <span className={s.spacer} />
          <button type="button" className={s.btnPrimary} onClick={inizia} disabled={!disponibili}>Un altro giro</button>
        </div>
      </div>
    );
  }

  return (
    <div className={s.stack}>
      <p style={{ margin: 0 }}>Tre tipi di domanda mescolati: il <strong>significato</strong> di un nome della 1ª declinazione, l'<strong>analisi</strong> di un verbo (persona, coniugazione, attivo o passivo) e il <strong>complemento</strong> evidenziato in una frase. Tre opzioni, una sola giusta.</p>
      <div className={s.row}>
        <label className={s.field}>
          Domande
          <select className={s.select} value={filtro} onChange={(e) => setFiltro(e.target.value as Filtro)}>
            <option value="tutto">Nomi, verbi e complementi</option>
            <option value="nomi">Solo nomi</option>
            <option value="verbi">Solo verbi</option>
            <option value="complementi">Solo complementi</option>
          </select>
        </label>
        <label className={s.field}>
          Quante
          <select className={s.select} value={n} onChange={(e) => setN(Number(e.target.value) as 10 | 20 | 30)}>
            {DIMENSIONI.map((x) => <option key={x} value={x}>{x}</option>)}
          </select>
        </label>
      </div>
      <label className={s.check}><input type="checkbox" checked={soloErrori} onChange={(e) => setSoloErrori(e.target.checked)} /> Solo quelle sbagliate ({nErrori})</label>
      {disponibili === 0
        ? <div className={s.empty}><p>Nessuna domanda sbagliata da ripassare.</p><button type="button" className={s.btn} onClick={() => setSoloErrori(false)}>Tutte le domande</button></div>
        : <button type="button" className={s.btnPrimary} onClick={inizia}>Inizia · {Math.min(n, disponibili)} domande</button>}
      <p className={`${s.small} ${s.muted}`}>Le opzioni cambiano a ogni giro. Una domanda sbagliata esce da «Solo quelle sbagliate» dopo 2 risposte giuste di fila.</p>
      <div className={s.card}>
        <h3 style={{ marginBottom: 8 }}>Il tuo progresso</h3>
        <p className={s.muted} style={{ margin: 0 }}>Miglior giro: {migliore == null ? '—' : `${migliore}%`} · Giri finiti: {prog.historial.length} · Da ripassare: {nErrori}</p>
        {prog.historial.length > 0 && (
          <button type="button" className={s.btnDanger} style={{ marginTop: 12 }} onClick={() => { if (confirm('Cancellare il progresso del quiz di Latino? Non si può annullare.')) update(() => vacio()); }}>Azzera il progresso</button>
        )}
      </div>
    </div>
  );
}

/** Cosa mostrare dopo la risposta e nel riepilogo. */
function Soluzione({ d }: { d: DomandaQuiz }) {
  if (d.tipo === 'complemento') return (
    <><strong lang="la">{d.frase.parte}</strong>: {d.info.nome} ({d.info.costruzione}). <span className={s.muted}>«{d.frase.traduzione}»</span></>
  );
  if (d.tipo === 'nome') {
    const nota = d.nome.tipo === 'm' ? ' Nome maschile: vuole l\'aggettivo maschile.' : d.nome.tipo === 'plurale' ? ' Si usa al plurale (solo plurale o con significato diverso dal singolare).' : '';
    return <><strong lang="la">{d.nome.lemma}</strong> = {d.nome.significato}.{nota}</>;
  }
  return <><strong lang="la">{d.forma}</strong> ({d.divisa}): {etichetta(d.opzioni[d.corretta])}. Da <span lang="la">{d.verbo.lemma}</span> = {d.verbo.traduzione}.</>;
}

function Domanda({ d, scelta, n, tot, ultima, onRispondi, onAvanti, onEsci }: {
  d: DomandaQuiz; scelta: number | null; n: number; tot: number; ultima: boolean;
  onRispondi: (k: number) => void; onAvanti: () => void; onEsci: () => void;
}) {
  const titolo = useRef<HTMLHeadingElement>(null);
  useEffect(() => { titolo.current?.focus(); }, []);
  useEffect(() => {
    const onKey = (ev: KeyboardEvent) => {
      if (ev.metaKey || ev.ctrlKey || ev.altKey) return;
      const k = '123'.indexOf(ev.key);
      if (k >= 0) { ev.preventDefault(); onRispondi(k); }
      else if (ev.key === 'Enter' && scelta != null && !(ev.target as HTMLElement).closest('button')) { ev.preventDefault(); onAvanti(); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });
  const ok = scelta === d.corretta;
  const classe = (k: number) => (scelta == null ? s.answer : k === d.corretta ? s.answerRight : k === scelta ? s.answerWrong : s.answer);
  const testi = d.tipo === 'verbo' ? d.opzioni.map(etichetta) : d.opzioni;
  const meta = d.tipo === 'nome' ? 'Che cosa significa?' : d.tipo === 'verbo' ? 'Analizza la forma verbale' : 'Che complemento è la parte evidenziata?';
  return (
    <div className={s.stack}>
      <div className={s.progress} aria-hidden="true"><div className={s.barFill} style={{ width: `${(100 * (n - 1)) / tot}%` }} /></div>
      <div className={s.qMeta}><span>{meta}</span><span>{n} / {tot}</span></div>
      {d.tipo === 'complemento'
        ? <h2 ref={titolo} tabIndex={-1} className={s.latinoFrase} lang="la"><FraseEvidenziata f={d.frase} /></h2>
        : <h2 ref={titolo} tabIndex={-1} className={s.palabra} lang="la">{d.tipo === 'nome' ? d.nome.lemma : d.forma}</h2>}
      <ul className={s.answers} aria-label="Risposte">
        {testi.map((t, k) => (
          <li key={t}>
            <button type="button" className={classe(k)} disabled={scelta != null} onClick={() => onRispondi(k)}>
              <span className={s.letter}>{k + 1}</span><span>{t}</span>
            </button>
          </li>
        ))}
      </ul>
      {scelta != null && (
        <div className={`${s.card} ${ok ? s.feedback : s.feedbackBad}`} role="status">
          <p className={s.verdict} style={{ margin: 0, color: ok ? 'var(--ok)' : 'var(--bad)' }}>{ok ? 'Giusto!' : `Sbagliato: la risposta giusta è la ${d.corretta + 1}.`}</p>
          <p style={{ marginBottom: 0 }}><Soluzione d={d} /></p>
        </div>
      )}
      <div className={s.row}>
        <button type="button" className={s.btn} onClick={onEsci}>Esci</button>
        <span className={s.spacer} />
        <button type="button" className={s.btnPrimary} disabled={scelta == null} onClick={onAvanti}>{ultima ? 'Vedi risultato' : 'Avanti'}</button>
      </div>
      <p className={`${s.small} ${s.muted}`}>Tastiera: <span className={s.kbd}>1</span>–<span className={s.kbd}>3</span> per rispondere, <span className={s.kbd}>Enter</span> per andare avanti.</p>
    </div>
  );
}

function FraseEvidenziata({ f }: { f: FraseComplemento }) {
  const i = f.frase.indexOf(f.parte);
  return <>{f.frase.slice(0, i)}<mark className={s.hl}>{f.parte}</mark>{f.frase.slice(i + f.parte.length)}</>;
}
