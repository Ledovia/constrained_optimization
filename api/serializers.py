from rest_framework import serializers

class TestParamsSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=250)
    content = serializers.CharField(max_length=500)

#{"objective_function" : [c1,c2], "left_hand_inequalities": [[c3,c4],[c5,c6]], "right_hand_inequalities": [[c7,c8]]}
class OptimizationParamsSerializer(serializers.Serializer):
    objective_function = serializers.ListField()
    left_hand_inequalities = serializers.ListField(child=serializers.ListField())
    right_hand_inequalitis = serializers.ListField(child=serializers.ListField())