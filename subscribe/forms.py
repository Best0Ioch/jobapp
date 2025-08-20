from django import forms
from django.utils.translation import gettext_lazy as _
from subscribe.models import Subscribe


class SubscribeForm(forms.ModelForm):
    class Meta:
        model = Subscribe
        fields = "__all__"
        labels={
            'first_name':_('Enter First Name'),
            'last_name': _('Enter Last Name'),
            'email': _('Enter Email'),
        }
        help_texts = {
            'first_name': _('Enter characters only'),
            'last_name': _('Enter characters only'),
        }
        error_messages = {
            'first_name': {
                'required': _('You cannot move forward without First Name')
            },
            'last_name': {
                'required': _('You cannot move forward without Last Name')
            },
            'email': {
                'required': _('You cannot move forward without Email')
            }
        }











# def validate_coma(value):
#     if ',' in value:
#         raise forms.ValidationError("Please enter valid last name")
#     return value
#
#
# class SubscribeForm(forms.Form):
#     first_name = forms.CharField(max_length=100, required=True, label="Enter first name", help_text="Enter characters only" )
#     last_name = forms.CharField(max_length=100, required=False, label="Enter last name", help_text="Enter characters only", validators=[validate_coma] )
#     email = forms.EmailField(max_length=100)

    # def clean_first_name(self):
    #     data = self.cleaned_data['first_name']
    #     if "," in data:
    #         raise forms.ValidationError("Please enter valid name.")
    #     return data

