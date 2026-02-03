from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import EquipmentDataset
from .serializers import EquipmentDatasetSerializer
import pandas as pd
from io import StringIO

# ---------------- CSV Upload ---------------- #
class UploadCSVView(APIView):
    permission_classes = []  # Public access for now

    def post(self, request):
        file = request.FILES.get('file')
        if not file:
            return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

        # Read CSV using pandas
        df = pd.read_csv(file)

        # Generate summary
        summary = {
            "total_count": len(df),
            "avg_flowrate": df['Flowrate'].mean(),
            "avg_pressure": df['Pressure'].mean(),
            "avg_temperature": df['Temperature'].mean(),
            "type_distribution": df['Type'].value_counts().to_dict()
        }

        # Save dataset in DB
        dataset = EquipmentDataset.objects.create(
            file_name=file.name,
            summary=summary,
            csv_data=df.to_csv(index=False)  # store CSV as string
        )

        # Keep only last 5 datasets
        all_datasets = EquipmentDataset.objects.order_by('-id')
        if all_datasets.count() > 5:
            for old in all_datasets[5:]:
                old.delete()

        return Response({"message": "CSV uploaded successfully", "summary": summary}, status=status.HTTP_201_CREATED)

# ---------------- Last 5 Datasets ---------------- #
class Last5DatasetsView(APIView):
    permission_classes = [permissions.AllowAny]  # Change to IsAuthenticated if needed

    def get(self, request):
        datasets = EquipmentDataset.objects.order_by('-id')[:5]
        serializer = EquipmentDatasetSerializer(datasets, many=True)
        return Response(serializer.data)

# ---------------- Summary View for Frontend ---------------- #
class SummaryView(APIView):
    permission_classes = []  # Public for now

    def get(self, request):
        # Get the latest dataset
        datasets = EquipmentDataset.objects.order_by('-id')[:5]
        if not datasets:
            return Response({"summary": None, "type_distribution": None, "data": []}, status=status.HTTP_200_OK)

        latest = datasets[0]
        # Convert stored CSV string back to DataFrame
        df = pd.read_csv(StringIO(latest.csv_data))

        summary = {
            "total_count": len(df),
            "avg_flowrate": df['Flowrate'].mean(),
            "avg_pressure": df['Pressure'].mean(),
            "avg_temperature": df['Temperature'].mean(),
        }

        type_distribution = df['Type'].value_counts().to_dict()
        data = df.to_dict(orient='records')  # for DataTable

        return Response({
            "summary": summary,
            "type_distribution": type_distribution,
            "data": data
        }, status=status.HTTP_200_OK)
