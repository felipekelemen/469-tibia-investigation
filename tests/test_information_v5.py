import io
from pathlib import Path
import sys
import unittest
import zipfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from information_v5_audit import index,reuse,split_mask,descriptors
from information_v5_workbooks import rows,NS

class InformationAuditChecks(unittest.TestCase):
    def test_overlapping_matches_cover_every_position(self):
        r=reuse(['12121','121'],3)
        self.assertEqual(r['per_book_covered'],[5,3])
        self.assertEqual(r['windows'],4)
        self.assertEqual(r['distinct_types'],2)
        self.assertEqual(r['multi_book_types'],1)

    def test_never_create_cross_book_transitions(self):
        self.assertNotIn('23',index(['12','34'],2))
        d=descriptors(['12','34']);self.assertEqual(d['entropy'][1]['transitions'],2)
        self.assertEqual(d['entropy'][2]['transitions'],0)

    def test_connected_does_not_mean_pairwise_shared(self):
        r=reuse(['123','123456','456'],3)
        self.assertEqual(r['components'],[[0,1,2]])
        self.assertFalse(set(index(['123'],3))&set(index(['456'],3)))

    def test_unmasked_digits_are_not_same_as_eligible_fragment_digits(self):
        r=split_mask(['12345','912345667'],[0],[1],3)
        self.assertEqual(r['all_unmasked_digits'],4)
        self.assertEqual(r['eligible_fragment_digits'],3)
        self.assertEqual(r['eligible_fragments'][0]['digits'],'667')

    def test_conditional_entropy_and_numeric_correlation(self):
        d=descriptors(['000','111'])
        self.assertAlmostEqual(d['entropy'][0]['plugin_bits'],1)
        self.assertAlmostEqual(d['entropy'][1]['plugin_bits'],0)
        d=descriptors(['0101'])
        self.assertAlmostEqual(d['lags'][0]['pearson_numeric_labels'],-1)

    def test_xlsx_preserves_digits_blank_richtext_and_unevaluated_formula(self):
        digits='0'+'1234567890'*30
        xml=f'<worksheet xmlns="{NS["s"]}"><sheetData><row r="2"><c r="A2" t="inlineStr"><is><t>{digits}</t></is></c><c r="B2" t="inlineStr"/><c r="C2"><f>1+1</f><v>2</v></c><c r="D2" t="inlineStr"><is><r><t>AB</t></r><r><t>C</t></r></is></c></row></sheetData></worksheet>'
        data=io.BytesIO()
        with zipfile.ZipFile(data,'w') as z:z.writestr('test.xml',xml)
        with zipfile.ZipFile(data) as z:r=list(rows(z,'test.xml',[]))[0]['cells']
        self.assertEqual(r['A2']['value'],digits)
        self.assertIsNone(r['B2']['value'])
        self.assertEqual(r['C2']['formula'],'1+1')
        self.assertEqual(r['C2']['value'],'2')
        self.assertEqual(r['D2']['value'],'ABC')
