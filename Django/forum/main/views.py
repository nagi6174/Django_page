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
    context = {
        "topic_id":topic_id,
        "messages": messages,
    }
    return render(request, "main/forum.html", context)