from django.http import HttpResponse

def index(request):
    return HttpResponse("""
        <h1>About Me</h1>
        <p><strong>Name:</strong> Salman Ahmed</p>
        <p><strong>University:</strong> University of Sunderland (UoS)</p>
        <p><strong>Experience:</strong> My experience at UoS has been great so far! I’ve learned Django, Git, and CI/CD automation.</p>
    """)
