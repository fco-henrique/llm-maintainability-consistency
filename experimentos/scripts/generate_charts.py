import argparse,csv
from pathlib import Path
from run_experiment import ROOT

def main():
    import matplotlib.pyplot as plt
    p=argparse.ArgumentParser();p.add_argument('--split',choices=['pilot','definitive'],required=True);p.add_argument('--mock',action='store_true');a=p.parse_args()
    out=ROOT/'results'/('mock' if a.mock else 'real')/a.split
    rows=list(csv.DictReader((out/'summary.csv').open())); charts=out/'charts';charts.mkdir(exist_ok=True)
    for key,label in [('exact_agreement','Concordância exata (%)'),('mean_pair_distance','Diferença absoluta média'),('range','Amplitude média'),('ordinal_alpha','Alfa ordinal de Krippendorff')]:
        selected=[r for r in rows if r[key]!=''];
        if not selected:continue
        fig,ax=plt.subplots(figsize=(9,5)); labels=[r['model']+'\n'+r['attribute'] for r in selected]; values=[float(r[key])*(100 if key=='exact_agreement' else 1) for r in selected];ax.bar(range(len(values)),values);ax.set_xticks(range(len(values)),labels,rotation=35,ha='right');ax.set_ylabel(label);ax.set_title(('SIMULAÇÃO — ' if a.mock else '')+label);fig.tight_layout();fig.savefig(charts/(key+'.png'),dpi=160);plt.close(fig)
if __name__=='__main__':main()
