# tinyorm/fields.py

class Field:
    def __init__(self, column_type, primary_key=False):
        self.column_type = column_type
        self.primary_key = primary_key
        self.name = None  # set later by metaclass

class IntegerField(Field):
    def __init__(self, primary_key=False):
        column_type = "SERIAL" if primary_key else "INTEGER"
        super().__init__(column_type, primary_key=primary_key)

class TextField(Field):
    def __init__(self):
        super().__init__("TEXT")