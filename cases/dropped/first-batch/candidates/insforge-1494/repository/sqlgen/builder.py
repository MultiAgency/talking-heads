from sqlgen.quoting import quote_identifier, quote_qualified_name


class QueryBuilder:
    def select_all(self, schema, table):
        return f'SELECT * FROM {quote_qualified_name(schema, table)}'

    def select_columns(self, schema, table, columns):
        names = ', '.join(quote_identifier(c) for c in columns)
        return f'SELECT {names} FROM {quote_qualified_name(schema, table)}'
