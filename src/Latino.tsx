// Latino: sezione in italiano, solo teoria (presente indicativo). Distinta da Latin.tsx, che è in spagnolo.
import data from './data/latino.json';
import { Md } from './App';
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
type Tema = { id: string; titolo: string; testo?: string[]; verbi?: Verbo[]; tabelle?: Tabella[] };
export const LATINO = data as { id: string; nombre: string; fonte: string; temi: Tema[] };
export const VERBI_LATINO = LATINO.temi.flatMap((t) => t.verbi ?? []);

const PERSONE = ['1ª sing.', '2ª sing.', '3ª sing.', '1ª plur.', '2ª plur.', '3ª plur.'];

export function Latino() {
  return (
    <div className={s.latin} lang="it">
      <h1 className={s.pageTitle}><mark className={s.hl}>Latino</mark></h1>
      <p className={`${s.small} ${s.muted}`}>Presente indicativo, attivo e passivo</p>
      <div className={s.stack}>
        {LATINO.temi.map((t) => (
          <details key={t.id} className={s.tema}>
            <summary className={s.temaSummary}>{t.titolo}{t.verbi && <span className={s.count}>{t.verbi.length}</span>}</summary>
            <div className={s.latinoCorpo}>
              {t.testo?.map((p) => <p key={p}><Md text={p} /></p>)}
              {t.tabelle?.map((x) => <TabellaSemplice key={x.titolo} t={x} />)}
              {t.verbi?.map((v) => <TabellaVerbo key={v.lemma} v={v} />)}
            </div>
          </details>
        ))}
      </div>
      <p className={s.fuente}>{LATINO.fonte}</p>
    </div>
  );
}

function TabellaSemplice({ t }: { t: Tabella }) {
  return (
    <section>
      <h3>{t.titolo}</h3>
      <table className={s.table}>
        <thead><tr>{t.colonne.map((c) => <th key={c} scope="col">{c}</th>)}</tr></thead>
        <tbody>{t.righe.map((r) => <tr key={r[0]}>{r.map((c, i) => <td key={i}>{c}</td>)}</tr>)}</tbody>
      </table>
    </section>
  );
}

function TabellaVerbo({ v }: { v: Verbo }) {
  return (
    <section>
      <h3><span lang="la">{v.lemma}</span> <span className={s.latinoTrad}>= {v.traduzione}</span></h3>
      <table className={s.table}>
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
