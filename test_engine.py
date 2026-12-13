import unittest
from engine import run

class ScenarioTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual([x['id'] for x in run('early')['timeline']], ['EV-01','EV-02'])
        self.assertEqual([x['id'] for x in run('later')['timeline']], ['EV-01','EV-02','EV-03','EV-04'])
        self.assertNotIn('EV-05', [x['id'] for x in run('later')['timeline']])

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError): run("unknown")

if __name__ == "__main__": unittest.main()
