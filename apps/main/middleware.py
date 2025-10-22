from django.contrib import messages


class ClearMessagesMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        self._clear_messages(request)

        return response

    def _clear_messages(self, request):
        """
        Помечает все сообщения как использованные, чтобы они не показывались снова.
        """
        try:
            if hasattr(request, "_messages"):
                storage = messages.get_messages(request)
                list(storage)
                storage.used = True

                self._force_clear_storage(storage)

        except Exception as e:
            print(f"Error clearing messages: {e}")

    def _force_clear_storage(self, storage):
        """
        Принудительная очистка хранилища сообщений.
        """
        try:
            if hasattr(storage, "_loaded_data"):
                storage._loaded_data = []
            if hasattr(storage, "_queued_messages"):
                storage._queued_messages = []
            if hasattr(storage, "used"):
                storage.used = True
        except Exception as e:
            print(f"Error in force clear: {e}")
