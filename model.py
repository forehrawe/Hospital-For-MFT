from peewee import SqliteDatabase, Model, CharField, IntegerField, ForeignKeyField



db = SqliteDatabase('hospital.db')



class Hospital(Model):
    class Meta:
        database = db

class Ward(Hospital):
    ward_name = CharField(unique=True)

class Patient(Hospital):
    name = CharField()
    family = CharField()
    nationalCode = IntegerField(unique=True)
    problem = CharField()
    dateRegistered = IntegerField()

class Doctor(Hospital):
    name = CharField()
    family = CharField()
    nationalCode = IntegerField(unique=True)
    expertise = CharField()
    ward = ForeignKeyField(Ward, backref='doctors', on_delete='CASCADE')

class Nurse(Hospital):
    name = CharField()
    family = CharField()
    nationalCode = IntegerField(unique=True)
    ward = ForeignKeyField(Ward, backref='nurses', on_delete='CASCADE')

class Visit(Hospital):
    patient = ForeignKeyField(Patient, backref='visits', on_delete='CASCADE')
    doctor = ForeignKeyField(Doctor, backref='visits', on_delete='CASCADE')
    date = IntegerField()


