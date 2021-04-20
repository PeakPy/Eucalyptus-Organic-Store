from django import template
from shop.models import ProductStatusType, ProductModel,WishlistProductModel

register = template.Library()


@register.inclusion_tag("includes/latest-products.html",takes_context=True)
def show_latest_products(context):
    request = context.get("request")
    latest_products = ProductModel.objects.filter(
        status=ProductStatusType.publish.value).distinct().order_by("-created_date")[:8]
    wishlist_items = WishlistProductModel.objects.filter(user=request.user).values_list("product__id",flat=True) if request.user.is_authenticated else []
    return {"latest_products": latest_products,"request":request,"wishlist_items":wishlist_items}


@register.inclusion_tag("includes/similar-products.html",takes_context=True)
def show_similar_products(context,product):
    request = context.get("request")
    product_categories= product.category.all()
    similar_prodcuts = ProductModel.objects.filter(
        status=ProductStatusType.publish.value,category__in=product_categories).distinct().exclude(id=product.id).order_by("-created_date")[:4]
    wishlist_items =  WishlistProductModel.objects.filter(user=request.user).values_list("product__id",flat=True) if request.user.is_authenticated else []
    return {"similar_prodcuts": similar_prodcuts,"request":request,"wishlist_items":wishlist_items}

# chore: micro-tweak (07161b06)

# chore: micro-tweak (4a5d8f3a)

# chore: micro-tweak (2acb025f)

# chore: micro-tweak (5479cfd4)

# chore: micro-tweak (86084d00)

# chore: micro-tweak (e715fd1b)

# chore: micro-tweak (34988247)

# chore: micro-tweak (74517adc)

# chore: micro-tweak (85e0d30d)

# chore: micro-tweak (1298a5e6)

# chore: micro-tweak (d8100045)

# chore: micro-tweak (9bdb31b1)

# chore: micro-tweak (f3d42bae)

# chore: micro-tweak (6b0818bd)

# chore: micro-tweak (be51429a)

# chore: micro-tweak (317ada3d)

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


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy

