from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from rest_framework import serializers
from sqlparse.formatter import validate_options

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'confirm_password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("Passwordlar mos emas")
        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user




class PasswordResetSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["email"]

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Bunday email mavjud emas."
            )

        return value

    def create(self, validated_data):
        user = User.objects.filter(
            email=validated_data["email"]
        ).first()

        if not user:
            raise serializers.ValidationError({
                "email": "User with this email does not exist."
            })

        token = default_token_generator.make_token(user)

        send_mail(
            subject="Password Reset",
            message=f"Password reset token: {token}",
            from_email=None,
            recipient_list=[user.email],
        )

        return user