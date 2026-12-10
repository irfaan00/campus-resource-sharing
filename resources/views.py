from django.shortcuts import render


def resource_list(request):
    items = [
        "Casio fx-991EX Scientific Calculator",
        "Arduino Uno R3 Starter Kit",
        "Operating System Concepts (Silberschatz)",
    ]
    context = {
        "sample_items": items,
    }
    return render(request, "resources/home.html", context)
