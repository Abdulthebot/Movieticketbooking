from rest_framework.views import exception_handler
def branded_exception_handler(exc,context):
    response=exception_handler(exc,context)
    if response is not None:
        response.data={"brand":"Aura Booking API","version":"v1.0","errors":response.data}
    return response
