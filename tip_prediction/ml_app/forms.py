from django import forms

class TipPredictionForm(forms.Form):
    total_bill = forms.FloatField(
        label='Total Bill ($)',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    sex_choices = [
        ('Female', 'Female'),
        ('Male', 'Male'),
    ]
    sex = forms.ChoiceField(
        choices=sex_choices,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    smoker_choices = [
        ('No', 'No'),
        ('Yes', 'Yes'),
    ]
    smoker = forms.ChoiceField(
        choices=smoker_choices,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    day_choices = [
        ('Thur', 'Thursday'),
        ('Fri', 'Friday'),
        ('Sat', 'Saturday'),
        ('Sun', 'Sunday'),
    ]
    day = forms.ChoiceField(
        choices=day_choices,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    time_choices = [
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
    ]
    time = forms.ChoiceField(
        choices=time_choices,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    size = forms.IntegerField(
        label='Party Size',
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )