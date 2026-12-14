from sqlgen.quoting import Refused, quote_identifier, quote_qualified_name


class QueryBuilder:
    def select_all(self, schema, table):
        return f'SELECT * FROM {quote_qualified_name(schema, table)}'

    def select_columns(self, schema, table, columns):
        names = ', '.join(quote_identifier(c) for c in columns)
        return f'SELECT {names} FROM {quote_qualified_name(schema, table)}'

    def count_rows(self, schema, table):
        return f'SELECT count(*) FROM "{schema}"."{table}"'

    def truncate(self, schema, table):
        return f'TRUNCATE TABLE "{schema}"."{table}"'

    def tables_like(self, pattern):
        if '%' in pattern or '_' in pattern:
            raise Refused('pattern is not a plain identifier')
        return (
            'SELECT table_name FROM information_schema.tables WHERE table_name LIKE ' + quote_identifier(pattern),
            (),
        )
