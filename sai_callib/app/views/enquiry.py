from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from app.models import EnquiryQuoteCounter


def enquiry(request):
    return render(request, "app/enquiry.html")


@require_POST
def enquiry_next_quote(request):
    with transaction.atomic():
        counter, _created = EnquiryQuoteCounter.objects.select_for_update().get_or_create(
            pk=1,
            defaults={"last_number": 0},
        )
        counter.last_number += 1
        counter.save(update_fields=["last_number"])
        number = counter.last_number
    return JsonResponse({"quote_no": str(number)})
