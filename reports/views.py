from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ItemReport
from .serializer import ReportSerializer

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

class ItemReportListAPIView(APIView):
    
    @swagger_auto_schema(
        operation_summary="Mendapatkan semua laporan",
        operation_description="Mengambil seluruh data laporan barang hilang dan ditemukan.",
        responses={
            200: ReportSerializer(many=True),
        }
    )
    def get(self, request):
        datas = ItemReport.objects.all()
        s = ReportSerializer(datas, many=True)
        
        return Response(s.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(
        operation_summary="Membuat laporan baru",
        operation_description="Menambahkan laporan barang hilang atau ditemukan.",
        request_body=ReportSerializer,
        responses={
            201: openapi.Response(
                description="Data berhasil dibuat."
            ),
            400: "Validasi gagal."
        }
    )
    def post(self, request):
        data = ReportSerializer(data=request.data)
        
        if data.is_valid():
            data.save()
            
            return Response(
                'DATA BERHASIL DIBUAT',
                status=status.HTTP_201_CREATED
            )
            
class ItemReportDetailAPIView(APIView):
    
    def get_object(self, pk):
        try:
            return ItemReport.objects.get(id=pk)
        except ItemReport.DoesNotExist:
            return None
    
    @swagger_auto_schema(
        operation_summary="Mendapatkan detail laporan",
        operation_description="Mengambil satu laporan berdasarkan ID.",
        responses={
            200: ReportSerializer(),
            404: "Data tidak ditemukan."
        }
    )
    def get(self, request, pk):
        data = self.get_object(pk=pk)
        
        if data is None:
            return Response(
                {
                    'detail': 'Data tidak ditemukan'
                },
                status=status.HTTP_404_NOT_FOUND
            )
            
        s = ReportSerializer(data)
        
        return Response(s.data)
    
    @swagger_auto_schema(
        operation_summary="Memperbarui laporan",
        operation_description="Memperbarui seluruh field laporan berdasarkan ID.",
        request_body=ReportSerializer,
        responses={
            200: "Data berhasil diperbarui.",
            400: "Validasi gagal.",
            404: "Data tidak ditemukan."
        }
    )
    def put(self, request, pk):
        item = self.get_object(pk=pk)
        
        if item is None:
            return Response(
                {
                    'detail': 'Item tidak ditemukan'
                },
                status=status.HTTP_404_NOT_FOUND
            )        
        
        data = ReportSerializer(item, data=request.data)
        
        if data.is_valid():
            data.save()

            return Response(
                'DATA BERHASIL DPERBARUI',
                data.data,
                status=status.HTTP_201_CREATED
            )
        
        return Response(
            data.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    @swagger_auto_schema(
        operation_summary="Memperbarui sebagian laporan",
        operation_description="Memperbarui field tertentu tanpa harus mengirim seluruh data.",
        request_body=ReportSerializer,
        responses={
            200: "Data berhasil diperbarui.",
            400: "Validasi gagal.",
            404: "Data tidak ditemukan."
        }
    )
    def patch(self, request, pk):
        item = self.get_object(pk=pk)
        
        if item is None:
            return Response(
                {
                    'detail': 'Item tidak ditemukan'
                },
                status=status.HTTP_404_NOT_FOUND
            )        
        
        data = ReportSerializer(item, data=request.data, partial=True)
        
        if data.is_valid():
            data.save()

            return Response(
                'DATA BERHASIL DPERBARUI',
                data.data,
                status=status.HTTP_201_CREATED
            )
        
        return Response(
            data.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
    @swagger_auto_schema(
        operation_summary="Menghapus laporan",
        operation_description="Menghapus satu laporan berdasarkan ID.",
        responses={
            204: "Data berhasil dihapus.",
            404: "Data tidak ditemukan."
        }
    )
    def delete(self, request, pk):
        data = self.get_object(pk=pk)
        
        if data is None:
            return Response(
                {
                    'detail': 'Data tidak ditemukan'
                }, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        data.delete()
        
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
            
                