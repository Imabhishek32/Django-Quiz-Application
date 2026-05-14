from django.shortcuts import render, redirect
from .models import Question


TOTAL_QUESTIONS = 5


def start_quiz(request):
    request.session['score'] = 0
    request.session['correct'] = 0
    request.session['wrong'] = 0
    request.session['skipped'] = 0
    request.session['review'] = []

    return redirect('question_view', q_no=1)

def question_view(request, q_no):
    questions = Question.objects.all()[:TOTAL_QUESTIONS]

    if q_no > TOTAL_QUESTIONS:
        return redirect('result_view')

    question = questions[q_no - 1]

    if request.method == 'POST':
        selected = request.POST.get('answer')

        review = request.session.get('review', [])

        review.append({
            'question': question.question,
            'option1': question.option1,
            'option2': question.option2,
            'option3': question.option3,
            'option4': question.option4,
            'selected': selected,
            'correct': question.correct_answer,
        })

        request.session['review'] = review

        if selected is None:
             request.session['skipped'] = request.session.get('skipped', 0) + 1

        elif selected == question.correct_answer:
            request.session['score'] = request.session.get('score', 0) + 1
            request.session['correct'] = request.session.get('correct', 0) + 1

        else:
            request.session['score'] = request.session.get('score', 0) - 0.5
            request.session['wrong'] = request.session.get('wrong', 0) + 1

        next_question = q_no + 1

        if next_question > TOTAL_QUESTIONS:
            return redirect('result_view')

        return redirect('question_view', q_no=next_question)

    return render(request, 'quiz/question.html', {
        'question': question,
        'q_no': q_no,
        'total': TOTAL_QUESTIONS,
    })
    
    
def result_view(request):
    score = request.session.get('score', 0)
    correct = request.session.get('correct', 0)
    wrong = request.session.get('wrong', 0)
    skipped = request.session.get('skipped', 0)
    review = request.session.get('review', [])

    percentage = (score / TOTAL_QUESTIONS) * 100

    return render(request, 'quiz/result.html', {
        'score': score,
        'correct': correct,
        'wrong': wrong,
        'skipped': skipped,
        'percentage': percentage,
        'review': review,
    })