from admin import Admin
from customer import Customer
from custFunctions import Functions 
import hashlib

Type = None
def register():
    present = False
    u_id = input("Enter the new user ID: ")
    if len(u_id) <= 2:
        print("Length of ID should be greater than three digits!")
    else:
        try:
            with open('TourismManagementSystem/data/credintial.txt','r') as cc:
                for line in cc:
                    str1 = line.strip().split(', ')
                    if str1[0]==u_id:
                        present = True

            if present:
                print("The user id already present!.Please try another")
            else:
                passw = input("Enter the Password: ")
                if len(passw) >= 6:
                    data = f'{u_id}, {hashlib.sha256(passw.encode()).hexdigest()}, {Type}'
                    with open('TourismManagementSystem/data/credintial.txt','a') as ed:
                        ed.write(data + '\n')
                    print("Registration Successful! Please login to continue...")
                    login()
                else:
                    print("Length of password should be greater than six digits!")
        except FileNotFoundError:
            pass

def login():
    attempt = 1
    while attempt <= 3:
        id_input = input("Enter the user ID: ")
        pass_input = input("Enter the Password: ")
        try:
            with open('TourismManagementSystem/data/credintial.txt','r') as cc:
                found = False
                for line in cc:
                    str1 = line.strip().split(', ')
                    if str1[0] == id_input and str1[1] == hashlib.sha256(pass_input.encode()).hexdigest():
                        
                        found = True
                        if str1[2] == 'Admin':
                            print("---------------- Welcome To Tourism Management ----------------")
                            Admin.adm()
                        else:
                            print("---------------- Welcome To Tourism Management ----------------")
                            Customer.cust(id_input) 
                            
                        return
                if not found:
                    print("Enter valid credentials")
                    attempt += 1
        except FileNotFoundError:
            print("Credentials file not found. Please register first.")
            
    print("Too many failed attempts. Access denied.")

import hashlib

def forget_pass():
    id_input = input("Enter the user ID: ")
    phone_number = input("Enter last four digits of your registered phone number: ")
    present = False

    try:
        with open('TourismManagementSystem/data/credintial.txt', 'r') as cc:
            lines = cc.readlines()

        updated_lines = []
        
        update_success = False 

        for line in lines:
            str1 = line.strip().split(', ')
            
            if str1[0] == id_input:
                is_phone_verified = False
                
                try:
                    with open('TourismManagementSystem/data/customerDetails.txt', 'r') as cd:
                        for detail_line in cd:
                            detail_str = detail_line.strip().split(', ')
                            if detail_str[0] == id_input and detail_str[3].strip()[-4:] == phone_number:
                                is_phone_verified = True
                                break
                except FileNotFoundError:
                    pass

                if is_phone_verified:
                    new_pass = input("Enter the new password: ")
                    if len(new_pass) >= 6:
                        str1[1] = hashlib.sha256(new_pass.encode()).hexdigest()
                        update_success = True
                        updated_lines.append(', '.join(str1) + '\n')
                        print("Password reset successfully!")
                    else:
                        print("Length of password should be greater than six digits! Password not changed.")
                        updated_lines.append(line)
                else:
                    print("Phone number verification failed. Password not changed.")
                    updated_lines.append(line)
            else:
                updated_lines.append(line)


        if update_success:
            with open('TourismManagementSystem/data/credintial.txt', 'w') as cc:
                cc.writelines(updated_lines)
        elif not update_success: 
            print("Password reset failed. Invalid User ID provided.")
            
    except FileNotFoundError:
        print("Credentials file not found. Please register first.")

def type_person():
    found = False
    try:
        with open('TourismManagementSystem/data/credintial.txt','r') as cc:
                    for line in cc:
                        str1 = line.strip().split(', ')[2]
                        if str1 == 'Admin':
                            found = True
                  
    except FileNotFoundError:
        print("Credentials file not found. Please register first.")
    global Type
    ch = 0
    while ch not in ['1','2']:
        ch = input('''=====================================================
        Select Type:-
            1.Admin
            2.Customer
            : ''')
        print("=====================================================")
        if ch == '1':
            if found:
                print("Admin registration is not allowed. Please choose Customer type.")
                ch = 0
            else:
                Type = 'Admin'    
        elif ch == '2':
            Type = 'Customer'
        else:
            print("Please select valid option")

if __name__ == '__main__':

    ch = 0
    while ch != '4':

        ch = input('''=====================================================
        Select Option from below:-
        1.Register
        2.Login
        3.Forget Password
        4.Exit
        : ''')
        print("=====================================================")

        if ch == '1':
            type_person()
            register()
        elif ch == '2':
            login()
        elif ch == '3':
            forget_pass()
        elif ch == '4':
            print("Thanks for choosing us...")
        else:
            print("Please enter valid choice!")