

from django.urls import path
from .views import * 
urlpatterns = [ 
 
path('',index,name='index'), 
path('about/',about,name='about'), 
path('blog/',blog,name='blog'),
path('contact/',contact,name='contact'),
path('feature/',feature,name='feature'),
path('testimonial/',testimonial,name='testimonial'),
path('login/', login, name='login'),
path('logout/', logout, name='logout'),
path('register/', register, name='register'),
path('product/', product_page, name='product'),
path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
path('update-cart/<int:product_id>/<str:action>/', update_cart, name='update_cart'),path('remove-cart/<int:product_id>/', remove_from_cart, name='remove_from_cart'),
path('cart/', cart, name='cart'),
# path('checkout/', checkout, name='checkout'),
path('place-order/', place_order, name='place_order'),
path('payment/', payment, name='payment'),
]



