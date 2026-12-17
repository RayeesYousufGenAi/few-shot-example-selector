import unittest
from app_mod import select_diverse_examples
class T(unittest.TestCase):
    def test_div(self):
        out = select_diverse_examples(['sql join query', 'sql join table', 'python async loop'], 2)
        self.assertEqual(out, ['sql join query', 'python async loop'])
if __name__ == '__main__': unittest.main()
