from django.shortcuts import redirect, render

from .forms import FeedbackForm


def submit_feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("thank_you")
    else:
        form = FeedbackForm()

    return render(request, "feedback/submit_feedback.html", {"form": form})


def thank_you(request):
    return render(request, "feedback/thank_you.html")
