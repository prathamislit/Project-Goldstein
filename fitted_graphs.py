"""Add clearly labeled fitted-weight graphs to the experiment HTML."""
from pathlib import Path
import json
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parent

def fitted_graphs_html():
    summary = json.loads((ROOT / 'outputs' / 'weight_training' / 'summary.json').read_text())
    assoc = pd.read_csv(ROOT / 'outputs' / 'validation_fitted_weights_2026_12_27' / 'economic_associations.csv')
    weights = summary['final_weights_descriptive']
    fig = make_subplots(rows=2, cols=2, subplot_titles=('Fitted 21-day weights', 'Held-out MAE by window',
        'Adjusted fitted-score association by period', 'Last-fold weights across horizons'))
    fig.add_trace(go.Bar(x=['Instability', 'Vol premium', 'VIX'], y=[100 * weights[k] for k in weights],
        name='Production weights', marker_color=['#bd5858','#efb55e','#58c5b4']), 1, 1)
    horizons = [r['horizon'] for r in summary['results']]
    for label,key,color in [('Fitted','learned_mae','#58c5b4'),('Historical 40/40/20','fixed_mae','#bd5858'),('Past RV alone','past_rv_mae','#efb55e')]:
        fig.add_trace(go.Scatter(x=horizons,y=[r[key] for r in summary['results']],mode='lines+markers',name=label,line_color=color),1,2)
    subset = assoc[(assoc.horizon_days==21)&(assoc.signal=='grps_reconstructed')]
    fig.add_trace(go.Scatter(x=subset.period, y=subset.coefficient_annualized_vol_per_sd,
        error_y={'type':'data','symmetric':False,'array':(subset.ci_high-subset.coefficient_annualized_vol_per_sd).tolist(),
                 'arrayminus':(subset.coefficient_annualized_vol_per_sd-subset.ci_low).tolist()},
        mode='markers',name='Coefficient with 95% CI',marker={'size':10,'color':'#58c5b4'}),2,1)
    # Last-fold weights are supplied per horizon; these are snapshots, not fold histories.
    for k,color in [('instability','#bd5858'),('volatility_premium','#efb55e'),('vix','#58c5b4')]:
        fig.add_trace(go.Scatter(x=horizons,y=[r['last_fold_weights'][k] for r in summary['results']],
            mode='lines+markers',name=k+' last fold',line_color=color),2,2)
    fig.update_layout(template='plotly_dark',paper_bgcolor='#0b0e13',plot_bgcolor='#0b0e13',height=900,
        title='Fitted production weights: separate 21-day optimization')
    fig.update_yaxes(title_text='Weight (%)',row=1,col=1)
    fig.update_yaxes(title_text='Mean absolute error (lower is better)',row=1,col=2)
    fig.update_yaxes(title_text='Annualized volatility per 1 SD',row=2,col=1)
    fig.update_yaxes(title_text='Last-fold weight',row=2,col=2)
    intro = '''<section id="fitted-production" style="border-top:1px solid #53606c;margin-top:35px;padding-top:22px">
<h2>Fitted production weights: separate analysis</h2>
<p>The graphs above test past volatility replacing instability at the 1-day horizon. The graphs below show the distinct 21-day fit used in production: 0% instability, 56.6212% volatility premium, 43.3788% VIX. Do not confuse these two experiments.</p>
<p>Fitting used future ETF volatility. Past realized volatility alone beats the fitted score at 5, 10, and 21 days. The adjusted 21-day association is negative, and uses a related outcome. It does not independently establish geopolitical measurement. Independent event labels and country GPR remain pending.</p>'''
    return intro + fig.to_html(full_html=False,include_plotlyjs=False) + '</section>'


def append_existing(path=None):
    path = Path(path) if path else ROOT / 'outputs' / 'weight_experiments' / 'past_volatility_1d.html'
    html = path.read_text()
    html = html.replace('</html>', fitted_graphs_html() + '</html>')
    path.write_text(html)
    print(path)

if __name__ == '__main__':
    append_existing()
