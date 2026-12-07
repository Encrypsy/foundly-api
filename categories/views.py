from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Categories
from .serializer import CategorySerializer

from drf_yasg.utils import swagger_auto_schema
# from drf_yasg import openapi


class CategoryListAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="Mendapatkan semua kategori",
        operation_description="Mengambil seluruh kategori barang yang tersedia di Foundly.",
        responses={
            200: CategorySerializer(many=True),
        }
    )
    def get(self, request):
        categories = Categories.objects.all()

        serializer = CategorySerializer(
            categories,
            many=True
        )

        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Membuat kategori baru",
        operation_description="Menambahkan kategori barang baru ke dalam sistem Foundly.",
        request_body=CategorySerializer,
        responses={
            201: CategorySerializer(),
            400: "Validasi gagal."
        }
    )
    def post(self, request):
        serializer = CategorySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class CategoryDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Categories.objects.get(pk=pk)
        except Categories.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_summary="Mendapatkan detail kategori",
        operation_description="Mengambil satu kategori berdasarkan ID.",
        responses={
            200: CategorySerializer(),
            404: "Category not found."
        }
    )
    def get(self, request, pk):
        category = self.get_object(pk)

        if category is None:
            return Response(
                {"detail": "Category not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CategorySerializer(category)

        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Memperbarui kategori",
        operation_description="Memperbarui seluruh field kategori berdasarkan ID.",
        request_body=CategorySerializer,
        responses={
            200: CategorySerializer(),
            400: "Validasi gagal.",
            404: "Category not found."
        }
    )
    def put(self, request, pk):
        category = self.get_object(pk)

        if category is None:
            return Response(
                {"detail": "Category not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CategorySerializer(
            category,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    @swagger_auto_schema(
        operation_summary="Memperbarui sebagian kategori",
        operation_description="Memperbarui field tertentu tanpa harus mengirim seluruh data kategori.",
        request_body=CategorySerializer,
        responses={
            200: CategorySerializer(),
            400: "Validasi gagal.",
            404: "Category not found."
        }
    )
    def patch(self, request, pk):
        category = self.get_object(pk)

        if category is None:
            return Response(
                {"detail": "Category not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CategorySerializer(
            category,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    @swagger_auto_schema(
        operation_summary="Menghapus kategori",
        operation_description="Menghapus kategori berdasarkan ID.",
        responses={
            204: "Category successfully deleted.",
            404: "Category not found."
        }
    )
    def delete(self, request, pk):
        category = self.get_object(pk)

        if category is None:
            return Response(
                {"detail": "Category not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        category.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
