# from rest_framework import generics, permissions, status, mixins, filters
# from rest_framework.response import Response
# from django.contrib.auth import get_user_model
# from .serializers import RegisterSerializer, UserSerializer, ChangePasswordSerializer
# from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# from .permissions import IsAdmin
# from drf_spectacular.utils import extend_schema, OpenApiResponse

# User = get_user_model()


# # --- Custom JWT Login Serializer ---
# class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
#     @classmethod
#     def get_token(cls, user):
#         token = super().get_token(user)
#         token['role'] = user.role
#         token['username'] = user.username
#         return token

#     def validate(self, attrs):
#         data = super().validate(attrs)
#         data['user'] = UserSerializer(self.user).data
#         return data


# @extend_schema(
#     tags=["Users"],
#     description="Login with username & password. Returns tokens and user info."
# )
# class LoginView(TokenObtainPairView):
#     serializer_class = CustomTokenObtainPairSerializer
#     permission_classes = [permissions.AllowAny]


# @extend_schema(
#     tags=["Users"],
#     description="Register a new user. Default role = customer."
# )
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = RegisterSerializer
#     permission_classes = [permissions.AllowAny]


# @extend_schema(
#     tags=["Users"],
#     description="Get or update your own profile."
# )
# class MeView(mixins.RetrieveModelMixin,
#              mixins.UpdateModelMixin,
#              generics.GenericAPIView):
#     serializer_class = UserSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_object(self):
#         return self.request.user

#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)

#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)

#     def patch(self, request, *args, **kwargs):
#         return self.partial_update(request, *args, **kwargs)


# @extend_schema(
#     tags=["Users"],
#     description="List all users with search by username/first/last name. Admin only."
# )
# class UserListView(generics.ListAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = [IsAdmin]
#     filter_backends = [filters.SearchFilter]
#     search_fields = ['username', 'first_name', 'last_name']


# @extend_schema(
#     tags=["Users"],
#     description="Delete a user by ID (admin only)."
# )
# class UserDeleteView(generics.DestroyAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = [IsAdmin]
#     lookup_field = 'pk'


# @extend_schema(
#     tags=["Users"],
#     description="Update a user's role (admin only)."
# )
# class UpdateRoleView(mixins.UpdateModelMixin,
#                      generics.GenericAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = [IsAdmin]
#     lookup_field = 'pk'

#     def patch(self, request, *args, **kwargs):
#         return self.partial_update(request, *args, **kwargs)


# @extend_schema(
#     tags=["Users"],
#     description="Update user details (admin only)."
# )
# class UserUpdateView(mixins.UpdateModelMixin,
#                      generics.GenericAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = [IsAdmin]
#     lookup_field = 'pk'

#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)

#     def patch(self, request, *args, **kwargs):
#         return self.partial_update(request, *args, **kwargs)


# @extend_schema(
#     tags=["Users"],
#     description="Change your password. Requires old_password and new_password."
# )
# class ChangePasswordView(generics.UpdateAPIView):
#     serializer_class = ChangePasswordSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_object(self):
#         return self.request.user

#     def update(self, request, *args, **kwargs):
#         user = self.get_object()
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         if not user.check_password(serializer.validated_data['old_password']):
#             return Response({'old_password': ['Wrong password.']},
#                             status=status.HTTP_400_BAD_REQUEST)

#         user.set_password(serializer.validated_data['new_password'])
#         user.save()
#         return Response({'detail': 'Password updated successfully.'}, status=status.HTTP_200_OK)
from rest_framework import generics, permissions, status, mixins, filters
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer, UserSerializer, ChangePasswordSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .permissions import IsAdmin
from drf_spectacular.utils import extend_schema
from rest_framework.exceptions import PermissionDenied

User = get_user_model()


# --- Custom JWT Login Serializer ---
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['role'] = user.role
        token['username'] = user.username
        return token

    def validate(self, attrs):
        data = super().validate(attrs)

        # ✅ Prevent blocked users from logging in
        if self.user.is_blocked:
            raise PermissionDenied("Your account is blocked. Please contact admin.")

        data['user'] = UserSerializer(self.user).data
        return data


@extend_schema(
    tags=["Users"],
    description="Login with username & password. Returns tokens and user info."
)
class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(
    tags=["Users"],
    description="Register a new user. Default role = customer."
)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(
    tags=["Users"],
    description="Get or update your own profile."
)
class MeView(mixins.RetrieveModelMixin,
             mixins.UpdateModelMixin,
             generics.GenericAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


@extend_schema(
    tags=["Users"],
    description="List all users with search by username/first/last name. Admin only."
)
class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]
    filter_backends = [filters.SearchFilter]
    search_fields = ['username', 'first_name', 'last_name']


@extend_schema(
    tags=["Users"],
    description="Delete a user by ID (admin only)."
)
class UserDeleteView(generics.DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'


@extend_schema(
    tags=["Users"],
    description="Update a user's role (admin only)."
)
class UpdateRoleView(mixins.UpdateModelMixin,
                     generics.GenericAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


@extend_schema(
    tags=["Users"],
    description="Update user details (admin only)."
)
class UserUpdateView(mixins.UpdateModelMixin,
                     generics.GenericAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


@extend_schema(
    tags=["Users"],
    description="Change your password. Requires old_password and new_password."
)
class ChangePasswordView(generics.UpdateAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        if not user.check_password(serializer.validated_data['old_password']):
            return Response({'old_password': ['Wrong password.']},
                            status=status.HTTP_400_BAD_REQUEST)

        user.set_password(serializer.validated_data['new_password'])
        user.save()
        return Response({'detail': 'Password updated successfully.'}, status=status.HTTP_200_OK)


# ✅ NEW: Block / Unblock User (Admin only)
@extend_schema(
    tags=["Users"],
    description="Toggle block/unblock a user by ID (admin only)."
)
class BlockUnblockUserView(generics.UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]
    lookup_field = 'pk'

    def patch(self, request, *args, **kwargs):
        user = self.get_object()
        user.is_blocked = not user.is_blocked
        user.save()
        return Response(
            {"message": f"User {'blocked' if user.is_blocked else 'unblocked'} successfully."},
            status=status.HTTP_200_OK,
        )
