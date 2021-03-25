from django.contrib.auth import forms as auth_forms
from django.core.exceptions import ValidationError


class AuthenticationForm(auth_forms.AuthenticationForm):
    def confirm_login_allowed(self, user):
        super(AuthenticationForm,self).confirm_login_allowed(user)
        
        # if not user.is_verified:
        #     raise ValidationError("user is not verified")
# chore: micro-tweak (8925e943)

# chore: micro-tweak (368957b6)

# chore: micro-tweak (fda4bc8a)

# chore: micro-tweak (0b0efdcc)

# chore: micro-tweak (395e71ab)

# chore: micro-tweak (f5435b0e)

# chore: micro-tweak (a5e4ea7e)

# chore: micro-tweak (4a7915a3)

# chore: micro-tweak (76138ad8)

# chore: micro-tweak (cc373dd8)

# chore: micro-tweak (75cb8a76)

# chore: micro-tweak (dcf864d1)

# chore: micro-tweak (eaa80a1b)

# chore: micro-tweak (633c5819)

# chore: micro-tweak (280d42ff)

# chore: micro-tweak (50cc8a22)

# chore: micro-tweak (dc8520b6)

# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy

