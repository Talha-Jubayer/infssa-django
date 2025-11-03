# views.py
from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from .forms import UserProfileForm
from web_project import TemplateLayout
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponseRedirect
from rest_framework import viewsets, filters
from .models import UserProfile
from .serializers import UserProfileSerializer
from rest_framework import generics
from django.views.generic import TemplateView
from django.contrib.auth.mixins import PermissionRequiredMixin
# from apps.profiles.models import UserProfile
from rest_framework.response import Response
from rest_framework import status
from django.forms.models import model_to_dict
from django.http import HttpResponse
from weasyprint import HTML

# Create User
# class UserProfilesCreate(FormView):
#     template_name = 'create_profile.html'
#     form_class = UserProfileForm
#     success_url = reverse_lazy('profile')

#     def form_valid(self, form):
#         form.save()
#         messages.success(self.request, 'Profile Added successfully!')
#         # For example, save the data to the database
#         return super().form_valid(form)

#     def form_invalid(self, form):
#         messages.error(self.request, 'Error!!!! ')
#         return self.render_to_response(self.get_context_data(form=form))

#     def get_context_data(self, **kwargs):
#         context = TemplateLayout.init(self, super().get_context_data(**kwargs))
#         return context

# Update User
class UserProfilesUpdate(PermissionRequiredMixin, TemplateView):
    permission_required = ("profiles.update_profile")

    def get_context_data(self, **kwargs):
        context = TemplateLayout.init(self, super().get_context_data(**kwargs))
        context['profile'] = self.get_profile(self.kwargs['pk'])
        return context

    # def post(self, request, pk):
    #     transaction = self.get_transaction(pk)
    #     # form = TransactionForm(request.POST, instance=transaction)
    #     # if form.is_valid():
    #     #     if not self.transaction_exists(form.cleaned_data, transaction):
    #     #         form.save()
    #     #         messages.success(request, 'Transaction Updated')
    #     #     else:
    #     #         messages.error(request, 'Transaction Already Exists')
    #     # else:
    #     #     messages.error(request, 'Transaction Failed')
    #     # return redirect('transactions')


class UserProfilerViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['infs_batch','blood_group']
    # ordering = ['du_session']  # Default ordering
    def get_queryset(self):
        queryset = UserProfile.objects.all()
        du_session = self.request.query_params.get('du_session')
        # infs_batch = self.request.query_params.get('infs_batch')
        blood_group = self.request.query_params.get('blood_group')

        if du_session:
            queryset = queryset.filter(du_session=du_session)

        # if infs_batch:
        #     queryset = queryset.filter(infs_batch=infs_batch)

        if blood_group:
            queryset = queryset.filter(blood_group=blood_group)

        return queryset

class UserProfileDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def post(self, request):
        serializer = UserProfileSerializer(data=request.data)
        if serializer.is_valid():
            # Here, you can do something with the data (save to DB, etc.)
            email = serializer.validated_data.get('email')
            user = UserProfile.objects.get(email=email)

            instance_dict = model_to_dict(user, exclude=['photo'])

            if user.photo:
                instance_dict['photo_url'] = user.photo.url

            # print(instance_dict)
            data = {
                "message": "Data received successfully!",
                "received_data": instance_dict,
                }
            return Response(data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def generate_membership_card(request, user_id):
    # Get the user profile by ID
    user_profile = UserProfile.objects.get(id=user_id)

    # Prepare context for the template
    context = {
        'user_name': user_profile.full_name,
        'user_session': user_profile.du_session,
        'profile_id': user_profile.profile_id,
        'registration_number': user_profile.registation_number,
        'user_photo_url': user_profile.photo.url if user_profile.photo else '',
    }

    # Render the HTML template with user details
    html_content = render(request, 'membership_card.html', context)

    # Generate PDF from the rendered HTML
    pdf_file = HTML(string=html_content.content.decode('utf-8')).write_pdf()

    # Create the response as a downloadable PDF file
    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="membership_card.pdf"'  # 'inline' to view directly in browser
    return response

def get_profile(self, pk):
    return UserProfile.objects.get(pk=pk)
