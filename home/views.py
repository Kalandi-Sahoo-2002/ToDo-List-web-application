from django.shortcuts import render, HttpResponse, redirect
from django.contrib import messages
from home.models import TaskModel

# Create your views here. view is nothing but a python function
def Home(request):
    # return HttpResponse("Hello Servivors") #it is for comformation to print at terminal
    # context = {'name':"kalandi's"}
    if request.method == "POST": #POST always be in uppercase
        title = request.POST['tasktitle'] #name = "tasktitle" in input tag in index.html
        desc = request.POST['desc'] #name = "desc" in input tag in index.html
        print(title, desc) #it is for comformation to print at terminal

        task_instance = TaskModel(taskTitle = title, taskDesc = desc)
        task_instance.save()

        # Add success message and redirect to prevent resubmission
        messages.success(request, 'Your Task is Saved in DataBase')
        return redirect('Home')  # Redirect to the same page (GET request)

    # return render(request, "Index.html", context)
    return render(request, "Index.html") #if somebody don't send POST request then just render thi line i.e just render that Index.html



def Task(request):
    AllTasks = TaskModel.objects.all()  #featching all thee data from TaskModel table
    # print(AllTasks) #printing data from TaskModel in terminal for conformation
    # for item in AllTasks:
    #     print(item.taskTitle + " - " + item.taskDesc + " at " + str(item.time))
    context = {"Tasks": AllTasks}
    return render(request, "Tasks.html", context) #passing context into Tasks.html