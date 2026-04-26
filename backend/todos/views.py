from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import get_object_or_404
from .serializers import TodoSerializer
from .models import Todo


@api_view(["GET", "POST"])
def todo_list(request):
    if request.method == "GET":
        todos = Todo.objects.filter(user=request.user)
        serializer = TodoSerializer(todos, many=True)
        return Response(
            {"message": "Successful", "todos": serializer.data},
            status=status.HTTP_200_OK,
        )

    elif request.method == "POST":
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            todo = serializer.save(user=request.user)
            return Response(
                {
                    "message": f"{todo.title} created successfully",
                    "todo": TodoSerializer(todo).data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PATCH", "DELETE"])
def todo_detail(request, pk):
    todo = get_object_or_404(Todo, id=pk, user=request.user)

    if request.method == "PATCH":
        serializer = TodoSerializer(todo, data=request.data, partial=True)
        if serializer.is_valid():
            todo = serializer.save()
            return Response(
                {
                    "message": f"{todo.title} updated successfully",
                    "todo": TodoSerializer(todo).data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        todo.delete()
        return Response(
            {"message": f"{todo.title} deleted successfully"}, status=status.HTTP_200_OK
        )
