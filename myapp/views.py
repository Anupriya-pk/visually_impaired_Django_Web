from django.conf.urls.static import static
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from datetime import datetime
# Create your views here.
from myapp.models import *


def login_get(request):
    return  render(request,'loginindex.html')


def login_post(request):
    name=request.POST['textfield']
    pswd=request.POST['textfield2']
    l=Login.objects.filter(username=name,password=pswd)
    if l.exists():
        log=Login.objects.get(username=name,password=pswd)
        request.session['lid']=log.id
        if log.type=='admin':
            return HttpResponse('''<script>alert('ADMIN LOGIN SUCCESSFULLY');window.location='/myapp/homepage_get/'</script>''')
        else:
            return HttpResponse('''<script>alert('USER DOES NOT EXIST');window.location='/myapp/login_get/'</script>''')

    else:
        return HttpResponse('''<script>alert('USER OR PASSWORD MISMATCH');window.location='/myapp/login_get/'</script>''')


def admin_home_get(request):
    return render(request, 'adminindex.html')


def change_password_get(request):
    return render(request, 'change_password.html')
def change_password_post(request):
    current_password = request.POST['textfield']
    new_password = request.POST['textfield2']
    confirm_password = request.POST['textfield3']
    a=Login.objects.filter(password=current_password,id=request.session['lid'])
    if a.exists():
        Login.objects.get(password=current_password,id=request.session['lid'])
        if new_password==confirm_password:
            Login.objects.filter(id=request.session['lid']).update(password=confirm_password)
            return HttpResponse('''<script>alert('Password changed successfully...');window.location='/myapp/login_get/'</script>''')
        else:
            return HttpResponse('''<script>alert('Password can not change');window.location='/myapp/change_password_get/'</script>''')
    else:

         return HttpResponse('''<script>alert('Password does not match');window.location='/myapp/change_password_get/'</script>''')


def add_course_get(request):
    b=Department.objects.all()
    return  render(request,'add_course.html',{'data':b})
def add_course_post(request):
    coursename = request.POST['textfield']
    dept_name = request.POST['select']
    if Course.objects.filter(course_name=coursename).exists():
        return HttpResponse('''<script>alert('Course Already Exists');window.location='/myapp/add_course_get/#vi'</script>''')

    a=Course()
    a.course_name=coursename
    a.DEPARTMENT_id=dept_name
    a.save()
    return HttpResponse('''<script>alert('Course Added Successfully');window.location='/myapp/add_course_get/'</script>''')


def add_department_get(request):
    return  render(request,'add_department.html')
def add_department_post(request):
    deptname = request.POST['textfield']

    if Department.objects.filter(dept_name=deptname).exists():
        return HttpResponse('''<script>alert('Department Already Exists');window.location='/myapp/add_department_get/#vi'</script>''')

    else:
        a=Department()
        a.dept_name=deptname
        a.save()
        return HttpResponse('''<script>alert('Department Added Successfully');window.location='/myapp/homepage_get/'</script>''')




def add_staff_get(request):
    c=Course.objects.all()
    return  render(request,'add_staff.html',{'data': c})
def add_staff_post(request):
    staff_name = request.POST['textfield']
    staff_phone = request.POST['textfield2']
    staff_mail = request.POST['textfield3']
    staff_photo = request.FILES['fileField']
    qualification = request.POST['textfield4']
    course_name = request.POST['select']
    a=Staff()

    l=Login()
    l.username=staff_mail
    import random
    s=random.randint(0000,9999)
    l.password=s
    l.save()

    fs=FileSystemStorage()
    date=datetime.now().strftime('%Y%m%d-%H%M%S')+'.jpg'
    path=fs.url(date)
    fs.save(date,staff_photo)

    a.name=staff_name
    a.mail=staff_mail
    a.photo=path
    a.qualification=qualification
    a.phone=staff_phone
    a.COURSE_id=course_name
    a.LOGIN=l
    a.save()
    return HttpResponse('''<script>alert('Staff details added successfully');window.location='/myapp/add_staff_get/'</script>''')


def add_student_get(request):
    c=Course.objects.all()
    return  render(request,'add_student.html',{'data':c})
def add_student_post(request):
    student_name = request.POST['textfield']
    student_photo = request.FILES['fileField']
    student_dob = request.POST['dateField']
    student_post = request.POST['textfield6']
    student_mail = request.POST['textfield3']
    student_pin = request.POST['textfield5']
    student_place = request.POST['textfield4']
    gender= request.POST['RadioGroup1']
    parent_name = request.POST['textfield7']
    parent_phone = request.POST['textfield9']
    parent_mail = request.POST['textfield8']
    course = request.POST['select']
    if Login.objects.filter(username=student_mail,type='student').exists():
        return HttpResponse(
            '''<script>alert('Student details already added successfully');window.location='/myapp/add_student_get/'</script>''')
    elif Login.objects.filter(username=parent_mail, type='parent').exists():
        a = Student()
        l = Login()
        l.username = student_mail
        import random
        s = random.randint(0000, 9999)
        l.password = s
        l.type = 'student'
        l.save()

        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + ".jpg"
        path = fs.url(date)
        fs.save(date, student_photo)

        a.name = student_name
        a.photo = path
        a.dob = student_dob
        a.pin = student_pin
        a.course_id = course
        a.email = student_mail
        a.post = student_post
        a.place = student_place
        a.gender = gender
        a.parent_name = parent_name
        a.parent_phone = parent_phone
        a.parent_email = parent_mail
        a.LOGIN = l
        a.save()
        return HttpResponse(
            '''<script>alert('Student details added successfully');window.location='/myapp/add_student_get/'</script>''')



    else:


        a=Student()
        l = Login()
        l.username = student_mail
        import random
        s = random.randint(0000, 9999)
        l.password = s
        l.type = 'student'
        l.save()

        l2 = Login()
        l2.username = parent_mail
        l2.password = parent_phone
        l2.type = 'parent'
        l2.save()

        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S')+".jpg"
        path = fs.url(date)
        fs.save(date, student_photo)

        a.name=student_name
        a.photo=path
        a.dob=student_dob
        a.pin=student_pin
        a.course_id=course
        a.email=student_mail
        a.post=student_post
        a.place=student_place
        a.gender=gender
        a.parent_name=parent_name
        a.parent_phone=parent_phone
        a.parent_email=parent_mail
        a.LOGIN = l
        a.save()
        return HttpResponse('''<script>alert('Student details added successfully');window.location='/myapp/add_student_get/'</script>''')


def delete_course_get(request,id):
    a = Course.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Course Deleteted successfully');window.location='/myapp/view_course_get/#vi'</script>''')

def edit_course_get(request,id):
    a = Course.objects.get(id=id)
    a1 = Department.objects.all()
    return  render(request,'edit_course.html',{'data':a,'data1':a1})

def edit_course_post(request):
    course_name = request.POST['textfield']
    dept_name = request.POST['select']
    id = request.POST['id']

    a = Course.objects.get(id=id)
    a.course_name = course_name
    a.DEPARTMENT_id = dept_name
    a.save()
    return HttpResponse('''<script>alert('Course edited successfully');window.location='/myapp/view_course_get/#vi'</script>''')


def delete_department_get(request,id):
    a = Department.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Department Deleteted successfully');window.location='/myapp/view_studentdept_get/#vi'</script>''')

def edit_department_get(request,id):
    a = Department.objects.get(id=id)
    return  render(request,'edit_department.html',{'data':a})

def edit_department_post(request):
    dept_name = request.POST['textfield']
    id = request.POST['id']
    a = Department.objects.get(id=id)

    a.dept_name = dept_name
    a.save()
    return HttpResponse('''<script>alert('Department edited successfully');window.location='/myapp/view_department_get/#vi'</script>''')




def delete_staff_get(request,id):
    a = Staff.objects.get(id=id).delete()
    return HttpResponse(
        '''<script>alert('Staff details deleted successfully');window.location='/myapp/view_staffdetail_get/#vi'</script>''')

def edit_staff_get(request,id):
    a=Staff.objects.get(id=id)
    a1=Course.objects.all()
    return  render(request,'edit_staff.html',{'data':a,'data1':a1})
def edit_staff_post(request):
    staff_name = request.POST['textfield']
    staff_phone = request.POST['textfield2']
    staff_mail = request.POST['textfield3']
    qualification = request.POST['textfield4']
    course_name = request.POST['select']
    id = request.POST['id']
    a = Staff.objects.get(id=id)

    l = Login()
    l.username = staff_mail

    l.save()
    if 'fileField' in request.FILES:
        staff_photo = request.FILES['fileField']
        fs = FileSystemStorage()
        date = datetime.now().today()
        path = fs.url(date)
        fs.save(date, staff_photo)
        a.photo = path
        a.save()

    a.name = staff_name
    a.mail = staff_mail
    a.qualification = qualification
    a.phone = staff_phone
    a.COURSE_id = course_name
    a.LOGIN = l
    a.save()
    return HttpResponse(
        '''<script>alert('Staff details edited successfully');window.location='/myapp/view_staffdetail_get/#vi'</script>''')


def delete_student_get(request,id):
    a = Student.objects.get(id=id).delete()
    return redirect('/myapp/view_student_get/')

def edit_student_get(request,id):
    a = Student.objects.get(id=id)
    f=Course.objects.all()
    return  render(request,'edit_student.html',{'data':a,'data1':f})
def edit_student_post(request):
    student_name = request.POST['textfield']
    student_place = request.POST['textfield4']
    student_mail = request.POST['textfield3']
    student_pin = request.POST['textfield5']
    student_post = request.POST['textfield6']
    gender = request.POST['RadioGroup1']
    parent_name = request.POST['textfield7']
    parent_phone = request.POST['textfield9']
    parent_mail = request.POST['textfield8']
    student_dob = request.POST['dateField']

    course = request.POST['select']
    id = request.POST['id']
    a = Student.objects.get(id=id)
    l = Login()
    l.username = student_mail

    l.save()

    if 'textfield2' in request.FILES:
        student_photo = request.FILES['textfield2']

        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + ".jpg"
        path = fs.url(date)
        fs.save(date, student_photo)
        a.photo = path
        a.save()

    a.name = student_name
    a.dob = student_dob
    a.pin = student_pin
    a.course_id = course
    a.email = student_mail
    a.post = student_post
    a.place = student_place
    a.gender = gender
    a.parent_name = parent_name
    a.parent_phone = parent_phone
    a.parent_email = parent_mail
    a.LOGIN = l
    a.save()
    return HttpResponse('''<script>alert('Student details edited successfully');window.location='/myapp/view_student_get/#vi'</script>''')





def reply_get(request,id):
    c=Complaints.objects.get(id=id)

    return  render(request,'reply.html',{"data":c})

def reply_post(request):
    reply = request.POST['textfield']
    id = request.POST['id']
    Complaints.objects.filter(id=id).update(status='Replied',reply=reply)
    return HttpResponse('''<script>alert('Replied');window.location='/myapp/view_complaints_get/'</script>''')





def viea_anomaly_get(request):
    data = Anomalies.objects.all()
    return  render(request,'viea_anomaly.html',{'data':data})
def viea_anomaly_post(request):
    from_date = request.POST['textfield']
    to_date = request.POST['textfield2']
    data = Anomalies.objects.filter(date__range=[from_date, to_date])
    return render(request, 'viea_anomaly.html', {'data': data})



def view_complaints_get(request):
    data = Complaints.objects.all()
    return  render(request,'view_complaints.html',{'data':data})
def view_complaints_post(request):
    from_date = request.POST['textfield']
    to_date = request.POST['textfield2']
    data = Feedback.objects.filter(date__range=[from_date, to_date])
    return render(request, 'view_complaints.html', {'data': data})

def view_course_get(request):
    data = Course.objects.all()
    return  render(request,'view_course.html',{'data':data})
def view_course_post(request):
    cg = request.POST['textfield']
    data = Course.objects.filter(course_name__icontains=cg)
    return  render(request,'view_course.html',{'data':data})

def view_department_get(request):
    data = Department.objects.all()
    return  render(request,'view_studentdept.html',{'data':data})
def view_department_post(request):
    dg = request.POST['textfield']
    data = Department.objects.filter(dept_name__icontains=dg)
    return  render(request,'view_studentdept.html',{'data':data})

def view_feedback_get(request):
    data = Feedback.objects.all()
    return  render(request,'view_feedback.html',{'data':data})
def view_feedback_post(request):
    from_date = request.POST['textfield']
    to_date = request.POST['textfield2']
    data=Feedback.objects.filter(date__range=[from_date,to_date])
    return  render(request,'view_feedback.html',{'data':data})


def view_profile_get(request):
    return  render(request,'view_profile.html')


def view_staff_get(request):
    data = Staff.objects.all()
    return  render(request,'view_staff.html',{'data':data})
def view_staff_post(request):
    sg = request.POST['textfield']
    data = Staff.objects.filter(name__icontains=sg)
    return  render(request,'view_staff.html',{'data':data})


def view_staffdetail_get(request):
    data = Staff.objects.all()
    return  render(request,'view_staffdetails.html',{'data':data})
def view_staffdetail_post(request):
    st = request.POST['textfield']
    data = Staff.objects.filter(name__icontains=st)
    return  render(request,'view_staffdetails.html',{'data':data})

def view_student_get(request):
    data = Student.objects.all()
    l=[]
    for i in data:

        try:
            l.append({"id":i.id,
                      "name":i.name,
                      "lid":i.LOGIN.id,
                      "photo":i.photo,
                      "dob":i.dob,
                      "pin":i.pin,
                      "course":i.course,
                      "emial":i.email,
                      "post":i.post,
                      "place":i.place,
                      "gender":i.gender,
                      "parent_name":i.parent_name,
                      "parent_phone":i.parent_phone,
                      "parent_email":i.parent_email,
                      'pid':Login.objects.get(username__icontains=i.parent_email).id
                      })
        except:
            pass
    return  render(request,'view_student.html',{'data':data,"data1":l})


def view_student_post(request):
    s = request.POST['textfield']
    data = Student.objects.filter(name__icontains=s)
    return  render(request,'view_student.html',{'data1':data})


def view_studentdept_get(request):
    data=Department.objects.all()
    return  render(request,'view_studentdept.html',{'data':data})
def view_studentdept_post(request):
    d = request.POST['textfield']
    data = Department.objects.filter(dept_name__icontains=d)
    return  render(request,'view_studentdept.html',{'data':data})














def flutter_login_post(request):
    name=request.POST['textfield']
    pswd=request.POST['textfield2']
    l=Login.objects.filter(username=name,password=pswd)
    if l.exists():
        log=Login.objects.get(username=name,password=pswd)
        lid=log.id
        if log.type=='student':
             return JsonResponse({'status':'ok', 'lid':str(lid),'type':'student','email':log.username})
        elif log.type=='parent':
            return JsonResponse({'status':'ok', 'lid':str(lid),'type':'parent','email':log.username})

        else:
            return JsonResponse({'status':'no'})

    else:
        return JsonResponse({'status':'no'})



def student_change_password_post(request):
    current_password = request.POST['current_password']
    new_password = request.POST['new_password']
    confirm_password = request.POST['confirm_password']
    lid=request.POST['lid']
    a=Login.objects.filter(password=current_password,id=lid)
    if a.exists():
        log=Login.objects.filter(password=current_password,id=lid)
        if new_password==confirm_password:
            Login.objects.filter(id=lid).update(password=confirm_password)
            return JsonResponse({'status':'ok'})
        else:
            return JsonResponse({'status':'ok'})
    else:

        return JsonResponse({'status': 'ok'})




def view_childprofile_post(request):
    lid=request.POST['lid']
    em=Login.objects.get(id=lid).username
    a = Student.objects.filter(parent_email=em)
    l = []
    for i in a:
        l.append({'name': i.name,
                  'photo': i.photo,
                  'dob': i.dob,
                  'pin': i.pin,
                  'course': i.course.course_name,
                  'email': i.email,
                  'post': i.post,
                  'place': i.place,
                  'gender': i.gender,
                  'parent_name': i.parent_name,
                  'parent_email': i.parent_email,
                  'parent_phone': i.parent_phone,
                  })
    return JsonResponse({'status': 'ok', 'data': l})



def view_anomalousbehaviour_post(request):
    a=Anomalies.objects.all()
    l=[]
    for i in a:
        l.append({'id':i.id,
                  'date':i.date,
                  'anomaly':i.anomaly,
                  'photo':i.photo,
                  'type':i.type,
                  'time':i.time,
                  'STUDENT':i.STUDENT.name})
    return JsonResponse({'status': 'ok','data':l})



def view_staffdetails_post(request):
    a=Staff.objects.all()
    l=[]
    for i in a:
        l.append({'status': 'ok',
                    'Name': i.name,
                    'mail':i.mail,
                    'photo':i.photo,
                    'qualification':i.qualification,
                    'phone':i.phone,
                    'course':i.COURSE.course_name,
                     })
    return JsonResponse({'status': 'ok','data':l})


def view_dept_post(request):
    a=Department.objects.all()
    l=[]
    for i in a:
        l.append({'status': 'ok',
                  'deptname':i.dept_name,
                  })
    return JsonResponse({'status': 'ok','data':l})



def add_complaint_post(request):
    complaint = request.POST['complaint']
    lid = request.POST['lid']

    a=Complaints()
    a.date=datetime.now().date()
    a.status='pending'
    a.reply='pending'
    a.complaints=complaint
    a.STUDENT=Student.objects.get(LOGIN_id=lid)
    a.save()
    return JsonResponse({'status': 'ok'})


def view_reply(request):
    lid = request.POST['lid']
    a=Complaints.objects.filter(STUDENT__LOGIN_id=lid)
    l=[]
    for i in a:
        l.append({'id':i.id,
                  'complaint':i.complaints,
                  'reply':i.reply,
                  'status':i.status,
                  'date':i.date,

                  })

    return JsonResponse({'status': 'ok','data': l})




def add_feedback_post(request):
    feedback = request.POST['feedback']
    lid = request.POST['lid']

    a=Feedback()
    a.date=datetime.now().date()
    a.feedback=feedback
    a.STUDENT=Student.objects.get(LOGIN_id=lid)
    a.save()
    return JsonResponse({'status': 'ok'})


def view_studentprofile_post(request):
    lid=request.POST['lid']
    a=Student.objects.get(LOGIN_id=lid)
    return JsonResponse({'status': 'ok',
                         'Name':a.name,
                         'photo':a.photo,
                         'dob':str(a.dob),
                         'pin':str(a.pin),
                         'course':a.course.course_name,
                         'email': a.email,
                         'post':a.post,
                         'place':a.place,
                         'gander':a.gender,
                         'parentname':a.parent_name,
                         'parentmail':a.parent_email,
                         'parentphone':str(a.parent_phone),
                         })



#########################   Student CHAT   #####################################


def chat1(request,id):
    request.session["userid"] = id
    cid = str(request.session["userid"])
    request.session["new"] = cid
    qry = Student.objects.get(LOGIN=cid)

    return render(request, "chat.html", {'photo': qry.photo, 'name': qry.name, 'toid': cid})

def chat_view(request):
    fromid = request.session["lid"]
    toid = request.session["userid"]
    qry = Student.objects.get(LOGIN=request.session["userid"])
    from django.db.models import Q

    res = Chat.objects.filter(Q(from_ID_id=fromid, to_ID_id=toid) | Q(from_ID_id=toid, to_ID_id=fromid)).order_by("id")
    l = []

    for i in res:
        l.append({"id": i.id, "message": i.message, "to": i.to_ID_id, "date": i.date, "from": i.from_ID_id})

    return JsonResponse({'photo': qry.photo, "data": l, 'name': qry.name, 'toid': request.session["userid"]})

def chat_send(request, msg):
    lid = request.session["lid"]
    # toid = 1
    toid = request.session["userid"]
    message = msg

    import datetime
    d = datetime.datetime.now().date()
    chatobt = Chat()
    chatobt.message = message
    chatobt.to_ID_id = toid
    chatobt.from_ID_id = lid
    chatobt.date = d
    chatobt.save()
    return JsonResponse({"status": "ok"})




def User_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=1
    # TOID_id=request.POST['to_id']
    print(FROM_id)
    print(TOID_id)
    msg=request.POST['message']

    from  datetime import datetime
    c=Chat()
    c.from_ID_id=FROM_id
    c.to_ID_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})


def User_viewchat(request):
    fromid = request.POST["from_id"]
    toid = 1
    # toid = request.POST["to_id"]
    # lmid = request.POST["lastmsgid"]
    from django.db.models import Q

    res = Chat.objects.filter(Q(from_ID_id=fromid, to_ID_id=toid) | Q(from_ID_id=toid, to_ID_id=fromid)).order_by("id")
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.message, "from": i.from_ID_id, "date": i.date, "to": i.to_ID_id})

    return JsonResponse({"status":"ok",'data':l})




#########################   Parent CHAT   #####################################


def p_chat1(request,id):
    request.session["userid"] = id
    cid = str(request.session["userid"])
    request.session["new"] = cid
    # qry = Student.objects.get(LOGIN=cid)


    return render(request, "p_chat.html", {'photo': "/static/images/parent.jpg", 'name': "parent", 'toid': cid})

def p_chat_view(request):
    fromid = request.session["lid"]
    toid = request.session["userid"]
    # qry = Student.objects.get(LOGIN=request.session["userid"])
    from django.db.models import Q

    res = Chat.objects.filter(Q(from_ID_id=fromid, to_ID_id=toid) | Q(from_ID_id=toid, to_ID_id=fromid)).order_by("id")
    l = []

    for i in res:
        l.append({"id": i.id, "message": i.message, "to": i.to_ID_id, "date": i.date, "from": i.from_ID_id})

    return JsonResponse({'photo': "/static/images/parent.jpg", "data": l, 'name': "parent", 'toid': request.session["userid"]})

def p_chat_send(request, msg):
    lid = request.session["lid"]
    toid = request.session["userid"]
    message = msg

    import datetime
    d = datetime.datetime.now().date()
    chatobt = Chat()
    chatobt.message = message
    chatobt.to_ID_id = toid
    chatobt.from_ID_id = lid
    chatobt.date = d
    chatobt.save()
    return JsonResponse({"status": "ok"})




def p_User_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id = 1
    print(FROM_id)
    print(TOID_id)
    msg=request.POST['message']

    from  datetime import datetime
    c=Chat()
    c.from_ID_id=FROM_id
    c.to_ID_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})


def p_User_viewchat(request):
    fromid = request.POST["from_id"]
    toid = 1
    # lmid = request.POST["lastmsgid"]
    from django.db.models import Q

    res = Chat.objects.filter(Q(from_ID_id=fromid, to_ID_id=toid) | Q(from_ID_id=toid, to_ID_id=fromid)).order_by("id")
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.message, "from": i.from_ID_id, "date": i.date, "to": i.to_ID_id})

    return JsonResponse({"status":"ok",'data':l})


#######################################################################################



# views.py

# def chat_with_user(request, id, chat_type):  # chat_type = 'student' or 'parent'
#     request.session["userid"] = id  # This is Student.LOGIN.id
#     request.session["chat_type"] = chat_type  # Save who we are chatting with
#
#     student = Student.objects.get(LOGIN_id=id)
#     name = student.name if chat_type == 'student' else student.parent_name
#     photo = student.photo  # Could use a static icon for parent
#
#     return render(request, "chat.html", {
#         'photo': photo,
#         'name': name,
#         'toid': id
#     })
#
#
#
# def view_chat(request):
#     fromid = request.session["lid"]
#     toid = request.session["userid"]
#     chat_type = request.session["chat_type"]
#
#     student = Student.objects.get(LOGIN=toid)
#     name = student.name if chat_type == 'student' else student.parent_name
#
#     from django.db.models import Q
#     chats = Chat.objects.filter(Q(from_ID_id=fromid, to_ID_id=toid) | Q(from_ID_id=toid, to_ID_id=fromid))
#
#     l = []
#     for i in chats:
#         l.append({
#             "id": i.id,
#             "message": i.message,
#             "from": i.from_ID_id,
#             "to": i.to_ID_id,
#             "date": i.date,
#         })
#
#     return JsonResponse({"status": "ok", "data": l, "name": name, "photo": student.photo})
#
#
# def send_chat(request, msg):
#     lid = request.session["lid"]
#     toid = request.session["userid"]
#
#     from datetime import datetime
#     Chat.objects.create(
#         from_ID_id=lid,
#         to_ID_id=toid,
#         message=msg,
#         date=datetime.now()
#     )
#
#     return JsonResponse({"status": "ok"})

