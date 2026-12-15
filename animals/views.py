from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, TemplateView, View

from .forms import SignUpForm
from .models import Animal, Vote


class HomeView(TemplateView):
    template_name = "home.html"


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("vote")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)  # log the new user in right away
        return response


class VoteView(LoginRequiredMixin, ListView):
    model = Animal
    template_name = "vote.html"
    context_object_name = "animals"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["my_vote"] = Vote.objects.filter(user=self.request.user).first()
        return context


class CastVoteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        animal = get_object_or_404(Animal, pk=pk)
        # Creates the vote, or changes it if this user already has one
        Vote.objects.update_or_create(user=request.user, defaults={"animal": animal})
        return redirect("results")


class ResultsView(LoginRequiredMixin, TemplateView):
    template_name = "results.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # annotate adds a vote count to every animal
        animals = list(Animal.objects.annotate(total=Count("votes")).order_by("-total", "name"))
        all_votes = Vote.objects.count()
        my_vote = Vote.objects.filter(user=self.request.user).first()

        for position, animal in enumerate(animals, start=1):
            animal.percent = round(animal.total * 100 / all_votes, 1) if all_votes else 0
            # Animals with the same number of votes share a rank
            tied = position > 1 and animal.total == animals[position - 2].total
            animal.rank = animals[position - 2].rank if tied else position
            if my_vote and animal.pk == my_vote.animal_id:
                context["mine"] = animal

        context["animals"] = animals
        context["all_votes"] = all_votes
        return context
