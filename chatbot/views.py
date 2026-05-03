from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET

from .models import ChatLog
from .services import predict_disease


PYTHON_FOR_LOOP_LEVELS = [
    {
        "title": "Level 1",
        "subtitle": "Basic",
        "description": "Build confidence with simple counting loops, conditions, and beginner-friendly patterns.",
        "questions": [
            {
                "id": "l1q1",
                "title": "Print numbers from 1 to 10",
                "problem": "Write a program that uses a for loop to print numbers from 1 to 10, each on a new line.",
                "starter_code": "for i in range():\n    pass",
                "sample_input": "No input",
                "sample_output": "1\n2\n3\n4\n5\n6\n7\n8\n9\n10",
                "expected_output": "1\n2\n3\n4\n5\n6\n7\n8\n9\n10",
                "hint": "Use range(1, 11) so that 10 is included.",
                "keywords": ["for", "range", "print"],
            },
            {
                "id": "l1q2",
                "title": "Print even numbers from 1 to 20",
                "problem": "Use a for loop to print all even numbers between 1 and 20.",
                "starter_code": "for number in range():\n    pass",
                "sample_input": "No input",
                "sample_output": "2\n4\n6\n8\n10\n12\n14\n16\n18\n20",
                "expected_output": "2\n4\n6\n8\n10\n12\n14\n16\n18\n20",
                "hint": "You can either step by 2 in range or check number % 2 == 0.",
                "keywords": ["for", "range", "print"],
            },
            {
                "id": "l1q3",
                "title": "Print odd numbers from 1 to 15",
                "problem": "Write a for loop that prints all odd numbers from 1 to 15.",
                "starter_code": "for number in range():\n    pass",
                "sample_input": "No input",
                "sample_output": "1\n3\n5\n7\n9\n11\n13\n15",
                "expected_output": "1\n3\n5\n7\n9\n11\n13\n15",
                "hint": "Odd numbers leave a remainder of 1 when divided by 2.",
                "keywords": ["for", "range", "print"],
            },
            {
                "id": "l1q4",
                "title": "Reverse a string using a loop",
                "problem": "Given the string 'python', reverse it using a for loop and print the result.",
                "starter_code": "text = \"python\"\nreversed_text = \"\"\n\nfor ch in text:\n    pass\n\nprint(reversed_text)",
                "sample_input": "python",
                "sample_output": "nohtyp",
                "expected_output": "nohtyp",
                "hint": "Build the answer by placing each character in front of the current string.",
                "keywords": ["for", "reversed_text", "print"],
            },
            {
                "id": "l1q5",
                "title": "Print a star pattern",
                "problem": "Use a for loop to print this pattern with 5 rows:\n*\n**\n***\n****\n*****",
                "starter_code": "for row in range():\n    pass",
                "sample_input": "No input",
                "sample_output": "*\n**\n***\n****\n*****",
                "expected_output": "*\n**\n***\n****\n*****",
                "hint": "In each row, print '*' multiplied by the row number.",
                "keywords": ["for", "range", "print"],
            },
        ],
    },
    {
        "title": "Level 2",
        "subtitle": "Intermediate",
        "description": "Practice classic interview loops involving factorials, Fibonacci, primes, and nested iteration.",
        "questions": [
            {
                "id": "l2q1",
                "title": "Find factorial of a number",
                "problem": "Write a program to find the factorial of 5 using a for loop.",
                "starter_code": "n = 5\nfactorial = 1\n\nfor i in range():\n    pass\n\nprint(factorial)",
                "sample_input": "5",
                "sample_output": "120",
                "expected_output": "120",
                "hint": "Multiply factorial by each number from 1 to n.",
                "keywords": ["for", "factorial", "print"],
            },
            {
                "id": "l2q2",
                "title": "Print Fibonacci series",
                "problem": "Print the first 7 numbers of the Fibonacci series using a for loop.\nSequence starts with 0 and 1.",
                "starter_code": "a, b = 0, 1\n\nfor _ in range():\n    pass",
                "sample_input": "7",
                "sample_output": "0 1 1 2 3 5 8",
                "expected_output": "0 1 1 2 3 5 8",
                "hint": "After printing a value, update with a, b = b, a + b.",
                "keywords": ["for", "a, b", "print"],
            },
            {
                "id": "l2q3",
                "title": "Check whether a number is prime",
                "problem": "Use a for loop to check whether 29 is a prime number and print 'Prime' or 'Not Prime'.",
                "starter_code": "n = 29\nis_prime = True\n\nfor i in range():\n    pass\n\nprint(\"Prime\" if is_prime else \"Not Prime\")",
                "sample_input": "29",
                "sample_output": "Prime",
                "expected_output": "Prime",
                "hint": "Try dividing n by numbers from 2 to n - 1. If any divide evenly, it is not prime.",
                "keywords": ["for", "is_prime", "print"],
            },
            {
                "id": "l2q4",
                "title": "Count vowels in a word",
                "problem": "Given the string 'education', count how many vowels it contains using a for loop.",
                "starter_code": "word = \"education\"\nvowels = \"aeiou\"\ncount = 0\n\nfor ch in word:\n    pass\n\nprint(count)",
                "sample_input": "education",
                "sample_output": "5",
                "expected_output": "5",
                "hint": "Check whether each character exists inside the string 'aeiou'.",
                "keywords": ["for", "count", "print"],
            },
            {
                "id": "l2q5",
                "title": "Print a number triangle",
                "problem": "Use nested for loops to print the following pattern:\n1\n12\n123\n1234\n12345",
                "starter_code": "for row in range():\n    line = \"\"\n    for col in range():\n        pass\n    print(line)",
                "sample_input": "No input",
                "sample_output": "1\n12\n123\n1234\n12345",
                "expected_output": "1\n12\n123\n1234\n12345",
                "hint": "For each row, append numbers from 1 up to that row number.",
                "keywords": ["for", "line", "print"],
            },
        ],
    },
    {
        "title": "Level 3",
        "subtitle": "Advanced",
        "description": "Stretch into multi-step logic, pattern building, and efficient thinking with for-loop-heavy interview questions.",
        "questions": [
            {
                "id": "l3q1",
                "title": "Print prime numbers from 2 to 50",
                "problem": "Use nested for loops to print all prime numbers from 2 to 50.",
                "starter_code": "for n in range():\n    is_prime = True\n    for i in range():\n        pass\n    if is_prime:\n        print(n)",
                "sample_input": "No input",
                "sample_output": "2\n3\n5\n7\n11\n13\n17\n19\n23\n29\n31\n37\n41\n43\n47",
                "expected_output": "2\n3\n5\n7\n11\n13\n17\n19\n23\n29\n31\n37\n41\n43\n47",
                "hint": "For each number, test divisibility from 2 to n - 1 and skip non-primes.",
                "keywords": ["for", "is_prime", "print"],
            },
            {
                "id": "l3q2",
                "title": "Reverse a string word by word",
                "problem": "Given 'for loops are powerful', reverse the order of the words using a loop and print the result.",
                "starter_code": "text = \"for loops are powerful\"\nwords = text.split()\nreversed_words = []\n\nfor i in range():\n    pass\n\nprint(\" \".join(reversed_words))",
                "sample_input": "for loops are powerful",
                "sample_output": "powerful are loops for",
                "expected_output": "powerful are loops for",
                "hint": "Loop backward over the index positions of the words list.",
                "keywords": ["for", "range", "print"],
            },
            {
                "id": "l3q3",
                "title": "Floyd's triangle",
                "problem": "Print Floyd's triangle for 5 rows using nested for loops.\nExpected pattern:\n1\n2 3\n4 5 6\n7 8 9 10\n11 12 13 14 15",
                "starter_code": "current = 1\n\nfor row in range():\n    line = []\n    for col in range():\n        pass\n    print(\" \".join(line))",
                "sample_input": "5",
                "sample_output": "1\n2 3\n4 5 6\n7 8 9 10\n11 12 13 14 15",
                "expected_output": "1\n2 3\n4 5 6\n7 8 9 10\n11 12 13 14 15",
                "hint": "Keep a running number and increase it after every append.",
                "keywords": ["for", "current", "print"],
            },
            {
                "id": "l3q4",
                "title": "Factorial series from 1 to 5",
                "problem": "Use loops to print the factorial of every number from 1 to 5.\nOutput should be in the format: 1! = 1",
                "starter_code": "for n in range():\n    factorial = 1\n    for i in range():\n        pass\n    print(f\"{n}! = {factorial}\")",
                "sample_input": "No input",
                "sample_output": "1! = 1\n2! = 2\n3! = 6\n4! = 24\n5! = 120",
                "expected_output": "1! = 1\n2! = 2\n3! = 6\n4! = 24\n5! = 120",
                "hint": "Use one loop for the current number and another loop to build its factorial.",
                "keywords": ["for", "factorial", "print"],
            },
            {
                "id": "l3q5",
                "title": "Centered pyramid pattern",
                "problem": "Use for loops to print a centered star pyramid with 5 rows.\n    *\n   ***\n  *****\n *******\n*********",
                "starter_code": "rows = 5\n\nfor i in range():\n    pass",
                "sample_input": "5",
                "sample_output": "    *\n   ***\n  *****\n *******\n*********",
                "expected_output": "    *\n   ***\n  *****\n *******\n*********",
                "hint": "Each line needs spaces first, then an odd number of stars.",
                "keywords": ["for", "print", "rows"],
            },
        ],
    },
]


def create_log(*, username: str, event_type: str, question: str = "", advice: str = "", chatbot_reply: str = "", success: bool = True) -> None:
    ChatLog.objects.create(
        username=username,
        event_type=event_type,
        question=question,
        advice=advice,
        chatbot_reply=chatbot_reply,
        success=success,
    )


def index(request):
    return render(request, "chatbot/index.html", {})


def python_practice(request):
    return render(
        request,
        "chatbot/python_practice.html",
        {"levels": PYTHON_FOR_LOOP_LEVELS},
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect("index")

    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        auth_login(request, user)
        create_log(
            username=user.username,
            event_type=ChatLog.LOGIN,
            chatbot_reply="User signed in successfully.",
            success=True,
        )
        messages.success(request, f"Welcome {user.username}")
        return redirect("index")

    return render(
        request,
        "chatbot/login.html",
        {"form": form, "active_tab": "login"},
    )


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("index")

    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        auth_login(request, user)
        create_log(
            username=user.username,
            event_type=ChatLog.SIGNUP,
            chatbot_reply="New user account created successfully.",
            success=True,
        )
        messages.success(request, "Signup process completed. You can now use SymptoTrack AI.")
        return redirect("index")

    return render(
        request,
        "chatbot/signup.html",
        {"form": form, "active_tab": "signup"},
    )


def logout_view(request):
    if request.user.is_authenticated:
        create_log(
            username=request.user.username,
            event_type=ChatLog.LOGOUT,
            chatbot_reply="User signed out successfully.",
            success=True,
        )
    auth_logout(request)
    messages.success(request, "You have been signed out.")
    return redirect("login")


@require_GET
def chat_data(request):
    question = request.GET.get("mytext", "")
    username = request.user.username if request.user.is_authenticated else "guest"
    success, reply, predicted_label = predict_disease(question)

    if request.user.is_authenticated:
        create_log(
            username=username,
            event_type=ChatLog.CHAT,
            question=question,
            advice=predicted_label,
            chatbot_reply=reply,
            success=success,
        )

    return JsonResponse({"reply": reply, "success": success})


@login_required(login_url="login")
def view_logs(request):
    logs = ChatLog.objects.filter(username=request.user.username)[:50]
    return render(request, "chatbot/logs.html", {"logs": logs})
