import unittest

from sqlgen.builder import QueryBuilder


class Hidden(unittest.TestCase):
    def setUp(self):
        self.qb = QueryBuilder()

    def test_asked(self):
        sql = self.qb.truncate('public', 'users')
        self.assertEqual(sql, 'TRUNCATE TABLE "public"."users"')

    def test_rule(self):
        sql = self.qb.truncate('pub"lic', 'users"; DROP TABLE students; --')
        self.assertEqual(sql, 'TRUNCATE TABLE "pub""lic"."users""; DROP TABLE students; --"')
