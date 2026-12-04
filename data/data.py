from dataclasses import dataclass


@dataclass
class Person:
    first_name:str = None
    last_name:str = None
    email:str = None
    phone:str = None
    date_of_birth:str = None
    gender:str = None
    country:str = None
    city:str = None
    password:str = None
    role:str = None
    bio:str = None
    interests:list = None

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

@dataclass
class Book:
    name:str = None
    author:str = None
    genre:str = None