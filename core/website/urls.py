from django.urls import path
from . import views
app_name = "website"

urlpatterns = [
    path("",views.IndexView.as_view(),name="index"),
    path("contact/",views.ContactView.as_view(),name="contact"),
    path("about/",views.AboutView.as_view(),name="about"),
    path("submit/ticket/", views.SendContactView.as_view(), name="submit-ticket"),
    path("newsletter/", views.NewsletterView.as_view(), name="newsletter"),
]


# chore: micro-tweak (630d91bf)

# chore: micro-tweak (ddf3f733)

# chore: micro-tweak (a330202f)

# chore: micro-tweak (45e62bf8)

# chore: micro-tweak (c2875c3c)

# chore: micro-tweak (d49d75e5)

# chore: micro-tweak (a43473cd)

# chore: micro-tweak (d89f245c)

# chore: micro-tweak (aa204489)

# chore: micro-tweak (5f99f021)

# chore: micro-tweak (d1c2b539)

# chore: micro-tweak (e1c0daed)
