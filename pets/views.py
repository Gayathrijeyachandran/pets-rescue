from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Initial sample users
USERS = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
    {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
    {"id": 4, "name": "Diana", "email": "diana@example.com"},
    {"id": 5, "name": "Ethan", "email": "ethan@example.com"}
]

@csrf_exempt
def user_list(request):
    global USERS
    if request.method == "GET":
        return JsonResponse(USERS, safe=False)

    elif request.method == "POST":
        try:
            body = json.loads(request.body)
            new_id = max(user["id"] for user in USERS) + 1
            new_user = {
                "id": new_id,
                "name": body.get("name"),
                "email": body.get("email")
            }
            USERS.append(new_user)
            return JsonResponse(new_user, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)




