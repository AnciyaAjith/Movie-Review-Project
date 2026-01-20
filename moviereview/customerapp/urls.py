from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.userHome,name='home'),
    path('register',views.register,name='userRegister'),
    path('login',views.userlogin,name='userLogin'),
    path('logout',views.userlogout,name='userLogout'),
    path('profile/<int:cid>',views.userprofile,name='userProfile'),
    path('update-profile',views.user_updateprofile,name='userUpdateProfile'),
    path('view-movies',views.view_movies,name='viewMovies'),
    path('movie-details/<int:id>',views.movie_details,name='movieDetails'),
    path('myreview/',views.myReview,name='myReview'),
    path('myreviewdelete/<int:id>',views.myreviewDelete,name='myreviewDelete'),
    path('edit-myreview/<int:id>/',views.editMyreview,name='editMyreview')
    

]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)