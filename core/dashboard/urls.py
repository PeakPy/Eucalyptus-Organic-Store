from django.urls import path,include
from . import views

app_name = "dashboard"

urlpatterns = [
    path("home/",views.DashboardHomeView.as_view(),name="home"),
    
    # include admin urls
    path("admin/",include('dashboard.admin.urls')),
    
    # include customer urls
    path("customer/",include('dashboard.customer.urls')),
]



# chore: micro-tweak (1e417ef6)

# chore: micro-tweak (e17d58a5)

# chore: micro-tweak (acc2e356)

# chore: micro-tweak (afda5e11)

# chore: micro-tweak (02a926e7)
