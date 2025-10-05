from rest_framework.renderers import JSONRenderer
class BrandedJSONRenderer(JSONRenderer):
    def render(self,data,accepted_media_type=None,renderer_context=None):
        response={"brand":"Aura Booking API","version":"v1.0","response":data}
        return super().render(response,accepted_media_type,renderer_context)
