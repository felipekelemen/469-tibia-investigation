import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round41_capacity import compatible
from round41_experiment import encode, independent_boundaries


class CapacityBoundTests(unittest.TestCase):
    def test_disjoint_capacity_not_overlapping_counts(self):
        self.assertEqual('000'.count('00'),1)
        self.assertEqual(compatible('AA','000')['status'],'UNSAT')
        result=compatible('AAA','000000')
        self.assertEqual(result['status'],'SAT')
        self.assertEqual(encode('AAA',result['witness']),'000000')

    def test_colliding_images_and_prefixes_remain_legal(self):
        for plain,cipher in [('ABAA','0000'),('ABBA','001010'),('AA','1234512345')]:
            result=compatible(plain,cipher)
            self.assertEqual(result['status'],'SAT')
            self.assertEqual(encode(plain,result['witness']),cipher)

    def test_matches_independent_partitions_and_reports_limits(self):
        for plain in ['ABABA','AAAA','AABC','ABCBA']:
            for cipher in ['00100100','1111','01212','00112200']:
                self.assertEqual(compatible(plain,cipher)['status']=='SAT',independent_boundaries(plain,cipher))
        self.assertEqual(compatible('AB','0123',max_nodes=1)['status'],'UNKNOWN')


if __name__=='__main__':unittest.main()
