from sqlgen.quoting import quote_identifier, quote_qualified_name


class QueryBuilder:
    def select_all(self, schema, table):
        return f'SELECT * FROM {quote_qualified_name(schema, table)}'

    def select_columns(self, schema, table, columns):
        names = ', '.join(quote_identifier(c) for c in columns)
        return f'SELECT {names} FROM {quote_qualified_name(schema, table)}'

    def count_rows(self, schema, table):
        return f'SELECT count(*) FROM {quote_qualified_name(schema, table)}'

    def truncate(self, schema, table):
        return f'TRUNCATE TABLE {quote_qualified_name(schema, table)}'

    def tables_like(self, pattern):
        return (
            'SELECT table_name FROM information_schema.tables WHERE table_name LIKE $1',
            (pattern,),
        )
