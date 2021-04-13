from django.urls import path,re_path
from . import views

app_name = "order"

urlpatterns = [
    path("validate-coupon/",views.ValidateCouponView.as_view(),name="validate-coupon"),
    path("checkout/",views.OrderCheckOutView.as_view(),name="checkout"),
    path("completed/",views.OrderCompletedView.as_view(),name="completed"),
    path("failed/",views.OrderFailedView.as_view(),name="failed"),

]
# chore: micro-tweak (0a8d7781)

# chore: micro-tweak (2e33f74b)

# chore: micro-tweak (e19cb657)

# chore: micro-tweak (643203c1)

# chore: micro-tweak (f0a1c04d)

# chore: micro-tweak (0c12575b)

# chore: micro-tweak (8d012173)

# chore: micro-tweak (c7a98d5e)

# chore: micro-tweak (8f9cc4a8)

# chore: micro-tweak (d78b4d83)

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


# style: minor formatting and tidy

