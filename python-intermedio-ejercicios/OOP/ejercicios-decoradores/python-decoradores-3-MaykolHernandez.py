from datetime import date, datetime

class User:
    def __init__(self, name, date_of_birth):
        self.name = name
        self.date_of_birth = datetime.strptime(date_of_birth, "%Y-%m-%d").date()

    @property
    def age(self):
        today = date.today()
        calculated_age = today.year - self.date_of_birth.year
        if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
            calculated_age -= 1
        return calculated_age
    

def adult_required(func):
    def wrapper(user, *args, **kwargs):

        if user.age < 18:
            raise ValueError("User must be 18 or older.")

        return func(user, *args, **kwargs)

    return wrapper

@adult_required
def comprar_boleto(user):
    if user.age >= 18:
        return "Compro exitosamente!"
    

usuario1 = User('Maykol','2026-07-02')
print(comprar_boleto(usuario1))



