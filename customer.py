from custFunctions import Functions
class Customer:
    def cust(cid): 
        
        obj = Functions(cid)

        ch = 0
        while(ch != '7'):
            ch = input('''select option from below:-
            1.View Available Packages
            2.Book A Package
            3.View Booking History
            4.Check Status
            5.Update Profile
            6.View Profile
            7.Logout
            : ''')

            if ch == '1':
                obj.view_available_packages()
            elif ch == '2':
                obj.book_packages()
            elif ch == '3':
                obj.view_booking_history()
            elif ch == '4':
                obj.check_status()
            elif ch == '5':
                obj.update_profile()
            elif ch == '6':
                obj.view_profile()
            elif ch == '7':
                break
            else:
                print("Enter the valid choice!")


if __name__ == '__main__':
    pass