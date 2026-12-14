class Refused(Exception):
    pass


def quote_identifier(name):
    if not isinstance(name, str) or not name:
        raise Refused('identifier must be a non-empty string')
    return '"' + name.replace('"', '""') + '"'


def quote_qualified_name(schema, table):
    return quote_identifier(schema) + '.' + quote_identifier(table)
