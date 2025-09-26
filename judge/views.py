from django.shortcuts import render, get_object_or_404, redirect
from .models import Problem, Submission, TestCase
from django import forms
from django.contrib import messages

class SubmissionForm(forms.Form):
    code = forms.CharField(widget=forms.Textarea(attrs={'rows':10, 'cols':70}), label='Your code (Python)')

def problem_list(request):
    problems = Problem.objects.all()
    return render(request, 'judge/problem_list.html', {'problems': problems})

def problem_detail(request, slug):
    problem = get_object_or_404(Problem, slug=slug)
    samples = problem.testcases.filter(is_sample=True)
    return render(request, 'judge/problem_detail.html', {'problem': problem, 'samples': samples})

def submit_solution(request, slug):
    problem = get_object_or_404(Problem, slug=slug)
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            sub = Submission.objects.create(
                user = request.user if request.user.is_authenticated else None,
                problem = problem,
                code = form.cleaned_data['code'],
                language = 'python',
                status = 'PENDING'
            )
            messages.success(request, 'Submission received. For this demo, run runner.py to evaluate it locally.')
            return redirect('problem_detail', slug=slug)
    else:
        form = SubmissionForm()
    return render(request, 'judge/submit.html', {'problem': problem, 'form': form})
