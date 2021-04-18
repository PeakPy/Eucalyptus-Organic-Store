from django.urls import path,include
from . import views

app_name = "accounts"

urlpatterns = [
    # path('',include('django.contrib.auth.urls'))
    path('login/',views.LoginView.as_view(),name="login"),
    path('logout/',views.LogoutView.as_view(),name="logout"),
    # path('register/',views.RegisterView.as_view(),name="register"),
]

# chore: micro-tweak (e86bea26)

# chore: micro-tweak (3a3d30d7)

# chore: micro-tweak (355d7f67)

# chore: micro-tweak (cc373dd8)

# chore: micro-tweak (03479c82)

# chore: micro-tweak (ecf75273)

# chore: micro-tweak (977d6fee)

# chore: micro-tweak (059df431)

# chore: micro-tweak (4699db39)

# chore: micro-tweak (82b6e206)

# chore: micro-tweak (568f7d4a)

# chore: micro-tweak (148976fc)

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


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy

