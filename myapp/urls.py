
from django.urls import path
from myapp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('login_post/',views.login_post),

    path('change_password_get/', views.change_password_get),
    path('change_password_post/', views.change_password_post),

    path('homepage_get/', views.admin_home_get),

    path('add_course_get/',views.add_course_get),
    path('add_course_post/',views.add_course_post),

    path('add_department_get/',views.add_department_get),
    path('add_department_post/',views.add_department_post),

    # path('add_feedback_get/', views.add_feedback_get),
    # path('add_feedback_post/', views.add_feedback_post),

    path('add_staff_get/', views.add_staff_get),
    path('add_staff_post/', views.add_staff_post),

    path('add_student_get/', views.add_student_get),
    path('add_student_post/', views.add_student_post),

    path('edit_course_get/<id>', views.edit_course_get),
    path('delete_course_get/<id>', views.delete_course_get),
    path('edit_course_post/', views.edit_course_post),

    path('edit_department_get/<id>', views.edit_department_get),
    path('delete_department_get/<id>', views.delete_department_get),
    path('edit_department_post/', views.edit_department_post),

    # path('edit_feedbak_get/', views.edit_feedbak_get),
    # path('edit_feedbak_post/', views.edit_feedbak_post),

    path('edit_staff_get/<id>', views.edit_staff_get),
    path('delete_staff_get/<id>', views.delete_staff_get),
    path('edit_staff_post/', views.edit_staff_post),


    path('edit_student_get/<id>', views.edit_student_get),
    path('delete_student_get/<id>', views.delete_student_get),
    path('edit_student_post/', views.edit_student_post),

    # path('feedback_get/', views.feedback_get),
    # path('feedback_post/', views.feedback_post),

    path('reply_get/<id>', views.reply_get),
    path('reply_post/', views.reply_post),

    # path('send_complaints_get/', views.send_complaints_get),
    # path('send_complaints_post/', views.send_complaints_post),

    path('viea_anomaly_get/', views.viea_anomaly_get),
    path('viea_anomaly_post/', views.viea_anomaly_post),

    # path('view_childprofile_get/', views.view_childprofile_get),
    # path('view_childprofile_post/', views.view_childprofile_post),

    path('view_complaints_get/', views.view_complaints_get),
    path('view_complaints_post/', views.view_complaints_post),

    path('view_course_get/', views.view_course_get),
    path('view_course_post/', views.view_course_post),

    path('view_department_get/', views.view_department_get),
    path('view_department_post/', views.view_department_post),


    path('view_feedback_get/', views.view_feedback_get),
    path('view_feedback_post/', views.view_feedback_post),


    path('view_profile_get/', views.view_profile_get),
    # path('view_profile_post/', views.view_profile_post),


    # path('view_staff_get/<id>', views.view_staff_get),
    # path('vi_staff_get/<id>', views.view_staff_get),
    # path('view_staff_post/', views.view_staff_post),

    path('view_staffdetail_get/', views.view_staffdetail_get),
    path('view_staffdetail_post/', views.view_staffdetail_post),

    path('view_student_get/', views.view_student_get),
    path('view_student_post/', views.view_student_post),

    path('view_studentdept_get/', views.view_studentdept_get),
    path('view_studentdept_post/', views.view_studentdept_post),




    path('flutter_login_post/', views.flutter_login_post),
    path('view_studentprofile_post/', views.view_studentprofile_post),
    path('student_change_password_post/', views.student_change_password_post),
    path('view_dept_post/', views.view_dept_post),
    path('add_complaint_post/', views.add_complaint_post),
    path('view_reply/', views.view_reply),
    path('add_feedback_post/', views.add_feedback_post),
    path('view_anomalousbehaviour_post/', views.view_anomalousbehaviour_post),
    path('view_staffdetails_post/', views.view_staffdetails_post),
    path('view_childprofile_post/', views.view_childprofile_post),

    # path('parent_change_password_post/', views.parent_change_password_post),



# Student  chat
    path('chat1/<id>', views.chat1),
    path('chat_view/', views.chat_view),
    path('chat_send/<msg>', views.chat_send),
    path('User_sendchat/', views.User_sendchat),
    path('User_viewchat/', views.User_viewchat),

# Parent  chat
    path('p_chat1/<id>', views.p_chat1),
    path('p_chat_view/', views.p_chat_view),
    path('p_chat_send/<msg>', views.p_chat_send),
    path('p_User_sendchat/', views.p_User_sendchat),
    path('p_User_viewchat/', views.p_User_viewchat),



    #########################################################3

# urls.py

    # path('chat_with_user/<int:id>/<str:chat_type>/', views.chat_with_user),
    # path('view_chat/', views.view_chat),
    # path('send_chat/<str:msg>/', views.send_chat),


]
