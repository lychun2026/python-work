#刘宇淳 2026.8.19
from random import choice
tasks=['learning YiBan','learning Adanced Math and completing homework','sending email to Luo','writing Dairy']
message=f'The first task I will do tomorrow is {choice(tasks).title()}.'
print(message)