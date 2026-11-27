from .permissions import is_librarian


def role(request):
    return {"is_lib": is_librarian(request.user)}
