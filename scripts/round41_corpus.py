#!/usr/bin/env python3
"""Source identity only: exact numeric corpus matching, with no cipher fitting."""
import json

from round41_experiment import ROOT, corpus_matches, load, normalize, verify


def calculate():
    verify('data/round41_input_manifest.json');verify('data/round41_execution_manifest.json')
    books=load('data/normalized_books.json');assert len(books)==70
    aliases={};records=[]
    for record in load('data/round41_claims.json')['records']:
        digits,plain=normalize(record)
        if (digits,plain) not in aliases:aliases[(digits,plain)]=record['id']
        matches=corpus_matches(digits,books)
        # Direct slicing is an independent check of every exact containment match.
        exhaustive=[]
        for book in books:
            offsets=[i for i in range(len(book['digits'])-len(digits)+1) if book['digits'][i:i+len(digits)]==digits]
            if offsets:exhaustive.append({'book_id':book['id'],'offsets':offsets,'entire_book_equal':book['digits']==digits})
        assert matches==exhaustive
        records.append({'id':record['id'],'digits':digits,'letters':plain,'numeric_length':len(digits),'letter_length':len(plain),
                        'canonical_pair_id':aliases[(digits,plain)],'corpus_matches':matches})
    return {'round':41,'source_observations':records,'unique_numeric_plaintext_pairs':len(aliases),
            'corpus_records':70,'scope':'Numeric identity/containment only, not validation of the supplied English. No real compatibility search performed.'}


if __name__=='__main__':
    result=calculate()
    with (ROOT/'results/round41_corpus_identity.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
