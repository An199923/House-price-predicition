import joblib
import pandas as pd
from django.conf import settings
from django.shortcuts import render
from .forms import HouseForm

# Load the models once, when the server starts
models = joblib.load(settings.BASE_DIR / "house_models.joblib")

# Get the neighbourhood and building type names the models learned
encoder = models["Random Forest"].named_steps["prep"].named_transformers_["text"]
neighborhoods, bldg_types = encoder.categories_

def home(request):
    form = HouseForm(request.POST or None)

    # Fill the dropdown lists
    form.fields["model_name"].choices = [(m, m) for m in models]
    form.fields["model_name"].initial = "Random Forest"
    form.fields["neighborhood"].choices = [(n, n) for n in neighborhoods]
    form.fields["bldg_type"].choices = [(b, b) for b in bldg_types]
    price = None

    if form.is_valid():
        d = form.cleaned_data
        # Column names must match the training data exactly
        row = pd.DataFrame([{
            "Overall Qual": d["overall_qual"],
            "Overall Cond": d["overall_cond"],
            "TotalSF": d["living_area"] + d["basement_area"],
            "Gr Liv Area": d["living_area"],
            "Lot Area": d["lot_area"],
            "HouseAge": 2010 - d["year_built"],
            "RemodAge": 2010 - d["year_remod"],
            "TotalBath": d["bathrooms"],
            "Bedroom AbvGr": d["bedrooms"],
            "Garage Cars": d["garage_cars"],
            "Neighborhood": d["neighborhood"],
            "Bldg Type": d["bldg_type"],
        }])
        price = f"${models[d['model_name']].predict(row)[0]:,.0f}"

    return render(request, "predictor/index.html", {"form": form, "price": price})