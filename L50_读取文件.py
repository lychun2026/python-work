50.#刘宇淳 2026.10.02
from pathlib import Path

path=Path('text_files/pi_digits.txt')
contents=path.read_text()

lines=contents.splitlines()
pi_string=''
for line in lines:
    pi_string+=line.lstrip()

print(pi_string[:12])
print(len(pi_string))

