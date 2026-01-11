from admFunctions import Functions
class Admin:
    def adm():
        ch = 0
        while(ch != '10'): 
            ch = input('''select option from below:-
            1.Add Packages
            2.View Package
            3.Update Package
            4.Delete Travel Package
            5.search Bookings
            6.Show all Bookings
            7.Customer Details
            8.Approve Bookings
            9.Generate Reports
            10.Logout
            : ''')
            if ch == '1':
                Functions.add_packages()
            elif ch == '2':
                Functions.view_packages()
            elif ch == '3':
                Functions.update_packages()
            elif ch == '4':
                Functions.delete_packages()
            elif ch == '5':
                Functions.search_bookings()
            elif ch == '6':
                Functions.show_all_bookings()
            elif ch == '7':
                Functions.manage_customer_details()
            elif ch == '8':
                Functions.approve_bookings()
            elif ch == '9':
                Functions.generate_reports() 
            elif ch == '10':
                break
            else:
                print("Enter the valid choice!")
if __name__ == '__main__':
    Admin.adm()