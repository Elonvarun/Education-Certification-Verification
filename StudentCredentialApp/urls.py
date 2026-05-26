from django.urls import path

from . import views

urlpatterns = [path("", views.index, name=""),
		path("UniversitySignup.html", views.UniversitySignup, name="UniversitySignup"),
		path("UniversitySignupAction", views.UniversitySignupAction, name="UniversitySignupAction"),
	        path("UniversityLogin.html", views.UniversityLogin, name="UniversityLogin"),
	        path("CompanyLogin.html", views.CompanyLogin, name="CompanyLogin"),
	        path("StudentLogin.html", views.StudentLogin, name="StudentLogin"),
	        path("UniversityLoginAction", views.UniversityLoginAction, name="UniversityLoginAction"),
	        path("CompanyLoginAction", views.CompanyLoginAction, name="CompanyLoginAction"),
	        path("StudentLoginAction", views.StudentLoginAction, name="StudentLoginAction"),
		path("CompanySignup.html", views.CompanySignup, name="CompanySignup"),
		path("CompanySignupAction", views.CompanySignupAction, name="CompanySignupAction"),
		path("EnrollStudent.html", views.EnrollStudent, name="EnrollStudent"),
		path("EnrollStudentAction", views.EnrollStudentAction, name="EnrollStudentAction"),
		path("ViewStudents", views.ViewStudents, name="ViewStudents"),
		path("SendAccessRequest", views.SendAccessRequest, name="SendAccessRequest"),
		path("SendRequest", views.SendRequest, name="SendRequest"),
		path("AccessCertificate", views.AccessCertificate, name="AccessCertificate"),
		path("ViewDetails", views.ViewDetails, name="ViewDetails"),
		path("AccessOwnCertificate", views.AccessOwnCertificate, name="AccessOwnCertificate"),
		path("GrantAccess", views.GrantAccess, name="GrantAccess"),
		path("GrantAccessAction", views.GrantAccessAction, name="GrantAccessAction"),
        path("ViewCertificates", views.ViewCertificates, name="ViewCertificates"),
        path('download_qr/<str:sid>/', views.download_qr, name='download_qr'),


]