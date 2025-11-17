class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response   # constructor runs once

    def __call__(self, request):
        print("Before view:", request.path)   # request phase
        response = self.get_response(request) # run view
        print("After view:", response.status_code)  # response phase
        return response
