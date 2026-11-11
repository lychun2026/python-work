41.#刘宇淳 2026.9.18
import test
guests=["misaka","kuroko",'nozomi',"mizore"]
test.greet_users(guests)
test.ask_needs("misaka","电脑配件")

from test import ask_needs
ask_needs("kuroko","bilibili")

from test import ask_needs as a_n
a_n("nozomi","talent")

import test as tt
tt.ask_needs("mizore","nozomi")

from test import*
farewell(guests)