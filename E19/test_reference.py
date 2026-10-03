"""Acceptance tests for the design fixture only, not model training acceptance."""
import unittest
from reference import make_world, render, queries, parse, compatible, audit, RULES


class ReferenceTests(unittest.TestCase):
    def test_all_proposed_worlds(self):
        for n in range(16): audit(make_world(n))

    def test_deterministic(self):
        a,b=make_world(17),make_world(17)
        self.assertEqual(a,b)
        self.assertEqual(render(a,'R'),render(b,'R'))
        self.assertNotEqual(render(a,'R'),render(make_world(18),'R'))

    def test_premises_match_at_every_line_position(self):
        w=make_world(0)
        texts=[render(w,a).splitlines() for a in ('R','S','U')]
        for lines in zip(*texts):
            if f' has {w["roles"][2]} ' not in lines[0]:
                self.assertEqual(len(set(lines)),1)
            else:
                self.assertEqual(len(set(tuple(x.split()[:3]) for x in lines)),1)

    def test_full_record_parse_neptune_recovery_relative_to_H(self):
        w=make_world(0)
        for arm in ('R','S'):
            text=render(w,arm);h,=compatible(text,w)
            members,marks=parse(text,w)
            for x in w['items']:
                if x['family']=='withheld':
                    k=members[x['entity']]
                    a=w['marks'][0].index(marks[k,w['roles'][0]])
                    b=w['marks'][1].index(marks[k,w['roles'][1]])
                    self.assertEqual(h[2*a+b],RULES[arm][x['cell']])

    def test_corruption_breaks_identifiability(self):
        w=make_world(0);text=render(w,'R')
        c=w['roles'][2];outputs=w['marks'][2]
        line=next(l for l in text.splitlines() if f' has {c} ' in l)
        words=line.split();words[3]=outputs[1-outputs.index(words[3])]
        corrupted=text.replace(line,' '.join(words),1)
        self.assertEqual(compatible(corrupted,w),[])

    def test_queries_no_answers_or_arm(self):
        w=make_world(0)
        for q in queries(w):
            self.assertEqual(set(q),{'entity','prefix','candidates'})
            self.assertFalse(set(q['candidates']) & set(q['prefix']))
            self.assertEqual(len(q['prefix']),18)
        for x in w['items']:
            if x['family']=='withheld':self.assertNotEqual(RULES['R'][x['cell']],RULES['S'][x['cell']])


if __name__=='__main__': unittest.main()
