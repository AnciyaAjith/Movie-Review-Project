from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin-login', views.adminLogin, name='admin-login'),
    path('admin-logout/', views.adminLogout, name='adminLogout'),

    path('admin-index',views.admin_index,name="adminIndex"),
    path('admin-customers',views.admin_customers,name="adminCustomers"),
    path('admin_deleteCustomer/<int:cid>',views.admin_deleteCustomer,name="deleteCustomer"),
    path('admin-editCustomer/<int:cid>',views.admin_editCustomer,name="editCustomer"),
    path('admin-updateCustomer',views.admin_updateCustomer,name='updateCustomer'),
    path('admin-uploadMovie',views.admin_uploadMovie,name='uploadMovie'),
    path("submit-review/<int:id>/", views.submitReview, name="submit_review"),
    path('admin-movielist',views.admin_movieslist,name="adminMovielist"),
    path('admin-deleteMovie/<int:id>',views.admin_deleteMovie,name="deleteMovie"),
    path('admin-editMovie/<int:id>',views.admin_editMovie,name="editMovie"),
    path('admin-updateMovie',views.admin_updateMovie,name='updateMovie'),
    path('admin-reviewlist',views.admin_reviewlist,name="adminReviewlist"),
    path('admin-deleteReview/<int:id>',views.admin_deleteReview,name="deleteReview"),


]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)