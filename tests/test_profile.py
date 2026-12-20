import os
import re
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import design
import refresh

class ProfileTests(unittest.TestCase):
    def test_all_svg_assets_valid_and_script_free(self):
        for path in (ROOT/'assets').glob('*.svg'):
            with self.subTest(path=path.name):
                root=ET.parse(path).getroot()
                self.assertEqual(root.tag,'{http://www.w3.org/2000/svg}svg')
                self.assertIsNotNone(root.find('{http://www.w3.org/2000/svg}title'))
                self.assertNotIn('<script',path.read_text())
    def test_local_readme_references_exist(self):
        refs=re.findall(r'src="(assets/[^" ]+)"',(ROOT/'README.md').read_text())
        self.assertEqual(len(refs),6)
        for target in refs: self.assertTrue((ROOT/target).is_file(),target)
    def test_artwork_reproducible(self):
        self.assertEqual(design.hero(),(ROOT/'assets/hero.svg').read_text())
        self.assertEqual(design.stack(),(ROOT/'assets/stack.svg').read_text())
    def test_missing_data_is_not_zero(self):
        output=refresh.render()
        self.assertIn('CALENDAR OFFLINE',output)
        self.assertIn('—',output)
        self.assertIn('AWAITING SYNC',output)
    def test_actual_calendar_render(self):
        days=[{'date':str(date(2026,1,1)+timedelta(days=i)),'weekday':i,'contributionCount':i} for i in range(7)]
        data={'public_repos':3,'followers':7,'featured_stars':9,'updated':'2026-01-07','weeks':[{'contributionDays':days}]}
        result=refresh.render(data)
        ET.fromstring(result)
        self.assertIn('21 contributions',result)
        self.assertNotIn('CALENDAR OFFLINE',result)
        self.assertIn('2026-01-07',result)
    def test_empty_calendar_counts_as_real_zero(self):
        result=refresh.render({'weeks':[{'contributionDays':[{'weekday':0,'contributionCount':0}]}]})
        self.assertIn('0 contributions',result)
    def test_collect_without_calendar(self):
        with patch('refresh.request',side_effect=[{'public_repos':2,'followers':1},{'stargazers_count':4},{'stargazers_count':7},URLError('offline')]):
            result=refresh.collect('example-token')
        self.assertEqual(result['featured_stars'],11)
        self.assertIsNone(result['weeks'])
    def test_collect_with_calendar(self):
        weeks=[{'contributionDays':[{'weekday':0,'contributionCount':1}]}]*20
        response={'data':{'user':{'contributionsCollection':{'contributionCalendar':{'weeks':weeks}}}}}
        with patch('refresh.request',side_effect=[{'public_repos':2,'followers':1},{'stargazers_count':4},{'stargazers_count':7},response]):
            self.assertEqual(len(refresh.collect('example-token')['weeks']),13)
    def test_rest_failure_preserves_previous_file(self):
        with patch('refresh.collect',side_effect=URLError('offline')),patch('refresh.write') as writer:
            with self.assertRaises(SystemExit): refresh.main()
            writer.assert_not_called()

if __name__=='__main__': unittest.main()
