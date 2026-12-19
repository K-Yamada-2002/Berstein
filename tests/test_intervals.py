import copy
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('render', ROOT/'scripts/render_intervals.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class IntervalsTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT/'data/intervals.json').read_text())
    def test_baseline(self):
        self.assertEqual(m.validate(self.data), (Fraction('4.1'), Fraction('4.52')))
    def test_svg_xml(self):
        ET.fromstring(m.render(self.data))
    def test_determinism(self):
        self.assertEqual(m.render(self.data), m.render(copy.deepcopy(self.data)))
    def test_long_forbidden_list(self):
        row = self.data['intervals'][0]
        self.data['intervals'] = [row]
        row['forbidden_words'] = ['131']
        short = ET.fromstring(m.render(self.data))
        row['forbidden_words'] = ['1'*n+'323' for n in range(1,20)]
        svg = ET.fromstring(m.render(self.data))
        lines = [t for t in svg.iter('{http://www.w3.org/2000/svg}text')
                 if int(t.attrib['y']) >= 282]
        label = lines[:-3]  # Exclude interval, source, and footer.
        self.assertGreater(len(label), 1)
        self.assertTrue(all(len(t.text) <= 88 for t in label))
        self.assertEqual(' '.join(t.text for t in label),
                         f"{row['date']} ({row['date_kind']}) · forbidden "
                         + '{' + ', '.join(row['forbidden_words']) + '}')
        self.assertEqual(int(svg.attrib['height']) - int(short.attrib['height']), 24*(len(label)-1))
        self.assertEqual(int(lines[-3].attrib['y']) - int(label[-1].attrib['y']), 27)
    def test_empty(self):
        self.data['intervals']=[]
        self.assertIn('No established', m.render(self.data))
    def test_overlap_union(self):
        rows=[{'lower':'4.1','upper':'4.3'}, {'lower':'4.2','upper':'4.4'}]
        self.assertEqual(m.merged_length(rows),Fraction('0.3'))
    def test_verified_overlap_visible(self):
        upstream = next(r for r in self.data['intervals'] if r['status']=='upstream-reported')
        checked = next(r for r in self.data['intervals'] if r['status']=='verified')
        checked.update(lower='4.45',upper='4.52')
        self.data['intervals'] = [checked,upstream]
        picture = ET.fromstring(m.render(self.data))
        strokes = [p.attrib['stroke'] for p in picture.iter() if p.attrib.get('stroke-width')=='12']
        self.assertEqual(strokes,[m.STATUSES['upstream-reported'],m.STATUSES['verified']])
    def test_out_of_range(self):
        self.data['intervals'][0]['upper']='4.53'
        with self.assertRaises(ValueError): m.render(self.data)
    def test_reversed(self):
        self.data['intervals'][0]['lower']='4.521'
        with self.assertRaises(ValueError): m.render(self.data)
    def test_float_rejected(self):
        self.data['intervals'][0]['lower']=4.511
        with self.assertRaises(ValueError): m.render(self.data)
    def test_candidate_rejected(self):
        self.data['intervals'][0]['status']='candidate'
        with self.assertRaises(ValueError): m.render(self.data)
    def test_verified_evidence_required(self):
        self.data['intervals'][0]['status']='verified'
        with self.assertRaises(ValueError): m.render(self.data)
    def test_duplicate(self):
        self.data['intervals']*=2
        with self.assertRaises(ValueError): m.render(self.data)
    def test_escape(self):
        self.data['intervals'][0]['id']='<unsafe&>'
        self.assertIn('&lt;unsafe&amp;&gt;',m.render(self.data))
    def test_exact_fraction(self):
        self.assertEqual(m.number('451104888/100000000'),Fraction('4.51104888'))
    def test_date(self):
        self.data['intervals'][0]['date']='2026-02-30'
        with self.assertRaises(ValueError): m.render(self.data)

if __name__=='__main__': unittest.main()
