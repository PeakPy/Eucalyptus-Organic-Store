from django.urls import path,re_path
from . import views

app_name = "shop"

urlpatterns = [
    path("product/grid/",views.ShopProductGridView.as_view(),name="product-grid"),
    re_path(r"product/(?P<slug>[-\w]+)/detail/",views.ShopProductDetailView.as_view(),name="product-detail"),
    path("add-or-remove-wishlist/",views.AddOrRemoveWishlistView.as_view(),name="add-or-remove-wishlist")
]


# chore: micro-tweak (0d837829)

# chore: micro-tweak (79cf1662)

# chore: micro-tweak (e715fd1b)

# chore: micro-tweak (95dedbf1)

# chore: micro-tweak (8ba577bd)

# chore: micro-tweak (1d229461)

# chore: micro-tweak (5c910abd)

# chore: micro-tweak (335b4754)

# chore: micro-tweak (b2ad5246)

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

