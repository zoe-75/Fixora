from rest_framework import serializers
from .models import Issue, Cause, Fix



class CauseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cause
        fields = "__all__"


class FixSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fix
        fields = "__all__"


class IssueSerializer(serializers.ModelSerializer):
    causes = CauseSerializer(many=True, read_only=True)
    fixes = FixSerializer(many=True, read_only=True)

    class Meta:
        model = Issue
        fields = "__all__"