from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponseNotFound
from django.db.models import Sum, Q

from .models import CoffeeShop


# ===================== STATIC PAGES =====================

class HomePageView(TemplateView):
    template_name = 'app/home.html'


class AboutPageView(TemplateView):
    template_name = 'app/about.html'


def contact(request):
    return render(request, "app/contact.html")



class CoffeeShopListView(ListView):
    model = CoffeeShop
    context_object_name = 'coffeeshops'
    template_name = 'app/CoffeeShop_list.html'

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        queryset = CoffeeShop.objects.all()

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(location__icontains=query) |
                Q(author__username__icontains=query)
            )

        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        shops = self.get_queryset()

        context['search_query'] = self.request.GET.get('q', '')
        context['total_items'] = shops.count()
        context['sum_coffeeshop_price'] = (
            shops.aggregate(total=Sum('price'))['total'] or 0
        )

        return context


class CoffeeShopDetailView(DetailView):
    model = CoffeeShop
    context_object_name = 'coffeeshop'
    template_name = 'app/CoffeeShop_detail.html'


class CoffeeShopCreateView(LoginRequiredMixin, CreateView):
    model = CoffeeShop
    fields = ['name', 'location', 'price', 'image']  # author removed
    template_name = 'app/CoffeeShop_create.html'
    success_url = reverse_lazy('coffeeshop_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)



class CoffeeShopUpdateView(LoginRequiredMixin, UpdateView):
    model = CoffeeShop
    fields = ['name', 'location', 'price', 'image']
    template_name = 'app/CoffeeShop_update.html'
    success_url = reverse_lazy('coffeeshop_list')


class CoffeeShopDeleteView(LoginRequiredMixin, DeleteView):
    model = CoffeeShop
    template_name = 'app/CoffeeShop_delete.html'
    success_url = reverse_lazy('coffeeshop_list')


# ===================== CART / MENU =====================

MENU = {
    "Americano": {"name": "Americano", "price": 120},
    "Breve": {"name": "Breve", "price": 120},
    "cappuchino": {"name": "cappuchino", "price": 130},
    "Cherry_Kirsch_Mocha_Decadence": {"name": "Cherry_Kirsch_Mocha_Decadence", "price": 128},
    "Cramel_Macchiato": {"name": "Cramel_Macchiato", "price": 119},
    "Hazelnut_Iced_Coffee": {"name": "Hazelnut_Iced_Coffee", "price": 120},
    "Hot_Chocolate": {"name": "Hot_Chocolate", "price": 130},
    "Java_Chip": {"name": "Java_Chip", "price": 119},
    "Latte": {"name": "Latte", "price": 130},
    "Macchiato": {"name": "Macchiato", "price": 129},
    "Mocha": {"name": "Mocha", "price": 120},
    "ristretto_coffee": {"name": "ristretto_coffee", "price": 119},
    "Salted_Caramel_Macchiato": {"name": "Salted_Caramel_Macchiato", "price": 120},
    "Spanish_Latte": {"name": "Spanish_Latte", "price": 129},
    "White_Mocha": {"name": "White_Mocha", "price": 120},
}


def home(request):
    return render(request, "app/home.html", {"menu": MENU})


def cart_view(request):
    cart = request.session.get("cart", {})
    items = []
    total = 0

    for slug, qty in cart.items():
        if slug in MENU:
            item = MENU[slug]
            line_total = item["price"] * qty
            total += line_total
            items.append({
                "slug": slug,
                "name": item["name"],
                "price": item["price"],
                "qty": qty,
                "line_total": line_total,
            })

    return render(request, "app/cart.html", {"items": items, "total": total})

from django.http import JsonResponse

from django.shortcuts import redirect
from django.http import JsonResponse


def cart_add(request, product_name):
    # Kunin ang cart mula sa session, o gumawa kung wala pa
    cart = request.session.get('cart', {})

    # Add item sa cart, o dagdagan quantity kung meron na
    if product_name in cart:
        cart[product_name] += 1
    else:
        cart[product_name] = 1

    # I-save ulit sa session
    request.session['cart'] = cart

    # Kung gusto mo AJAX alert
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'name': product_name, 'qty': cart[product_name]})

    # Kung hindi AJAX, redirect pabalik sa page
    return redirect('home')


def cart_remove(request, item_slug):
    cart = request.session.get("cart", {})
    if item_slug in cart:
        cart[item_slug] -= 1
        if cart[item_slug] <= 0:
            del cart[item_slug]
        request.session["cart"] = cart
    return redirect("cart")


def order_page(request, item_slug):
    if item_slug not in MENU:
        return HttpResponseNotFound("Item not found")

    item = MENU[item_slug]
    return render(request, "app/order.html", {"slug": item_slug, "item": item})

def payment_page(request):
    cart = request.session.get('cart', {})  # {'Americano': 2, 'Latte': 1}
    items = []
    total = 0

    for product_name, qty in cart.items():
        if product_name in MENU:
            price = MENU[product_name]['price']
            line_total = price * qty
            total += line_total
            items.append({
                'name': MENU[product_name]['name'],
                'price': price,
                'qty': qty,
                'line_total': line_total,
                # 'image': MENU[product_name].get('image', '')  # optional
            })
        else:
            # fallback if product not found in MENU
            items.append({
                'name': product_name,
                'price': 0,
                'qty': qty,
                'line_total': 0
            })

    context = {
        'items': items,
        'total': total,
    }
    return render(request, 'app/payment.html', context)



