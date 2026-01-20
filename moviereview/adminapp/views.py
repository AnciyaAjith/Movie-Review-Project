from django.shortcuts import render,redirect
from customerapp.models import *
from . models import *
from django.contrib.auth import authenticate
def adminLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        admin = authenticate(request, username = username, password = password)
        if admin:
            request.session['adminid'] = admin.id
            return redirect('adminIndex')
        else:
            return render(request, 'admin/admin-login.html', {'loginError' : 'Invalid email or password'})
    return render(request, 'admin/admin-login.html')

def adminLogout(request):
   if 'adminid' in request.session:
      request.session.flush()
      return redirect('admin-login')
   else:
      return render(request,"'admin/admin-login.html'")
def admin_index(request):
    return render(request,'admin/admin-index.html')
def admin_customers(request):
    customers=customertbl.objects.all()
    return render(request,'admin/admin-customer.html',{'users':customers})

def admin_deleteCustomer(request,cid):
    obj=customertbl.objects.get(id=cid)
    obj.delete()
    return redirect('adminCustomers')

def admin_editCustomer(request,cid):
    obj=customertbl.objects.get(id=cid)
    return render(request,'admin/admin-editCustomer.html',{"person":obj})

def admin_updateCustomer(request):
    if request.method=='POST':
        id=request.POST['id']
        nm=request.POST['nm']
        em=request.POST['em']
        ps=request.POST['ps']
        un=request.POST['un']
        obj=customertbl.objects.get(id=id)
        obj.cnamename=nm
        obj.cemail=em
        obj.cpassword=ps
        obj.cusername=un
        obj.save()
        return redirect('adminCustomers')
def admin_uploadMovie(request):
    if request.method=='POST':
     mn=request.POST['mn']
     md=request.POST['md']
     mg=request.POST['mg']
     mrd=request.POST['mrd']
     mi=request.FILES['mi']
     obj=movie_tbl.objects.create(
         movie_name=mn,movie_description=md,
         movie_genre=mg,movie_releasedate=mrd,
         movie_poster=mi
     )
     if obj:
         return render(request,'admin/admin-uploadMovie.html',{'success':'movie upload successfully'})
     else:
         return render(request,'admin/admin-uploadMovie.html',{'error':'failed upload'})


    return render(request,'admin/admin-uploadMovie.html')

def submitReview(request, id):
    movie = movie_tbl.objects.get(id=id)
    if request.method == "POST":
        rating = request.POST['rating']
        review_title = request.POST['review_title']
        comment = request.POST['comment']
        user_id = request.session.get('userid')
        if user_id is None:
            return redirect('userLogin')
        
        customer = customertbl.objects.get(id=user_id)
        existing=reviewtbl.objects.filter(user=customer,movie=movie).first()
        if existing:
            return render(request,'review-submit.html',{'movie':movie,'error':'you already submitted a review for this movie'})
        reviewtbl.objects.create(
            user=customer,
            movie=movie,
            rating=rating,
            review_title=review_title,
            comment=comment
        )
        return redirect('movieDetails',id=id)
    return render(request,'review-submit.html',{'movie':movie})

def admin_movieslist(request):
    movies=movie_tbl.objects.all()
    return render(request,'admin/admin-movielist.html',{'movies':movies})
def admin_deleteMovie(request,id):
    movie=movie_tbl.objects.get(id=id)
    movie.delete()
    return redirect('adminMovielist')
def admin_editMovie(request,id):
    obj=movie_tbl.objects.get(id=id)
    return render(request,'admin/admin-editMovie.html',{"movie":obj})

def admin_updateMovie(request):
    if request.method=='POST':
        mid=request.POST['id']
        name=request.POST['name']
        genre=request.POST['genre']
        desc=request.POST['desc']
        rdate=request.POST['rdate']
        obj=movie_tbl.objects.get(id=mid)
        obj.movie_name=name
        obj.movie_genre=genre
        obj.movie_description=desc
        obj.movie_releasedate=rdate
        obj.save()
        return redirect('adminMovielist')
    
def admin_reviewlist(request):
    reviews=reviewtbl.objects.all()
    return render(request,'admin/admin-reviewlist.html',{'reviews':reviews})
def admin_deleteReview(request,id):
    review=reviewtbl.objects.get(id=id)
    review.delete()
    return redirect('adminReviewlist')