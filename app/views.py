from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render , redirect , reverse
from django.template import loader


from app.models import JobPost

# Create your views here.

job_title = [
    "First Job",
    "Second Job",
    "Third Job"
]

job_description = [
    "First Job description",
    "Second Job description",
    "Third Job description"
]

class TempClass:
    x = 5
def hello(request):
    #template = loader.get_template('app/hello.html')
    list = ["Operator", "Doctor"]
    temp = TempClass()
    is_authenticated = False
    context = {
        "name" : "Anya",
        "age" : 10,
        "job_list" : list,
        "temp_object" : temp,
        "is_authenticated" : is_authenticated,
    }
    #return HttpResponse(template.render(context, request))
    return render(request,"app/hello.html",context)
def job_list(request):
    # list_of_jobs = "<ul>"
    # for job in job_title:
    #     job_id = job_title.index(job)
    #     detail_url = reverse('job_details', args=(job_id,))
    #     list_of_jobs += f"<li><a href = '{detail_url}'>{job}</a></li>"
    # list_of_jobs += f"</ul>"
    # return HttpResponse(list_of_jobs)
    jobs = JobPost.objects.all()
    context = {
        "jobs" : jobs
    }
    return render(request,"app/index.html", context)
def job_details_search(request):
    site = "https://google.com"
    return HttpResponse(f"Job details: visit <a href= {site}>Google</a> to see the details.")

def job_details(request, job_id):
    try:
        if job_id == 0:
            return redirect('jobs_home')
            # return_html = f"<h1>{job_title[job_id]}</h1> <h3>{job_description[job_id]}</h3>"
            # return HttpResponse(return_html)
        # context = {
        #     'job_title': job_title[job_id],
        #     'job_description': job_description[job_id]
        # }
        job = JobPost.objects.get(id=job_id)
        context = {
            'job': job,
        }
        return render(request,"app/job_detail.html",context)
    except:
            return HttpResponseNotFound("Not found")