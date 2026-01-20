from django.shortcuts import render,redirect
from .models import customertbl
from adminapp.models import *

def userHome(request):
    return render(request,'user-home.html')

def register(request):
    if request.method=='GET':
     return render(request,'user-register.html')
    if request.method=='POST':
       nm=request.POST['name']
       em=request.POST['email']
       unm=request.POST['uname']
       ps=request.POST['password']
    obj=customertbl.objects.create(cname=nm,cemail=em,cusername=unm,cpassword=ps)
    if obj:
       return render(request,("user-home.html"))
    else:
       return render(request,("user-register.html"))
    

def userlogin(request):
    if request.method=='POST':
       uname=request.POST['um']
       pas=request.POST['ps']
       obj=customertbl.objects.filter(cusername=uname,cpassword=pas)
       if obj:
          for i in obj:
             request.session['userid']=i.id
          return render(request,"user-home.html")
       else:
          return render(request,"user-login.html",{"loginError":"invalid username or password"})
       
    return render(request,"user-login.html")

def userlogout(request):
   if request.session['userid']:
      request.session.flush()
      return render(request,"user-home.html")
   else:
      return render(request,"user-home.html")

def userprofile(request,cid):
   obj=customertbl.objects.get(id=cid)
   return render(request,'user-profile.html',{"person":obj})
def user_updateprofile(request):
   if request.method=='POST':
      nm=request.POST['name']
      em=request.POST['email']
      um=request.POST['uname']
      ps=request.POST['password']
      cid=request.session['userid']
      obj=customertbl.objects.get(id=cid)
      obj.cname=nm
      obj.cemail=em
      obj.cusername=um
      obj.cpassword=ps
      obj.save()
      if obj:
         return redirect('home')
   else:
      return redirect('home')



from adminapp.models import *
from django.db.models import Avg
def view_movies(request):
   genre=request.GET.get('genre')
   if genre:
      movies=movie_tbl.objects.filter(movie_genre__icontains=genre)
   else:
     movies=movie_tbl.objects.all()
   return render(request,"view-movies.html",{'movies':movies,'genre':genre})

def movie_details(request,id):
   movie=movie_tbl.objects.get(id=id)

   reviews=reviewtbl.objects.filter(movie=movie)
   avg_data=reviews.aggregate(Avg("rating"))
   avg_rating=avg_data["rating__avg"]

   return render(request,"movie-details.html",{
      "movie":movie,
      "reviews":reviews,
      "avg_rating":avg_rating,
   })
def myReview(request):
   user_id=request.session.get('userid')
   customer=customertbl.objects.get(id=user_id)
   reviews=reviewtbl.objects.filter(user=customer)
   return render(request,'myreview.html',{'reviews':reviews})

def myreviewDelete(request,id):
    review=reviewtbl.objects.get(id=id)
    review.delete()
    return redirect('myReview')

def editMyreview(request, id):
    review = reviewtbl.objects.get(id=id)

    if request.method == "POST":
        review.review_title = request.POST.get('review_title')
        review.comment = request.POST.get('comment')
        review.rating = request.POST.get('rating')
        review.save()

        return redirect('myReview')

    return render(request, 'edit-myreview.html', {'review':review})

