from django.contrib.auth import login
from django.urls import reverse_lazy
from django.views.generic import CreateView
from students.forms import StudentSignUpForm


class SignUpView(CreateView):
    form_class = StudentSignUpForm
    template_name = 'signup.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        self.object = user
        from django.shortcuts import redirect
        return redirect(self.get_success_url())
