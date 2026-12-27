"""Build a local, data-derived experiment landing page without raw data."""
from pathlib import Path
import html
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'outputs' / 'weight_experiments' / 'index.html'
WEIGHT = ROOT / 'outputs' / 'weight_training' / 'summary.json'
ASSOC = ROOT / 'outputs' / 'validation_fitted_weights_2026_12_27' / 'economic_associations.csv'

def build(include_local_links=True):
    data = json.loads(WEIGHT.read_text())
    assoc = pd.read_csv(ASSOC)
    w = data['final_weights_descriptive']
    labels = [('Instability', w['instability'], '#f26d6d'), ('Volatility premium', w['volatility_premium'], '#edb75b'), ('VIX', w['vix'], '#62cfc2')]
    bars = ''.join(f'<div class="bar"><div>{html.escape(name)} <b>{v*100:.2f}%</b></div><div class="track"><div style="width:{v*100:.3f}%;background:{color}"></div></div></div>' for name,v,color in labels)
    vals = data['results']
    maximum = max(max(r[k] for k in ('learned_mae','fixed_mae','past_rv_mae')) for r in vals)
    metrics = [('Fitted','learned_mae','#62cfc2'),('Earlier 40/40/20','fixed_mae','#f26d6d'),('Past volatility only','past_rv_mae','#edb75b')]
    grouped = ''.join('<div class="window"><strong>'+str(r['horizon'])+' days</strong>' + ''.join(f'<div class="measure"><span>{name}</span><div class="track"><div style="width:{r[k]/maximum*100:.1f}%;background:{color}"></div></div><b>{r[k]:.4f}</b></div>' for name,k,color in metrics)+'</div>' for r in vals)
    sub = assoc[(assoc.signal=='grps_reconstructed') & (assoc.horizon_days==21)]
    rows = ''.join(f'<tr><td>{html.escape(r.period)}</td><td>{r.coefficient_annualized_vol_per_sd:+.4f}</td><td>[{r.ci_low:+.4f}, {r.ci_high:+.4f}]</td></tr>' for r in sub.itertuples())
    links = ''.join(f'<a href="{model}_{h}d.html">{model.replace("_"," ").title()} · {h} day</a>' for h in (1,5,10,21) for model in ('original','past_volatility')) if include_local_links else ''
    link_section = f'<section><h2>Full local simulations</h2><p>Each page shows optimizer starts, bootstrap refits, jackknife, permutation, Sobol, and held-out paths.</p><div class="links">{links}</div></section>' if include_local_links else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Goldstein · Weight Experiments</title>
<style>:root{{--bg:#0b0e13;--panel:#161c24;--text:#e7edf2;--muted:#aebbc6;--line:#34414e}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,sans-serif}}main{{max-width:1080px;margin:auto;padding:50px 22px 100px}}h1{{font-size:clamp(34px,5vw,58px);line-height:1.1;margin:8px 0}}h2{{margin:0 0 16px}}p{{color:var(--muted)}}.kicker{{color:#62cfc2;text-transform:uppercase;letter-spacing:.16em;font-size:12px}}section{{background:var(--panel);padding:28px;margin:22px 0;border:1px solid var(--line);border-radius:12px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px}}.grid section{{margin:0}}.bar{{margin:18px 0}}.bar>div:first-child{{display:flex;justify-content:space-between}}.track{{background:#29323b;height:17px;border-radius:4px;overflow:hidden}}.track>div{{height:100%}}.window{{padding:15px 0;border-top:1px solid var(--line)}}.measure{{display:grid;grid-template-columns:150px 1fr 55px;gap:12px;align-items:center;font-size:12px;margin:7px 0}}.measure .track{{height:12px}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}td,th{{padding:10px;border-bottom:1px solid var(--line);text-align:left}}.links{{display:flex;flex-wrap:wrap;gap:9px}}a{{padding:8px 12px;background:#253842;color:#91e0d6;text-decoration:none;border-radius:6px}}.caution{{border-left:4px solid #edb75b;padding:10px 18px;background:#282318}}@media(max-width:600px){{.measure{{grid-template-columns:110px 1fr 48px}}section{{padding:18px}}}}</style></head><body><main>
<div class="kicker">Project Goldstein · December 2026</div><h1>What the weights actually show</h1><p>Research purpose: evidence of measurement validity and economic association. Data through December 24, 2026. The fitted weights came from a 21-day ETF volatility objective across 12 regions.</p>
<div class="grid"><section><h2>Fitted production weights</h2>{bars}<p>Nonnegative weights sum to 100%. The event-based instability term was optimized to zero.</p></section><section><h2>Held-out prediction error</h2>{grouped}<p>Lower MAE is better. Past volatility alone performed better at 5, 10, and 21 days. The 1-day fitted improvement interval includes zero.</p></section></div>
<section><h2>Adjusted economic association</h2><table><thead><tr><th>Period</th><th>Coefficient per score SD</th><th>95% interval</th></tr></thead><tbody>{rows}</tbody></table><p>Outcome: next 21 trading days of annualized ETF volatility. Controls: past ETF volatility, VIX, region, year. Standard errors clustered by date. Related ETF outcomes were used for fitting, so this is not independent validation.</p></section>
<section class="caution"><h2>What this proves—and what it cannot</h2><p>The optimizer preferred market inputs under its selected loss. <strong>Zero event weight means this fitted score cannot yet demonstrate geopolitical threat measurement.</strong> Past volatility alone outperformed the score at 5, 10, and 21 days. The pooled adjusted association was negative, and the 2020–2022 interval included zero.</p><p>Current utility: market-stress context and a case-review queue. Not established: independent geopolitical validity, reliable regional threat detection, causality, or trading usefulness. Blinded event labels, country GPR comparisons, and unaffected-region controls remain required.</p></section>
{link_section}</main></body></html>'''

if __name__ == '__main__':
    OUT.write_text(build(), encoding='utf-8')
    print(OUT)
