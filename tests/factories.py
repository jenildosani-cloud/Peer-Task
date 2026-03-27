import factory
from faker import Faker

fake = Faker()

class ProductFactory(factory.Factory):
    class Meta:
        model = dict

    name = factory.LazyFunction(lambda: fake.company() + ' Product')
    price = factory.LazyFunction(lambda: fake.pydecimal(left_digits=5, right_digits=2, positive=True))
    description = factory.LazyFunction(lambda: fake.text(max_nb_chars=200))
    category = factory.LazyFunction(lambda: fake.word())