from rest_framework.response import Response
from rest_framework.views import APIView


class WomenAPIView(APIView):
    def get(self, request):
        return Response({"title": "Angelina Jolie"})

    def post(self, request):
        return Response({"title": "Jennifer Shrader  Lawrence"})


# class WomenAPIView(generics.ListAPIView):
#     queryset = Women.objects.all()
#     serializer_class = WomenSerializer
