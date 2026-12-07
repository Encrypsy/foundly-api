
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Location
from .serializer import LocationSerializer

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class LocationListAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="Mendapatkan semua lokasi",
        operation_description="Mengambil seluruh data lokasi yang terdaftar di Foundly.",
        responses={
            200: LocationSerializer(many=True),
        }
    )
    def get(self, request):
        datas = Location.objects.all()
        serializer = LocationSerializer(datas, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    @swagger_auto_schema(
        operation_summary="Menambahkan lokasi baru",
        operation_description="Membuat data lokasi baru untuk laporan barang hilang atau ditemukan.",
        request_body=LocationSerializer,
        responses={
            201: openapi.Response(
                description="Lokasi berhasil dibuat."
            ),
            400: "Validasi gagal."
        }
    )
    def post(self, request):
        data = LocationSerializer(data=request.data)

        if data.is_valid():
            data.save()

            return Response(
                'DATA BERHASIL DIBUAT',
                status=status.HTTP_201_CREATED
            )

        return Response(
            data.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class LocationDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Location.objects.get(id=pk)
        except Location.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_summary="Mendapatkan detail lokasi",
        operation_description="Mengambil satu data lokasi berdasarkan ID.",
        responses={
            200: LocationSerializer(),
            404: "Lokasi tidak ditemukan."
        }
    )
    def get(self, request, pk):
        data = self.get_object(pk=pk)

        if data is None:
            return Response(
                {'detail': 'Lokasi tidak muncul'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = LocationSerializer(data)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    @swagger_auto_schema(
        operation_summary="Memperbarui lokasi",
        operation_description="Memperbarui seluruh field lokasi berdasarkan ID.",
        request_body=LocationSerializer,
        responses={
            200: LocationSerializer(),
            400: "Validasi gagal.",
            404: "Lokasi tidak ditemukan."
        }
    )
    def put(self, request, pk):
        lokasi = self.get_object(pk=pk)

        if lokasi is None:
            return Response(
                {'detail': 'Lokasi tidak muncul'},
                status=status.HTTP_404_NOT_FOUND
            )

        data = LocationSerializer(lokasi, data=request.data)

        if data.is_valid():
            data.save()

            return Response(
                data.data,
                status=status.HTTP_200_OK
            )

        return Response(
            data.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    @swagger_auto_schema(
        operation_summary="Memperbarui sebagian lokasi",
        operation_description="Memperbarui field tertentu dari lokasi berdasarkan ID.",
        request_body=LocationSerializer,
        responses={
            200: LocationSerializer(),
            400: "Validasi gagal.",
            404: "Lokasi tidak ditemukan."
        }
    )
    def patch(self, request, pk):
        lokasi = self.get_object(pk=pk)

        if lokasi is None:
            return Response(
                {'detail': 'Lokasi tidak muncul'},
                status=status.HTTP_404_NOT_FOUND
            )

        data = LocationSerializer(
            lokasi,
            data=request.data,
            partial=True
        )

        if data.is_valid():
            data.save()

            return Response(
                data.data,
                status=status.HTTP_200_OK
            )

        return Response(
            data.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    @swagger_auto_schema(
        operation_summary="Menghapus lokasi",
        operation_description="Menghapus satu data lokasi berdasarkan ID.",
        responses={
            204: "Lokasi berhasil dihapus.",
            404: "Lokasi tidak ditemukan."
        }
    )
    def delete(self, request, pk):
        data = self.get_object(pk=pk)

        if data is None:
            return Response(
                {'detail': 'Data tidak ditemukan'},
                status=status.HTTP_404_NOT_FOUND
            )

        data.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
