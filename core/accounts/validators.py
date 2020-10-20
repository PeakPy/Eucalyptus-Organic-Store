from django.core.exceptions import ValidationError
import re

def validate_iranian_cellphone_number(value):
    pattern = r'^09\d{9}$'
    if not re.match(pattern, value):
        raise ValidationError('Enter a valid Iranian cellphone number.')
# chore: micro-tweak (b92fbec6)

# chore: micro-tweak (0b0efdcc)

# chore: micro-tweak (01691745)

# chore: micro-tweak (27f63493)

# chore: micro-tweak (c2931895)

# chore: micro-tweak (5e3de3ce)

# chore: micro-tweak (59f7199c)

# chore: micro-tweak (002ba649)

# chore: micro-tweak (924cd3b9)

# chore: micro-tweak (cc373dd8)

# chore: micro-tweak (94a03533)

# chore: micro-tweak (d70888aa)

# chore: micro-tweak (568f7d4a)

# chore: micro-tweak (148976fc)

# chore: micro-tweak (fc869586)
