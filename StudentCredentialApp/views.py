from django.shortcuts import render,redirect
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
from django.conf import settings
import os
import json
from web3 import Web3, HTTPProvider
import hashlib
import os
from django.core.files.storage import FileSystemStorage
import pickle
from .models import *
from .aes import *
import base64

global details, username, school_name, company_name
details=''
global contract
one={
    'from':'0x9d7377B5c56832c19EC53bFf307563726eBa93A3'
}

def readDetails(contract_type):
    global details
    details = ""
    print(contract_type+"======================")
    blockchain_address = 'http://127.0.0.1:7545' #Blokchain connection IP
    web3 = Web3(HTTPProvider(blockchain_address))
    # web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'Student.json' #student contract code
    deployed_contract_address = '0xC06B72b7Da71aab38127527DE6D876EdBaD4E067' #hash address to access student contract
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi) #now calling contract to access data
    if contract_type == 'schoolcompany':
        details = contract.functions.getUniversityCompany().call(one)
    if contract_type == 'enrollstudent':
        details = contract.functions.getStudent().call(one)
    if contract_type == 'credential':
        details = contract.functions.getCredential().call(one)
    if contract_type == 'accessrequest':
        details = contract.functions.getAccess().call(one)
    print(details)    

def saveDataBlockChain(currentData, contract_type):
    global details
    global contract
    details = ""
    blockchain_address = 'http://127.0.0.1:7545'
    web3 = Web3(HTTPProvider(blockchain_address))
    # web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'Student.json' #student contract file
    deployed_contract_address = '0xC06B72b7Da71aab38127527DE6D876EdBaD4E067' #contract address
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    readDetails(contract_type)
    if contract_type == 'schoolcompany':
        details+=currentData
        msg = contract.functions.addUniversityCompany(details).transact(one)

    if contract_type == 'enrollstudent':
        details+=currentData
        msg = contract.functions.enrollStudent(details).transact(one)

    if contract_type == 'credential':
        details+=currentData
        msg = contract.functions.setCredentialData(details).transact(one)
    
    if contract_type == 'accessrequest':
        details+=currentData
        msg = contract.functions.setAccessRequest(details).transact(one)


def saveDataBlockChain1(currentData, contract_type):
    global details
    global contract
    details = ""
    blockchain_address = 'http://127.0.0.1:7545'
    web3 = Web3(HTTPProvider(blockchain_address))
    # web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'Student.json' #student contract file
    deployed_contract_address = '0xC06B72b7Da71aab38127527DE6D876EdBaD4E067' #contract address
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    if contract_type == 'credential':
        msg = contract.functions.setCredentialData(currentData).transact(one)
    
    

# def StudentLoginAction(request):
#     if request.method == 'POST':
#         global details, username
#         username = request.POST.get('username', False)
#         readDetails('enrollstudent')
#         arr = details.split("\n")
#         status = "none"
#         for i in range(len(arr)-1):
#             array = arr[i].split("#")
#             if array[1] == username:
#                 status = "success"
#                 break
#         if status == "success":
#             context= {'data':'Welcome '+username}
#             return render(request, "StudentScreen.html", context)
#         else:
#             context= {'data':'Invalid username'}
#             return render(request, 'StudentLogin.html', context)            
        
def StudentLoginAction(request):
    if request.method == 'POST':
        global details, username
        username = request.POST.get('username', False)
        
        # Read the details of enrolled students
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        
        # Check if the username exists in the records
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[1] == username:  # Assuming array[1] is the username
                status = "success"
                break
        
        if status == "success":
            # Store the username in the session
            request.session['username'] = username
            
            # Pass a success message to the template
            context = {'data': 'Welcome ' + username}
            return render(request, "StudentScreen.html", context)
        else:
            # If invalid username, pass an error message
            context = {'data': 'Invalid username'}
            return render(request, 'StudentLogin.html', context)

def CompanyLoginAction(request):
    if request.method == 'POST':
        global details, username, school_name, company_name
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == 'company' and array[4] == username and array[5] == password:
                status = "success"
                company_name = array[1]
                break
        if status == "success":
            context= {'data':'Welcome '+username}
            return render(request, "CompanyScreen.html", context)
        else:
            context= {'data':'Invalid username'}
            return render(request, 'CompanyLogin.html', context)

def UniversityLoginAction(request):
    if request.method == 'POST':
        global details, username, school_name, company_name
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print(array)
            if array[0] == 'university' and array[4] == username and array[5] == password:
                status = "success"
                school_name = array[1]
                break
        if status == "success":
            context= {'data':'Welcome '+username}
            return render(request, "UniversityScreen.html", context)
        else:
            context= {'data':'Invalid username'}
            return render(request, 'UniversityLogin.html', context)


def index(request):
    if request.method == 'GET':
       return render(request, 'index.html', {})

def EnrollStudent(request):
    if request.method == 'GET':
       return render(request, 'EnrollStudent.html', {})    

def UniversityLogin(request):
    if request.method == 'GET':
       return render(request, 'UniversityLogin.html', {})

def CompanyLogin(request):
    if request.method == 'GET':
       return render(request, 'CompanyLogin.html', {})    

def StudentLogin(request):
    if request.method == 'GET':
       return render(request, 'StudentLogin.html', {})

def UniversitySignup(request):
    if request.method == 'GET':
       return render(request, 'UniversitySignup.html', {})

def CompanySignup(request):
    if request.method == 'GET':
       return render(request, 'CompanySignup.html', {})

def UniversitySignupAction(request):
    if request.method == 'POST':
        global details
        school = request.POST.get('t1', False)
        address = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        user = request.POST.get('t4', False)
        password = request.POST.get('t5', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[4] == user:
                status = user+" Username already exists"
                break
        if status == "none":
            data = "university#"+school+"#"+address+"#"+contact+"#"+user+"#"+password+"\n"
            saveDataBlockChain(data,"schoolcompany")
            context = {"data":"University signup task completed"}
            return render(request, 'UniversitySignup.html', context)
        else:
            context = {"data":status}
            return render(request, 'UniversitySignup.html', context)
                               
def CompanySignupAction(request):
    if request.method == 'POST':
        global details
        company = request.POST.get('t1', False)
        address = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        user = request.POST.get('t4', False)
        password = request.POST.get('t5', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[4] == user:
                status = user+" Username already exists"
                break
        if status == "none":
            data = "company#"+company+"#"+address+"#"+contact+"#"+user+"#"+password+"\n"
            saveDataBlockChain(data,"schoolcompany")
            context = {"data":"Company signup task completed"}
            return render(request, 'CompanySignup.html', context)
        else:
            context = {"data":status}
            return render(request, 'CompanySignup.html', context)            
                
def ViewStudents(request):
    if request.method == 'GET':
        global details, username, school_name
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['University Name','Student ID','Student Name','University Details','Course Name','Joining Date']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            print(arr[i])
            array = arr[i].split("#")
            output += "<tr><td>"+font+array[0]+"</td>"
            output += "<td>"+font+array[1]+"</td>"
            output += "<td>"+font+array[2]+"</td>"
            output += "<td>"+font+array[3]+"</td>"
            output += "<td>"+font+array[4]+"</td>"
            output += "<td>"+font+array[5]+"</td>"
        context= {'data':output}        
        return render(request, 'ViewStudents.html', context)            
        
def EnrollStudentAction(request):
    if request.method == 'POST':
        global details, username, school_name

        sid = request.POST.get('t1', False)
        sname = request.POST.get('t2', False)
        school_details = request.POST.get('t3', False)
        course = request.POST.get('t4', False)
        joining_date = request.POST.get('t5', False)
        certificate_details = request.POST.get('certificate_details', False)
        certificate = request.FILES.get('certificate', None)

        # Read existing student records
        readDetails('enrollstudent')
        arr = details.split("\n")

        status = "none"
        for i in range(len(arr) - 1):
            array = arr[i].split("#")
            if array[1] == sid:  # Student ID check
                status = sid + " Student ID already exists"
                break

        if status == "none":

            certificate_hashcode = "None"

            # 🔥 Handle certificate upload and hash generation
            if certificate:
                certificate_content = certificate.read()

                # Reset pointer after read
                certificate.seek(0)

                # Generate unique SHA256 hash
                certificate_hashcode = hashlib.sha256(
                    certificate_content).hexdigest()

                print("Hash:", certificate_hashcode)
                print("File size:", len(certificate_content))

                certificate_dir = 'static/certificates/'
                if not os.path.exists(certificate_dir):
                    os.makedirs(certificate_dir)

                certificate_path = f'{certificate_dir}{sid}.png'

                # Save file safely
                with open(certificate_path, 'wb') as f:
                    for chunk in certificate.chunks():
                        f.write(chunk)
                
                key = get_or_create_key("aes_key.pem")
                encrypted_image = encrypt_image(certificate_path, key)
                print('============================')
                print(encrypted_image)
                enc_dir = 'static/enc_files/'
                with open(f'{enc_dir}{sid}.png', "wb") as f:
                    f.write(encrypted_image)
                print("Image encrypted and saved as encrypted_image.png")
                
                txt_file = 'static/enc_txt'
                encoded_data = base64.b64encode(encrypted_image).decode('utf-8')
                with open(f'{txt_file}{sid}.txt', 'w') as f:
                    f.write(encoded_data)
                # print(f"Encrypted image data stored in {filename}")
            # 🔥 Blockchain data
            data = (
                school_name + "#" + sid + "#" + sname + "#" +
                school_details + "#" + course + "#" +
                joining_date + "#" + certificate_details + "#" +
                str(certificate_hashcode) + "#" + "\n"
            )

            saveDataBlockChain(data, "enrollstudent")

            # 🔥 QR Code generation
            qr_code_dir = 'static/qrcode/'
            if not os.path.exists(qr_code_dir):
                os.makedirs(qr_code_dir)

            student_data = (
                sid + "#" + sname + "#" + school_details + "#" +
                course + "#" + joining_date + "#" +
                certificate_details + "#" + certificate_hashcode
            )

            qr_code_path = f'{qr_code_dir}{sid}.png'
            qr = pyqrcode.create(student_data)
            qr.png(qr_code_path, scale=6)

            return redirect(f'/download_qr/{sid}/')

        else:
            context = {"data": status}
            return render(request, 'EnrollStudent.html', context)

import os
def ViewCertificates(request):
    if request.method == 'GET':
        global details, username, school_name

        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="">'

        headers = [
            'University Name', 'Student ID', 'Student Name',
            'University Details', 'Course Name', 'Joining Date',
            'Certificate Details', 'Hashcode',
            'Certificate', 'QR Code'
        ]

        output += "<tr>"
        for h in headers:
            output += "<th>" + font + h + "</th>"
        output += "</tr>"

        # Read student blockchain data
        readDetails('enrollstudent')
        arr = details.split("\n")

        for i in range(len(arr) - 1):
            array = arr[i].split("#")

            # Ensure correct record length
            if len(array) >= 8:
                output += "<tr>"

                # Student data
                output += "<td>" + font + array[0] + "</td>"
                output += "<td>" + font + array[1] + "</td>"
                output += "<td>" + font + array[2] + "</td>"
                output += "<td>" + font + array[3] + "</td>"
                output += "<td>" + font + array[4] + "</td>"
                output += "<td>" + font + array[5] + "</td>"
                output += "<td>" + font + array[6] + "</td>"

                # 🔥 Correct hash index
                certificate_hashcode = array[7]
                output += "<td>" + font + certificate_hashcode + "</td>"

                # 🔥 Certificate image
                certificate_path = f'static/certificates/{array[1]}.png'

                if os.path.exists(certificate_path):
                    output += f'<td><img src="/{certificate_path}" width="100" height="100"></td>'
                else:
                    output += "<td>No certificate</td>"

                # 🔥 QR Code image
                qr_code_path = f'static/qrcode/{array[1]}.png'

                if os.path.exists(qr_code_path):
                    output += f'<td><img src="/{qr_code_path}" width="100" height="100"></td>'
                else:
                    output += "<td>No QR</td>"

                output += "</tr>"

        output += "</table>"

        context = {'data': output}
        return render(request, 'ViewCertificates.html', context)



def download_qr(request, sid):
    # Construct the path to your QR code file
    qr_code_path = os.path.join('static', 'qrcode', f'{sid}.png')
    
    # Log or print to verify the correct path
    print(f"QR Code Path: {qr_code_path}")

    # Check if the QR code file exists
    if os.path.exists(qr_code_path):
        # Serve the QR code file for download
        with open(qr_code_path, 'rb') as f:
            response = HttpResponse(f.read(), content_type='image/png')
            response['Content-Disposition'] = f'attachment; filename={sid}_qr_code.png'
            return response
    else:
        return HttpResponse("Error: QR Code not found.", status=404)
    
import pyqrcode

def checkID(student_id):
    readDetails('certificate')
    arr = details.split("\n")
    for record in arr:
        if student_id in record:
            return True 
    return False 


def student_details(request, sid):
    qr_code_path = f'static/qrcode/{sid}.png'
    if os.path.exists(qr_code_path):
        qr = pyqrcode.QRCode(qr_code_path)
        decoded_data = qr.data.decode('utf-8')
        student_data = decoded_data.split('#')
        student_details = {
            'sid': student_data[0],
            'certificate': student_data[1],
            'issue_date': student_data[2],
            'hashcode': student_data[3]
        }
        return render(request, 'StudentDetails.html', {'student_details': student_details})
    else:
        return HttpResponse("Error: QR Code not found.", status=404)

def AccessOwnCertificate(request):
    if request.method == 'GET':

        username = request.session.get('username', None)

        if not username:
            return redirect('StudentLogin')

        global details, school_name

        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="">'

        headers = [
            'University Name', 'Student ID', 'Student Name',
            'University Details', 'Course Name', 'Joining Date',
            'Certificate Details', 'Hashcode',
            'Certificate', 'QR Code'
        ]

        output += "<tr>"
        for h in headers:
            output += "<th>" + font + h + "</th>"
        output += "</tr>"

        readDetails('enrollstudent')
        arr = details.split("\n")

        qr_download_path = None

        for i in range(len(arr) - 1):
            array = arr[i].split("#")

            if len(array) >= 8 and array[1] == username:

                output += "<tr>"

                for j in range(7):
                    output += "<td>" + font + array[j] + "</td>"

                certificate_hashcode = array[7]
                output += "<td>" + font + certificate_hashcode + "</td>"

                certificate_path = f'static/certificates/{array[1]}.png'
                if os.path.exists(certificate_path):
                    output += f'<td><img src="/{certificate_path}" width="100" height="100"></td>'
                else:
                    output += "<td>No certificate</td>"

                qr_code_path = f'static/qrcode/{array[1]}.png'
                if os.path.exists(qr_code_path):
                    output += f'<td><img src="/{qr_code_path}" width="100" height="100"></td>'
                    qr_download_path = "/" + qr_code_path  # 🔥 store path
                else:
                    output += "<td>No QR</td>"

                output += "</tr>"
                break

        output += "</table>"

        context = {
            'data': output,
            'qr_download_path': qr_download_path  # 🔥 send to template
        }
        return render(request, 'AccessOwnCertificate.html', context)
from django.http import FileResponse
    
def DownloadOwnQR(request):
    username = request.session.get('username', None)

    if not username:
        return redirect('StudentLogin')

    qr_code_path = f'static/qrcode/{username}.png'

    if os.path.exists(qr_code_path):
        return FileResponse(open(qr_code_path, 'rb'), as_attachment=True, filename="QR_Code.png")

    return redirect('AccessOwnCertificate')

def ViewDetails(request):
    if request.method == 'GET':
        output = '<table border=1 align=center width=100%>'
        font = '<font size="" color="black">'
        arr = ['Student ID', 'Student Name', 'Course Name', 'Contact No', 'Address Details', 'Date & Time', 'Certificate Signature (Hashcode)', 'QR Code']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('certificate')
        arr = details.split("\n")
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            output += "<tr><td>"+font+array[0]+"</td>"
            output += "<td>"+font+array[1]+"</td>"
            output += "<td>"+font+array[2]+"</td>"
            output += "<td>"+font+array[3]+"</td>"
            output += "<td>"+font+array[4]+"</td>"
            output += "<td>"+font+array[5]+"</td>"
            output += "<td>"+font+array[6]+"</td>"
            output+='<td><img src="/static/qrcode/'+array[0]+'.png" width="200" height="200"></img></td>'
        output+="<br/><br/><br/><br/><br/><br/>"
        return render('ViewDetails.html', msg=output)     

    

def SendAccessRequest(request):
    context ={}
    if request.method == 'GET':
        global details, username, school_name
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['School Name','Student ID','Student Name','School Details','Course Name','Joining Date','Send Access Request']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            output += "<tr><td>"+font+array[0]+"</td>"
            output += "<td>"+font+array[1]+"</td>"
            output += "<td>"+font+array[2]+"</td>"
            output += "<td>"+font+array[3]+"</td>"
            output += "<td>"+font+array[4]+"</td>"
            output += "<td>"+font+array[5]+"</td>"
            output += '<td style="background-color: #f8f9fa; text-align: center;"><a href="SendRequest?t1=' + array[1] + '" style="font-size: 1.2rem; color: white; background-color: #3445db; padding: 8px 12px; border-radius: 5px; text-decoration: none; transition: background-color 0.3s ease;">Click Here</a></td></tr>'        
            context= {'data':output}        
        return render(request, 'SendAccessRequest.html', context=context) 

def SendRequest(request):
    if request.method == 'GET':
        global company_name

        sid = request.GET.get('t1')

        AccessPoint(
            sid=sid,
            company=company_name,
            status="Pending"
        ).save()

        context = {"data": "Access Request sent to student: " + sid}
        return render(request, 'SendAccessRequest.html', context)


def checkAccess(credential_arr, sid):
    status = False
    for i in range(len(credential_arr)-1):
        arr = credential_arr[i].split("#")
        if arr[0] == sid and arr[1] == company_name and arr[2] == "Accepted":
            status = True
            break
    return status    

def AccessCertificate(request):
    if request.method == 'GET':
        global details, username, company_name

        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="">'

        headers = [
            'University Name', 'Student ID', 'Student Name',
            'University Details', 'Course Name', 'Joining Date',
            'Certificate Details', 'Hashcode', 'Certificate'
        ]

        output += "<tr>"
        for h in headers:
            output += "<th>" + font + h + "</th>"

        readDetails('enrollstudent')
        records = details.split("\n")

        for record in records:
            array = record.split("#")

            if len(array) >= 8:
                sid = array[1]

                # ✅ Only show certificate if access is accepted
                if AccessPoint.objects.filter(
                        sid=sid,
                        company=company_name,
                        status="Accepted"
                ).exists():

                    output += "<tr>"
                    output += "<td>" + font + array[0] + "</td>"
                    output += "<td>" + font + array[1] + "</td>"
                    output += "<td>" + font + array[2] + "</td>"
                    output += "<td>" + font + array[3] + "</td>"
                    output += "<td>" + font + array[4] + "</td>"
                    output += "<td>" + font + array[5] + "</td>"
                    output += "<td>" + font + array[6] + "</td>"
                    output += "<td>" + font + array[7] + "</td>"

                    # Certificate image
                    output += (
                        '<td><img src="/static/certificates/' +
                        sid + '.png" width="200" height="200"></td>'
                    )

                    output += "</tr>"

        output += "</table>"

        context = {'data': output}
        return render(request, 'AccessCertificate.html', context)

def ViewDetails(request):
    if request.method == 'GET':
        global details, username
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['University Name','Student ID','Student Name','School Details','Course Name','Joining Date']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[1] == username:
                output += "<tr><td>"+font+array[0]+"</td>"
                output += "<td>"+font+array[1]+"</td>"
                output += "<td>"+font+array[2]+"</td>"
                output += "<td>"+font+array[3]+"</td>"
                output += "<td>"+font+array[4]+"</td>"
                output += "<td>"+font+array[5]+"</td>"
        context= {'data':output}        
        return render(request, 'ViewDetails.html', context)  

def GrantAccess(request):
    if request.method == 'GET':
        global details, username
        output = '<table border=1 align=center width=100%>'
        font = '<font size="" color="white">'
        arr = ['Student ID','Company Name','Access Status','Grant Access']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        ff = AccessPoint.objects.filter(sid = username)
        for i in ff:
            point = i.__dict__
            del point['_state']
            one = f"<a href='GrantAccessAction?t2={point['company']}&&t3={str(point['id'])}'>Click Here</a></td></tr>"
            output+="<tr><td>"+point['sid']+"</td><td>"+point['company']+"</td><td>"+str(point['status'])+"</td><td>"+one
        context= {'data':output}        
        return render(request, 'GrantAccess.html', context)  

def GrantAccessAction(request):
    if request.method == 'GET':
        global details, username, company_name
        company =request.GET.get('t2',0)
        id = request.GET.get('t3', 0)
        access =AccessPoint.objects.filter(id=int(id)).last()
        print(id,company)
        access.status = "Accepted"
        access.save()
        context = {"data":"Access Request granted to company: "+company}
        return render(request, 'StudentScreen.html', context)
        










        

