from django.shortcuts import render

from .models import Topic, Message

# Create your views here.
def index(request):
    TOPIC_LIST = Topic.objects.all()
    context = {
        "topics": TOPIC_LIST,
    }
    return render(request, "main/index.html", context)

def forum(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    messages = Message.objects.filter(topic=topic).order_by('created_at')
    if request.method == "POST":
        message = request.POST["message"]
        Message.objects.create(
            topic=topic,
            content=message,
        )
    context = {
        "topic":topic,
        "messages": messages,
    }
    return render(request, "main/forum.html", context)