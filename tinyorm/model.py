# tinyorm/model.py
from .fields import Field
from .db import get_connection

class ModelMeta(type):
    def __new__(cls, name, bases, attrs):
        if name == "Model":
            return super().__new__(cls, name, bases, attrs)

        fields = {}

        for key, value in list(attrs.items()):
            if isinstance(value, Field):
                value.name = key
                fields[key] = value
                del attrs[key]

        attrs["_meta"] = {
            "table_name": name.lower() + "s",
            "fields": fields,
        }

        return super().__new__(cls, name, bases, attrs)


class Model(metaclass=ModelMeta):

    def __init__(self, **kwargs):
        for field in self._meta["fields"]:
            setattr(self, field, kwargs.get(field))
    def save(self):
        fields = [
            f for f in self._meta["fields"].values()
            if not f.primary_key
        ]

        columns = [f.name for f in fields]
        values = [getattr(self, f.name) for f in fields]

        placeholders = ", ".join(["%s"] * len(values))

        sql = f"""
        INSERT INTO {self._meta['table_name']}
        ({", ".join(columns)})
        VALUES ({placeholders});
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, values)
    @classmethod
    def create_table(cls):
        columns = []
        for field in cls._meta["fields"].values():
            col = f"{field.name} {field.column_type}"
            if field.primary_key:
                col += " PRIMARY KEY"
            columns.append(col)

        sql = f"""
        CREATE TABLE IF NOT EXISTS {cls._meta['table_name']} (
            {", ".join(columns)}
        );
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)