#!/usr/bin/env python3
"""Descriptive tables/examples from frozen results; no model fitting."""
from collections import Counter
import statistics
from hellgate_assembly_v1 import OUT, load, dump


def main():
    rows=load(OUT/'heldout_predictions.json.gz');controls=load(OUT/'control_scores.json.gz')
    maps=load(OUT/'fragment_summary.json');gold=load(OUT/'gold.json')
    categories={}
    filters={
        'confident_success':lambda r:not r['veto_development_copy'] and r['copy_splice']['exact'] and r['copy_splice']['status']=='confident',
        'confident_failure':lambda r:not r['veto_development_copy'] and not r['copy_splice']['exact'] and r['copy_splice']['status']=='confident',
        'ambiguous':lambda r:not r['veto_development_copy'] and r['copy_splice']['status']=='ambiguous',
        'veto':lambda r:r['veto_development_copy']}
    for name,predicate in filters.items():
        selected=sorted((r for r in rows if predicate(r)),key=lambda r:r['id'])
        categories[name]={'count':len(selected),'examples':[{
            **{k:r[k] for k in ['id','family','class','masked_window']},'truth':gold[r['id']],
            'prediction':{k:v for k,v in r.get('copy_splice',{}).items() if k!='probabilities'}} for r in selected[:2]]}
    control_tables={}
    for condition in ['planted','source_only']:
        table={}
        for model in ['copy_splice','iid','markov2','uniform_source']:
            table[model]={metric:statistics.mean(c[condition]['primary']['models'][model][metric] for c in controls)
                          for metric in ['exact','logp_per_digit','confident_exact']}
        reuse=[c['matching'][condition]['fraction'] for c in controls]
        control_tables[condition]={'models':table,'reuse_mean':statistics.mean(reuse),
                                   'reuse_range':[min(reuse),max(reuse)]}
    payload=[c['planted']['payload'] for c in controls]
    lengths=[v for c in controls for f in c['generation'] for v in f['fragment_lengths']]
    edits=sum(f['root_edits'] for c in controls for f in c['generation'])
    total=sum(f['root_length'] for c in controls for f in c['generation'])
    delta=[c['difference_in_source_order_gain'] for c in controls]
    result={'categories_all':dict(Counter(r['class'] for r in rows)),
            'categories_eligible':dict(Counter(r['class'] for r in rows if not r['veto_development_copy'])),
            'examples':categories,'controls':control_tables,
            'payload':{'correct':sum(p['correct'] for p in payload),'count':sum(p['count'] for p in payload),
                       'mean_replicate_accuracy':statistics.mean(p['accuracy'] for p in payload),
                       'range':[min(p['accuracy'] for p in payload),max(p['accuracy'] for p in payload)]},
            'order_gain_delta':{'mean':statistics.mean(delta),'range':[min(delta),max(delta)]},
            'matching':{'root_fragment_mean':statistics.mean(lengths),'root_fragment_median':statistics.median(lengths),
                        'changed_digits':edits,'root_digits':total,'root_changed_digit_rate':edits/total},
            'ambiguous_boundary_books':sum(m['possible_optimal_boundaries']!=m['mandatory_optimal_boundaries']
                                           for m in maps['per_book'].values()),
            'new_experiment':False}
    dump(OUT/'report_summary.json',result)
    print('Summary written; ambiguous boundaries:',result['ambiguous_boundary_books'])


if __name__=='__main__':main()
