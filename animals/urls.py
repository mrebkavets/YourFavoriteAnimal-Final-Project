from django.urls import path
from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("vote/", views.VoteView.as_view(), name="vote"),
    path("vote/<int:pk>/", views.CastVoteView.as_view(), name="cast_vote"),
    path("results/", views.ResultsView.as_view(), name="results"),
]
