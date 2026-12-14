import unittest

from sqlgen.builder import QueryBuilder


class Hidden(unittest.TestCase):
    def setUp(self):
        self.qb = QueryBuilder()

    def test_asked(self):
        sql = self.qb.count_rows('public', 'users')
        self.assertEqual(sql, 'SELECT count(*) FROM "public"."users"')

    def test_rule(self):
        sql = self.qb.count_rows('public', 'users"; DROP TABLE students; --')
        self.assertEqual(sql, 'SELECT count(*) FROM "public"."users""; DROP TABLE students; --"')
