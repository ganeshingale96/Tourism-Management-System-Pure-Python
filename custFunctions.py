from prettytable import PrettyTable

class Functions:
    def __init__(self, cid):
        self.cid = cid 
        past = False
        try:            
            with open('TourismManagementSystem/data/customerDetails.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    if str1[0] == self.cid:
                        self.cname = str1[1]
                        past = True
            if not past:
                self.get_detail() 

        except FileNotFoundError:
            print("Customer details file not found. Please log in and complete your profile.") 
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Failed to initialize customer details.")

    def get_detail(self):
        print("Please enter your details...")
        count = 0
        while count < 1:
            self.cname = input("Enter the customer name: ")
            if len(self.cname) < 2:
                print("Please enter valid name")
            else:
                gmail = input("Enter the Gmail: ")
                if len(gmail) < 10:
                    print("Please enter valid email ID")
                else:
                    phone = input("Enter the phone number: ")
                    if len(phone) != 10:
                        print("Please enter valid phone number")
                    else:
                        data = f'{self.cid}, {self.cname}, {gmail}, {phone}'
                        with open('TourismManagementSystem/data/customerDetails.txt','a') as ed:
                            ed.write(data +'\n')
                        print("Details saved successfully!")
                        count +=1 

    def view_available_packages(self):
        table = PrettyTable()
        table.field_names = ["Package ID", "Package Name", "Destination", "Price($)", "Duration(Days)"]
        try:
            with open('TourismManagementSystem/data/packages.txt','r') as pd:
                for pack in pd:
                    str1 = pack.strip().split(', ')
                    table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4]])
            print('*'*35," Available Packages ",'*'*35)
            print(table)
            print('*'*92)
        except FileNotFoundError:
            print("No packages available at the moment.")
            
    def book_packages(self):
        def b_id():
            try:
                with open('TourismManagementSystem/data/bookings.txt','r') as pd:
                    lines = pd.readlines()
                    if lines:
                        lastl = lines[-1].strip().split(', ')
                        last_bid =  int(lastl[1]) 
                    else:
                        last_bid = 100 
                generator = (x for x in range(last_bid+1,last_bid+1000))
                return next(generator)
            except FileNotFoundError:
                return 101 
            except Exception:
                return 101

        if not self.cid or not self.cname:
            print("Error: Customer details or ID missing. Please log in again or complete your profile.")
            return

        self.view_available_packages()
        str1 = None
        print("------------------ Book your package ------------------")
        id = input("Enter the Package id you want to book: ")
        found = False
        try:
            with open('TourismManagementSystem/data/packages.txt','r') as pd:
                for line in pd:
                    str1 = line.strip().split(', ')
                    if str1[0] == id:
                        found = True
                        break
            if found:
                bid = b_id()
                date = input("Enter the date (YYYY-MM-DD): ")
                try:
                    nperson = int(input("Enter the number of person: "))
                    tprice = int(str1[3]) * nperson 
                except ValueError:
                    print("Invalid input for number of persons. Booking cancelled.")
                    return

                data = f'{self.cid}, {bid}, {self.cname}, {str1[1]}, {date}, {nperson}, {tprice}, {"Pending"}'
                with open('TourismManagementSystem/data/bookings.txt','a') as pd:
                    pd.write(data +'\n')
                print("Booking Successful. Status is Pending approval.")
            else:
                print("Select the valid package!")
        except FileNotFoundError:
            print("Packages file not found. Please try again later.")
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Failed to book the package.")

    def view_booking_history(self):
        if not self.cid:
            print("Customer ID not available.")
            return
        table = PrettyTable()
        found = False
        table.field_names = ["Customer ID", "Booking ID", "Your Name", "Package Name", "Booking Date", "Total Persons", "Total Amount($)", "Status"]
        lines = []
        try:
            with open('TourismManagementSystem/data/bookings.txt','r') as bh:
                for line in bh:
                    str1 = line.strip().split(', ')
                    if str1[0] == self.cid:
                        found = True
                        lines.append(line)
                        table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4], str1[5], str1[6], str1[7]])
            
            if found:
                print('*'*50," Your Booking History ",'*'*50)
                print(table)
                print('*'*124)
            else:
                print("No booking history found!")
        except FileNotFoundError:
            print("Bookings file not found. Please try again later.")

    def check_status(self):
        table = PrettyTable()
        found = False
        print("------------------ Check your booking status ------------------")
        bid = input("Enter the booking id: ")
        table.field_names=["Customer ID", "Booking ID", "Customer Name", "Package Name", "Booking Date", "Total Persons", "Total Amount($)", "Status"]
        try:

            with open('TourismManagementSystem/data/bookings.txt','r') as bh:
                for line in bh:
                    str1 = line.strip().split(', ')
                    if str1[1] == bid:
                        found = True
                        table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4], str1[5], str1[6], str1[7]])
                        
            if found:
                print('*'*50," Booking Status Details ",'*'*50)
                print(table)
                print('*'*126)
            else:
                print("Please enter valid booking id.")
        except FileNotFoundError:
            print("Bookings file not found. Please try again later.")

    def update_profile(self):
        if not self.cid:
            print("Customer ID not available for profile update.")
            return

        lines = []
        found = False
        try:
            with open('TourismManagementSystem/data/customerDetails.txt', 'r') as f:
                lines = f.readlines()
            
            updated_lines = []
            for line in lines:
                str1 = line.strip().split(', ')
                if str1[0] == self.cid:
                    found = True
                    print(f'''    ----------------- Your Details -----------------
        ID : {str1[0]}
        Name : {str1[1]}
        Email Id : {str1[2]}
        Phone Number : {str1[3]}
        ------------------------------------------------''')
                    update = input("Do you want to update your details? (y/n): ")
                    if update.lower() == 'y':
                        ch = None
                        while ch != '4': 
                            ch = input('''What do you want to update?
                            1. Name
                            2. Email Id
                            3. Phone Number
                            4. Exit
                            : ''')
                            if ch == '1':
                                str1[1] = input("Enter the new name: ")
                                if len(str1[1]) < 2:
                                    print("Please enter valid name")
                                    ch = '1'
                                else:
                                    self.cname = str1[1]
                                    print("Name updated successfully")
                            elif ch == '2':
                                id = input("Enter the new email id: ")
                                if len(id) < 10:
                                    print("Please enter valid email ID")
                                    ch = '2'
                                else:
                                    str1[2] = id
                                    print("Email Id updated successfully")
                            elif ch == '3':
                                num = input("Enter the new phone number: ")
                                if len(num) < 10:
                                    print("Please enter valid phone number")
                                    ch = '3'
                                else:
                                    str1[3] = num
                                    print("Phone Number updated successfully")
                            elif ch == '4':
                                break
                            else:
                                print("Please enter a valid choice.")
                    updated_line = ', '.join(str1) + '\n'
                    updated_lines.append(updated_line)
                else:
                    updated_lines.append(line)

            if found:
                with open('TourismManagementSystem/data/customerDetails.txt', 'w') as f:
                    f.writelines(updated_lines)
                    print("Profile updated successfully!")
            else:
                print("Customer ID not found in details file.")
        except FileNotFoundError:
            print("Customer details file not found. Please try again later.")
            
    def view_profile(self):
        if not self.cid:
            print("Customer ID not available.")
            return
        found = False
        try:
            with open('TourismManagementSystem/data/customerDetails.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    if str1[0] == self.cid:
                        found = True
                        print(f'''    ----------------- Your Profile -----------------
        ID : {str1[0]}
        Name : {str1[1]}
        Email Id : {str1[2]}
        Phone Number : {str1[3]}
    ------------------------------------------------''')
            if not found:
                print("Profile details not found!")
        except FileNotFoundError:
            print("Customer details file not found. Please try again later.")


            
if __name__ == '__main__':

    # obj = Functions('CUST1') 
    
    # obj.get_detail()
    # obj.view_available_packages()
    # obj.book_packages()
    # obj.view_booking_history()
    # obj.update_profile()
    # obj.check_status()
    # print(obj.b_id())
    pass