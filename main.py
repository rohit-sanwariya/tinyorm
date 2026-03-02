# app.py
from tinyorm.model import Model
from tinyorm.fields import IntegerField, TextField

class User(Model):
    id = IntegerField(primary_key=True)
    name = TextField()

User.create_table()

u = User(name="Rohit")
u.save()


def main():
    print("Hello from tinyorm!")


if __name__ == "__main__":
    main()
