from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Todo

# Todo CRUD operation

def get_todos(request):
    if request.method == "GET":
    
        todos = list(Todo.objects.values("id", "title", "description","author","created_at"))
        return JsonResponse({"message": "Get todos successful", "data": todos})
    else:
        return JsonResponse({"message": "invalid method"}, status=405)

def post_todos(request):
    if request.method == "POST":
        json_data = request.body.decode("utf-8")
        todo = json.loads(json_data)

        Todo.objects.create(
            title=todo["title"],
            description=todo.get("description", ""),
            author=todo["author"]
        )

        return JsonResponse({"message": "Todo created successfully"}, status=201)
    else:
        return JsonResponse({"message": "invalid method"}, status=405)

def update_todos(request, id):
    if request.method == "PUT":
        json_data = request.body.decode("utf-8")
        todo = json.loads(json_data)

        try:
            get_todo_by_id = Todo.objects.get(id=id)
        except Todo.DoesNotExist:
            return JsonResponse({"message": "Todo not found"}, status=404)

        get_todo_by_id.title = todo["title"]
        get_todo_by_id.description = todo.get("description", "")
        get_todo_by_id.author = todo["author"]

        get_todo_by_id.save()

        return JsonResponse({"message": "Todo updated successfully"}, status=200)
    else:
        return JsonResponse({"message": "invalid method"}, status=405)
    
def delete_todos(request, id):
    if request.method == "DELETE":
        try:
            get_todo_by_id = Todo.objects.get(id=id)
        except Todo.DoesNotExist:
            return JsonResponse({"message": "Todo not found"}, status=404)

        get_todo_by_id.delete()

        return JsonResponse({"message": "deleted successfully"}, status=204)
    else:
        return JsonResponse({"message": "invalid method"}, status=405)
