// Storia: sezione tutta in italiano (Teoria, Quiz, Domande aperte). Il resto dell'app è in spagnolo.
import { useEffect, useMemo, useRef, useState } from 'react';
import { NavLink, Outlet } from 'react-router-dom';
import data from './data/storia.json';
import type { Materia, Pregunta } from './types';
import { Md } from './App';
import { leer, useProgreso } from './store';
import { calcularResultado, crearSesion, esCorrecta, mejorPuntuacion, registrarRespuesta, type ItemSesion } from './quizLogic';
import s from './ui.module.css';

type Aperta = { id: string; temaId: string; domanda: string; risposta: string; fuente: string };
export const STORIA = data as unknown as Materia & { aperte: Aperta[] };
const TEMI = [...STORIA.temas].sort((a, b) => a.orden - b.orden);
const titoloTema = (id: string) => STORIA.temas.find((t) => t.id === id)?.titulo ?? id;
const plano = (t: string) => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\*\*/g, '');

export const migliorStoria = () => mejorPuntuacion(leer('storia').historial);

export function Storia() {
  const tab = ({ isActive }: { isActive: boolean }) => (isActive ? s.tabActive : s.tab);
  return (
    <div className={s.storia}>
      <h1 className={s.pageTitle}><mark className={s.hl}>Storia</mark></h1>
      <p className={`${s.small} ${s.muted}`}>Mesopotamia ed Egitto antico</p>
      <nav className={s.tabs3} aria-label="Sezioni">
        <NavLink to="teoria" className={tab}>Teoria</NavLink>
        <NavLink to="quiz" className={tab}>Quiz</NavLink>
        <NavLink to="aperte" className={tab}>Domande aperte</NavLink>
      </nav>
      <Outlet />
    </div>
  );
}

function SceltaTema({ value, onChange }: { value: string; onChange: (v: string) => void }) {
  return (
    <label className={s.field}>
      Argomento
      <select className={s.select} value={value} onChange={(e) => onChange(e.target.value)}>
        <option value="">Tutti gli argomenti</option>
        {TEMI.map((t) => <option key={t.id} value={t.id}>{t.titulo}</option>)}
      </select>
    </label>
  );
}

export function Teoria() {
  const [q, setQ] = useState('');
  const term = plano(q.trim());
  const gruppi = TEMI.map((t) => ({
    tema: t,
    punti: STORIA.puntosClave.filter((p) => p.temaId === t.id && (!term || plano(p.texto).includes(term) || plano(t.titulo).includes(term))),
  })).filter((g) => g.punti.length);
  return (
    <div className={s.stack}>
      <label className={s.field}>
        Cerca nella teoria
        <input className={s.input} type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Es.: ziqqurat, Hammurabi, Nefertiti…" />
      </label>
      {gruppi.length === 0 && <div className={s.empty}><p>Nessun punto contiene «{q}». Prova un'altra parola.</p></div>}
      {gruppi.map(({ tema, punti }) => (
        <details key={tema.id + (term ? ':q' : '')} className={s.tema} open={!!term}>
          <summary className={s.temaSummary}>{tema.titulo}<span className={s.count}>{punti.length}</span></summary>
          <ul className={s.points}>
            {punti.map((p) => <li key={p.id} className={s.point}><Md text={p.texto} /><div className={s.fuente}>{p.fuente}</div></li>)}
          </ul>
        </details>
      ))}
    </div>
  );
}

type Sessione = { items: ItemSesion[]; risposte: (number | null)[]; idx: number };

export function Quiz() {
  const [prog, update] = useProgreso('storia');
  const [temaId, setTemaId] = useState('');
  const [soloErrori, setSoloErrori] = useState(false);
  const [ses, setSes] = useState<Sessione | null>(null);
  const [fine, setFine] = useState<Sessione | null>(null);
  const pool = STORIA.preguntas.filter((q) => (!temaId || q.temaId === temaId) && (!soloErrori || q.id in prog.errores));
  const migliore = mejorPuntuacion(prog.historial);

  const inizia = () => {
    const items = crearSesion(pool, 'todas');
    setFine(null);
    setSes({ items, risposte: items.map(() => null), idx: 0 });
  };

  if (ses) {
    const it = ses.items[ses.idx];
    const scelta = ses.risposte[ses.idx];
    const rispondi = (k: number) => {
      if (scelta != null) return;
      update((prev) => ({ ...prev, errores: registrarRespuesta(prev.errores, it.pregunta.id, esCorrecta(it, k)) }));
      setSes({ ...ses, risposte: ses.risposte.map((r, i) => (i === ses.idx ? k : r)) });
    };
    const avanti = () => {
      if (ses.idx < ses.items.length - 1) return setSes({ ...ses, idx: ses.idx + 1 });
      const r = calcularResultado(ses.items, ses.risposte);
      update((prev) => ({ ...prev, historial: [...prev.historial, { fecha: new Date().toISOString(), modo: 'practica', correctas: r.correctas, total: r.total }] }));
      setFine(ses);
      setSes(null);
    };
    return <Domanda key={ses.idx} it={it} scelta={scelta} n={ses.idx + 1} tot={ses.items.length} ultima={ses.idx === ses.items.length - 1}
      onRispondi={rispondi} onAvanti={avanti} onEsci={() => { if (confirm('Uscire dal quiz? Questo tentativo non verrà salvato.')) setSes(null); }} />;
  }

  if (fine) return <Risultato ses={fine} onRiprova={inizia} onIndietro={() => setFine(null)} />;

  return (
    <div className={s.stack}>
      <p className={`${s.small} ${s.muted}`}>{STORIA.preguntas.length} domande a scelta multipla. Dopo ogni risposta vedi subito se è giusta e perché.{migliore != null && ` Il tuo miglior risultato: ${migliore}%.`}</p>
      <div className={s.row}>
        <SceltaTema value={temaId} onChange={setTemaId} />
        <label className={s.check}><input type="checkbox" checked={soloErrori} onChange={(e) => setSoloErrori(e.target.checked)} /> Solo quelle sbagliate</label>
      </div>
      {pool.length === 0
        ? <div className={s.empty}><p>{soloErrori ? 'Nessuna domanda sbagliata da ripassare. Bravo!' : 'Nessuna domanda per questo argomento.'}</p></div>
        : <button type="button" className={s.btnPrimary} onClick={inizia}>Inizia · {pool.length} domande</button>}
      <p className={`${s.small} ${s.muted}`}>Una domanda sbagliata esce da «Solo quelle sbagliate» dopo 2 risposte giuste di fila.</p>
    </div>
  );
}

function Domanda({ it, scelta, n, tot, ultima, onRispondi, onAvanti, onEsci }: {
  it: ItemSesion; scelta: number | null; n: number; tot: number; ultima: boolean;
  onRispondi: (k: number) => void; onAvanti: () => void; onEsci: () => void;
}) {
  const titolo = useRef<HTMLHeadingElement>(null);
  useEffect(() => { titolo.current?.focus(); }, []);
  const q: Pregunta = it.pregunta;
  const giusta = it.orden.indexOf(q.correcta);
  const ok = scelta != null && esCorrecta(it, scelta);
  const classe = (k: number) => (scelta == null ? s.answer : k === giusta ? s.answerRight : k === scelta ? s.answerWrong : s.answer);
  return (
    <div className={s.stack}>
      <div className={s.progress} aria-hidden="true"><div className={s.barFill} style={{ width: `${(100 * (n - 1)) / tot}%` }} /></div>
      <div className={s.qMeta}><span>{titoloTema(q.temaId)}</span><span>{n} / {tot}</span></div>
      <h2 ref={titolo} tabIndex={-1} className={s.qText}>{q.enunciado}</h2>
      <ul className={s.answers} aria-label="Risposte">
        {it.orden.map((orig, k) => (
          <li key={k}>
            <button type="button" className={classe(k)} disabled={scelta != null} onClick={() => onRispondi(k)}>
              <span className={s.letter}>{'ABCD'[k]}</span><span>{q.opciones[orig]}</span>
            </button>
          </li>
        ))}
      </ul>
      {scelta != null && (
        <div className={`${s.card} ${ok ? s.feedback : s.feedbackBad}`} role="status">
          <p className={s.verdict} style={{ margin: 0, color: ok ? 'var(--ok)' : 'var(--bad)' }}>{ok ? 'Giusto!' : `Sbagliato. La risposta giusta è la ${'ABCD'[giusta]}.`}</p>
          <p>{q.explicacion}</p>
          <div className={s.fuente}>{q.fuente}</div>
        </div>
      )}
      <div className={s.row}>
        <button type="button" className={s.btn} onClick={onEsci}>Esci</button>
        <span className={s.spacer} />
        <button type="button" className={s.btnPrimary} disabled={scelta == null} onClick={onAvanti}>{ultima ? 'Vedi risultato' : 'Avanti'}</button>
      </div>
    </div>
  );
}

function Risultato({ ses, onRiprova, onIndietro }: { ses: Sessione; onRiprova: () => void; onIndietro: () => void }) {
  const r = calcularResultado(ses.items, ses.risposte);
  return (
    <div className={s.stack}>
      <div className={s.card}>
        <div className={s.score}>{r.porcentaje}%</div>
        <p style={{ margin: '8px 0 0' }}>{r.correctas} risposte giuste su {r.total}</p>
      </div>
      {r.falladas.length > 0 && (
        <div className={s.card}>
          <h3 style={{ marginBottom: 12 }}>Da ripassare</h3>
          <ol className={s.stack} style={{ paddingLeft: 20, margin: 0 }}>
            {r.falladas.map((q) => (
              <li key={q.id}>
                <strong>{q.enunciado}</strong>
                <div>Risposta giusta: <mark className={s.hl}>{q.opciones[q.correcta]}</mark></div>
                <div className={s.muted}>{q.explicacion}</div>
              </li>
            ))}
          </ol>
        </div>
      )}
      <div className={s.row}>
        <button type="button" className={s.btn} onClick={onIndietro}>Cambia argomento</button>
        <span className={s.spacer} />
        <button type="button" className={s.btnPrimary} onClick={onRiprova}>Rifai</button>
      </div>
    </div>
  );
}

export function Aperte() {
  const [temaId, setTemaId] = useState('');
  const lista = useMemo(() => STORIA.aperte.filter((a) => !temaId || a.temaId === temaId), [temaId]);
  return (
    <div className={s.stack}>
      <p className={`${s.small} ${s.muted}`}>Prova a rispondere a voce o per iscritto, poi tocca «Mostra la risposta» per controllare.</p>
      <SceltaTema value={temaId} onChange={setTemaId} />
      <ol className={s.stack} style={{ paddingLeft: 0, margin: 0, listStyle: 'none' }}>
        {lista.map((a) => (
          <li key={a.id} className={s.card}>
            <div className={s.qMeta}><span>{titoloTema(a.temaId)}</span><span>{STORIA.aperte.indexOf(a) + 1} / {STORIA.aperte.length}</span></div>
            <p className={s.aperta}>{a.domanda}</p>
            <details>
              <summary className={s.mostra}>Mostra la risposta</summary>
              <p>{a.risposta}</p>
              <div className={s.fuente}>{a.fuente}</div>
            </details>
          </li>
        ))}
      </ol>
    </div>
  );
}
