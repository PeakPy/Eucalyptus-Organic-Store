from django.urls import path,re_path
from . import views

app_name = "review"

urlpatterns = [
    path("submit-review/",views.SubmitReviewView.as_view(),name="submit-review")
]
# chore: micro-tweak (8aa6119a)

# chore: micro-tweak (4e1b6589)

# chore: micro-tweak (69acce73)

# chore: micro-tweak (f2c5d7e8)

# chore: micro-tweak (da0b3ef8)
