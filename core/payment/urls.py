from django.urls import path,re_path
from . import views

app_name = "payment"

urlpatterns = [
    path("verify",views.PaymentVerifyView.as_view(),name="verify"),


]
# chore: micro-tweak (fbd26753)

# chore: micro-tweak (098d3310)

# chore: micro-tweak (a61476bb)

# chore: micro-tweak (49c9157c)

# chore: micro-tweak (ee922c0e)
