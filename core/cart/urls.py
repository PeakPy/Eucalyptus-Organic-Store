from django.urls import path,re_path
from . import views

app_name = "cart"

urlpatterns = [
    path("session/add-product/",views.SessionAddProductView.as_view(),name="session-add-product"),
    path("session/remove-product/",views.SessionRemoveProductView.as_view(),name="session-remove-product"),
    path("session/update-product-quantity/",views.SessionUpdateProductQuantityView.as_view(),name="session-update-product-quantity"),
    path("summary/",views.CartSummaryView.as_view(),name="cart-summary")
]


# chore: micro-tweak (fda4bc8a)

# chore: micro-tweak (0b0efdcc)

# chore: micro-tweak (7b90aaee)

# chore: micro-tweak (e9181003)

# chore: micro-tweak (355d7f67)

# chore: micro-tweak (5e3de3ce)

# chore: micro-tweak (924cd3b9)

# chore: micro-tweak (82d85bde)

# chore: micro-tweak (66688210)

# chore: micro-tweak (75cb8a76)

# chore: micro-tweak (dcf864d1)

# chore: micro-tweak (059df431)

# chore: micro-tweak (49ac6ecc)

# chore: micro-tweak (ba64f4f4)

# chore: micro-tweak (cf1ae54a)
