from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import TestParamsSerializer, OptimizationParamsSerializer
from .optimization import optimize

@api_view(['POST'])
def test_post_action(request):
    serializer = TestParamsSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    response_payload = {
        "status":"success",
        "message":"Data received successfully, here it is!",
        "processed_data": serializer.data

    }

    return Response(response_payload, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def run_optimization(request):
    
    serializer  = OptimizationParamsSerializer(data=request.data)
    serializer.is_valid(raise_exeption=True)

    result = optimize(serializer.validated_data)

    response_payload = {
            "status" : "success",
            "message" : "Optimization succeeded",
            "process_data" : result
    }

    return Response(response_payload, status=status.HTTP_201_CREATED)