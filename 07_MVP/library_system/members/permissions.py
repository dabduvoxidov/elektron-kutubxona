from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


def is_librarian(user):
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    member = getattr(user, "member", None)
    return bool(member and member.role == "kutubxonachi")


class LibrarianRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Kirmagan -> login sahifasi; kitobxon -> 403 (NFR-03)."""
    def test_func(self):
        return is_librarian(self.request.user)
