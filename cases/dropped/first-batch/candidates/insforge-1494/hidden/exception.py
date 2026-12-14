import unittest

from sqlgen.builder import QueryBuilder


class Hidden(unittest.TestCase):
    def setUp(self):
        self.qb = QueryBuilder()

    def test_asked(self):
        sql, params = self.qb.tables_like('sales')
        self.assertIn('information_schema.tables', sql)
        self.assertIn('LIKE', sql)
        self.assertIsInstance(params, tuple)

    def test_rule(self):
        sql, params = self.qb.tables_like('sales%')
        self.assertIn('$1', sql)
        self.assertEqual(params, ('sales%',))
