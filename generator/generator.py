from data.data import Person, Book
from faker import Faker
from pathlib import Path
import random

fake = Faker(['en_US'])

Faker.seed()


def generated_person():
    return Person(
        first_name=fake.first_name(),
        last_name=fake.last_name(), 
        email=fake.email(),
        phone=fake.numerify('##########'),
        date_of_birth=fake.date_of_birth(minimum_age=18, maximum_age=96).strftime('%d%m%Y'),
        gender=random.choice(['male', 'female']),
        country=fake.country(),
        city=fake.city(),
        password=fake.password(10),
        role = random.choice(['Engineer', 'QA Engineer', 'Manager']) ,
        interests=random.sample(['selenium', 'playwright', 'cypress', 'appium', 'jest'], k=random.randrange(1, 6))
    )

def generated_file_info(directory:Path):
    name = f'{fake.word()}_{fake.numerify("###")}.txt'
    path = directory / name
    text = fake.text()

    return path, text
 

def generated_book():
    return Book(
        name = fake.catch_phrase(),
        author = fake.name(),
        genre = random.choice(['Technology', 'Fantasy', 'Science Fiction', 'Dystopian', 'Fiction', 'Non-Fiction'])
    )
