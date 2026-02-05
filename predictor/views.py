# predictor/views.py
from django.shortcuts import render, redirect
from .ml_model import predict_delay
from .models import PredictionHistory

def home(request):
    return render(request, "predictor/home.html")

def predict_view(request):
    context = {}
    if request.method == "POST":
        # read form data
        month = int(request.POST.get("MONTH"))
        day_of_week = int(request.POST.get("DAY_OF_WEEK"))
        airline = request.POST.get("AIRLINE").strip().upper()
        origin = request.POST.get("ORIGIN_AIRPORT").strip().upper()
        dest = request.POST.get("DESTINATION_AIRPORT").strip().upper()
        sched_dep = int(request.POST.get("SCHEDULED_DEPARTURE"))
        distance = float(request.POST.get("DISTANCE"))

        user_data = {
            "MONTH": month,
            "DAY_OF_WEEK": day_of_week,
            "AIRLINE": airline,
            "ORIGIN_AIRPORT": origin,
            "DESTINATION_AIRPORT": dest,
            "SCHEDULED_DEPARTURE": sched_dep,
            "DISTANCE": distance,
        }

        label, prob_on, prob_del = predict_delay(user_data)

        # save in DB
        PredictionHistory.objects.create(
            MONTH=month,
            DAY_OF_WEEK=day_of_week,
            AIRLINE=airline,
            ORIGIN_AIRPORT=origin,
            DESTINATION_AIRPORT=dest,
            SCHEDULED_DEPARTURE=sched_dep,
            DISTANCE=distance,
            predicted_label=label,
            prob_on_time=prob_on,
            prob_delayed=prob_del,
        )

        context.update({
            "result_available": True,
            "user_data": user_data,
            "label": label,
            "status_text": "DELAYED" if label == 1 else "ON TIME",
            "prob_on_time": round(prob_on * 100, 2),
            "prob_delayed": round(prob_del * 100, 2),
        })

    return render(request, "predictor/predict.html", context)


def history_view(request):
    history = PredictionHistory.objects.order_by("-created_at")[:50]
    return render(request, "predictor/history.html", {"history": history})
