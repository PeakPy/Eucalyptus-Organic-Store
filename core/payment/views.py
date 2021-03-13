from django.shortcuts import render
from django.views.generic import View
from .models import PaymentModel, PaymentStatusType
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404
from .zarinpal_client import ZarinPalSandbox
from order.models import OrderModel, OrderStatusType

# Create your views here.


class PaymentVerifyView(View):
    def get(self, request, *args, **kwargs):
        authority_id = request.GET.get("Authority")
        status = request.GET.get("Status")

        payment_obj = get_object_or_404(
            PaymentModel, authority_id=authority_id)
        order = OrderModel.objects.get(payment=payment_obj)
        zarin_pal = ZarinPalSandbox() 
        response = zarin_pal.payment_verify(
            int(payment_obj.amount), payment_obj.authority_id)
        ref_id = response["RefID"]
        status_code = response["Status"]

        payment_obj.ref_id = ref_id
        payment_obj.response_code = status_code
        payment_obj.status = PaymentStatusType.success.value if status_code in {
            100, 101} else PaymentStatusType.failed.value
        payment_obj.response_json = response
        payment_obj.save()

        order.status = OrderStatusType.success.value if status_code in {
            100, 101} else OrderStatusType.failed.value
        order.save()

        return redirect(reverse_lazy("order:completed") if status_code in {100, 101} else reverse_lazy("order:failed"))

# chore: micro-tweak (54b56e2a)

# chore: micro-tweak (6cd4ef29)

# chore: micro-tweak (d940573b)

# chore: micro-tweak (d2b6f96a)

# chore: micro-tweak (c240a79a)

# chore: micro-tweak (e17d58a5)

# chore: micro-tweak (f7e76610)

# chore: micro-tweak (f1175705)

# chore: micro-tweak (5e4934aa)

# chore: micro-tweak (e1ad5c38)

# chore: micro-tweak (246131f6)

# chore: micro-tweak (0caa2704)

# chore: micro-tweak (c4543cda)

# chore: micro-tweak (02a926e7)

# chore: micro-tweak (0dd8bf98)

# chore: micro-tweak (f3ee559c)

# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy


# style: minor formatting and tidy

