from drf_spectacular.utils import OpenApiResponse, extend_schema, extend_schema_view
from rest_framework.generics import CreateAPIView, DestroyAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework.permissions import AllowAny

from apps.users.models import User
from apps.users.permissions import IsSelfOrAdmin
from apps.users.serializers import PrivateUserSerializer, PublicUserSerializer


@extend_schema(
    tags=["Пользователи"],
    description="Регистрация нового пользователя",
    responses={201: PublicUserSerializer},
)
class UserCreateAPIView(CreateAPIView):
    """Регистрация пользователя через API."""

    serializer_class = PublicUserSerializer
    queryset = User.objects.all()
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        """Сохранение пользователя с хешированием пароля."""

        user = serializer.save()
        user.set_password(serializer.validated_data["password"])
        user.save()


@extend_schema(
    tags=["Пользователи"],
    description="Получение списка пользователей",
    responses={200: PublicUserSerializer(many=True)},
)
class UserListAPIView(ListAPIView):
    """API список пользователей."""

    queryset = User.objects.all()
    serializer_class = PublicUserSerializer


@extend_schema(
    tags=["Пользователи"],
)
@extend_schema_view(
    retrieve=extend_schema(
        description=(
            "Получение профиля пользователя. "
            "Владелец видит расширенную информацию, "
            "остальные — публичные данные."
        ),
        responses={
            200: PublicUserSerializer,
            401: OpenApiResponse(description="Неавторизован"),
            404: OpenApiResponse(description="Пользователь не найден"),
        },
    )
)
class UserRetrieveAPIView(RetrieveAPIView):
    """API профиль пользователя."""

    queryset = User.objects.all()

    def get_serializer_class(self):
        """Выбор сериализатора по правам доступа."""

        if self.request.user == self.get_object():
            return PrivateUserSerializer
        return PublicUserSerializer


@extend_schema(
    tags=["Пользователи"],
    description="Обновление профиля пользователя (только владелец или администратор)",
    responses={
        200: PrivateUserSerializer,
        403: OpenApiResponse(description="Нет прав доступа"),
    },
)
class UserUpdateAPIView(UpdateAPIView):
    """API обновление профиля пользователя."""

    queryset = User.objects.all()
    serializer_class = PrivateUserSerializer
    permission_classes = (IsSelfOrAdmin,)


@extend_schema(
    tags=["Пользователи"],
    description="Удаление пользователя (только владелец или администратор)",
    responses={
        204: OpenApiResponse(description="Пользователь удалён"),
        403: OpenApiResponse(description="Нет прав доступа"),
    },
)
class UserDestroyAPIView(DestroyAPIView):
    """API удаление пользователя."""

    queryset = User.objects.all()
    permission_classes = (IsSelfOrAdmin,)
