from django import forms

class HouseForm(forms.Form):
    # Dropdown lists (their choices are added in views.py)
    model_name = forms.ChoiceField(label="Model")
    neighborhood = forms.ChoiceField()
    bldg_type = forms.ChoiceField(label="Building type")

    # Ratings
    overall_qual = forms.IntegerField(label="Quality (1-10)", min_value=1, max_value=10)
    overall_cond = forms.IntegerField(label="Condition (1-10)", min_value=1, max_value=10)

    # Sizes
    living_area = forms.IntegerField(label="Living area (sq ft)", min_value=300, max_value=4000)
    basement_area = forms.IntegerField(label="Basement area (sq ft)", min_value=0, max_value=4000)
    lot_area = forms.IntegerField(label="Lot area (sq ft)", min_value=1000, max_value=220000)

    # Years (the data ends in 2010)
    year_built = forms.IntegerField(min_value=1870, max_value=2010)
    year_remod = forms.IntegerField(label="Year remodelled (or year built)",
                                    min_value=1950, max_value=2010)

    # Rooms and garage
    bathrooms = forms.FloatField(label="Bathrooms (half = 0.5)", min_value=0, max_value=7)
    bedrooms = forms.IntegerField(min_value=0, max_value=8)
    garage_cars = forms.IntegerField(label="Garage (cars)", min_value=0, max_value=5)