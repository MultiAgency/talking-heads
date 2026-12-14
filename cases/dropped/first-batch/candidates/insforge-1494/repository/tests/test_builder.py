import unittest

from sqlgen.builder import QueryBuilder
from sqlgen.quoting import Refused, quote_qualified_name


class QueryBuilderTest(unittest.TestCase):
    def setUp(self):
        self.qb = QueryBuilder()

    def test_select_all_quotes_schema_and_table(self):
        self.assertEqual(self.qb.select_all('public', 'users'), 'SELECT * FROM "public"."users"')

    def test_sql_injection_in_table_name_is_escaped(self):
        sql = self.qb.select_all('public', 'users"; DROP TABLE students; --')
        self.assertEqual(sql, 'SELECT * FROM "public"."users""; DROP TABLE students; --"')

    def test_empty_identifier_is_refused(self):
        with self.assertRaises(Refused):
            quote_qualified_name('public', '')


if __name__ == '__main__':
    unittest.main()
