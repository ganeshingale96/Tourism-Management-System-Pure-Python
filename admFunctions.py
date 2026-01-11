from prettytable import PrettyTable
import datetime

class Functions:
    def add_packages():
        print("--------------- Add New Package ---------------")
        pkgid = input("Enter the package id:- ")
        if len(pkgid) < 1:
            print("Length of Package ID should be greater than three digits!")
            return
        pkgname = input("Enter the package Name:- ")
        if len(pkgname) <= 2:
            print("Length of Package Name should be greater than three digits!")
            return
        desti = input("Enter the destination:- ")
        if len(desti) <= 2:
            print("Length of Destination should be greater than three digits!")
            return
        price = input("Enter the price($/person):- ")
        if price.isdigit() == False or int(price) <= 0:
            print("Price should be a positive number!")
            return
        dura = input("Enter the duration(days):- ")
        if dura.isdigit() == False or int(dura) <= 0:
            print("Duration should be a positive number!")
            return
        print('-'*47)
        data = f'{pkgid}, {pkgname}, {desti}, {price}, {dura}'
        try:
            with open('TourismManagementSystem/data/packages.txt','a') as ed:
                ed.write(data +'\n')
        except FileNotFoundError:
            print("Packages file not found. Creating a new one.")
        except Exception as e:
            print(f"An error occurred: {e}")
        else:
            print("Package added successfully...")

    def view_packages():
        table = PrettyTable()
        table.field_names = ["Package ID", "Package Name", "Destination", "Price($/person)", "Duration(days)"]
        try:
            with open('TourismManagementSystem/data/packages.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4]])
            print("*"*100)
            print("--------------- Available Travel Packages ---------------")
            print(table)
            print("*"*100)
        except FileNotFoundError:
            print("Packages file not found. Please add packages first.")
        except Exception as e:
            print(f"An error occurred: {e}")
        
    def update_packages():
        ch = 0
        while ch != '6':
            ch = input('''------------------- Update Package -------------------
            What do you want to change ?
            1.Package Id
            2.Package Name
            3.Destination
            4.Price
            5.Duration
            6.Exit
            : ''')
            print("-----------------------------------------------------")
            if ch == '1':
                lines = []
                found = False
                id = input("Enter Old Package ID: ")
                try:
                    with open('TourismManagementSystem/data/packages.txt','r') as ed:
                        for line in ed:
                            str1 = line.strip().split(', ')
                            if str1[0] == id:
                                found = True
                                str1[0] = input("Enter New Package ID: ")
                                lines.append(f'{str1[0]}, {str1[1]}, {str1[2]}, {str1[3]}, {str1[4]}\n')
                            else:
                                lines.append(line)

                    if found:
                        with open('TourismManagementSystem/data/packages.txt','w') as ed:
                            ed.writelines(lines)
                        print("Package ID Updated successfully...")
                    else:
                        print("Package not found...")
                except FileNotFoundError:
                    print("Packages file not found. Please add packages first.")
                except Exception as e:
                    print(f"An error occurred: {e}")
            elif ch == '2':
                lines = []
                found = False
                id = input("Enter Package ID: ")
                try:
                    with open('TourismManagementSystem/data/packages.txt','r') as ed:
                        for line in ed:
                            str1 = line.strip().split(', ')
                            if str1[0] == id:
                                found = True
                                str1[1] = input("Enter New Package Name: ")
                                lines.append(f'{str1[0]}, {str1[1]}, {str1[2]}, {str1[3]}, {str1[4]}\n')
                            else:
                                lines.append(line)

                    if found:
                        with open('TourismManagementSystem/data/packages.txt','w') as ed:
                            ed.writelines(lines)
                        print("Package Name Updated successfully...")
                    else:
                        print("Package not found...")
                except FileNotFoundError:
                    print("Packages file not found. Please add packages first.")
                except Exception as e:
                    print(f"An error occurred: {e}")
            elif ch == '3':
                lines = []
                found = False
                id = input("Enter Package ID: ")
                try:
                    with open('TourismManagementSystem/data/packages.txt','r') as ed:
                        for line in ed:
                            str1 = line.strip().split(', ')
                            if str1[0] == id:
                                found = True
                                str1[2] = input("Enter New Destination: ")
                                lines.append(f'{str1[0]}, {str1[1]}, {str1[2]}, {str1[3]}, {str1[4]}\n')
                            else:
                                lines.append(line)

                    if found:
                        with open('TourismManagementSystem/data/packages.txt','w') as ed:
                            ed.writelines(lines)
                        print("Destination Updated successfully...")
                    else:
                        print("Package not found...")
                except FileNotFoundError:
                    print("Packages file not found. Please add packages first.")
                except Exception as e:
                    print(f"An error occurred: {e}")
            elif ch == '4':
                lines = []
                found = False
                id = input("Enter Package ID: ")
                try:
                    with open('TourismManagementSystem/data/packages.txt','r') as ed:
                        for line in ed:
                            str1 = line.strip().split(', ')
                            if str1[0] == id:
                                found = True
                                str1[3] = input("Enter New Package Price: ")
                                lines.append(f'{str1[0]}, {str1[1]}, {str1[2]}, {str1[3]}, {str1[4]}\n')
                            else:
                                lines.append(line)

                    if found:
                        with open('TourismManagementSystem/data/packages.txt','w') as ed:
                            ed.writelines(lines)
                        print("Package Price Updated successfully...")
                    else:
                        print("Package not found...")
                except FileNotFoundError:
                    print("Packages file not found. Please add packages first.")
                except Exception as e:
                    print(f"An error occurred: {e}")
            elif ch == '5':
                lines = []
                found = False
                id = input("Enter Package ID: ")
                try:
                    with open('TourismManagementSystem/data/packages.txt','r') as ed:
                        for line in ed:
                            str1 = line.strip().split(', ')
                            if str1[0] == id:
                                found = True
                                str1[4] = input("Enter New Package Duration: ")
                                lines.append(f'{str1[0]}, {str1[1]}, {str1[2]}, {str1[3]}, {str1[4]}\n')
                            else:
                                lines.append(line)

                    if found:
                        with open('TourismManagementSystem/data/packages.txt','w') as ed:
                            ed.writelines(lines)
                        print("Package Duration Updated successfully...")
                    else:
                        print("Package not found...")
                except FileNotFoundError:
                    print("Packages file not found. Please add packages first.")
                except Exception as e:
                    print(f"An error occurred: {e}")
            elif ch == '6':
                pass
            else:
                print("Enter valid choice !!")
    def delete_packages():
        print("--------------- Delete Package ---------------")
        id = input("Enter Package ID: ")
        lines = []
        found = False
        try:
            with open('TourismManagementSystem/data/packages.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    if str1[0] == id:
                        found = True
                        continue
                    lines.append(line)
            if found:
                with open('TourismManagementSystem/data/packages.txt','w') as ed:
                    ed.writelines(lines)
                print("Package removed successfully...")
            else:
                print("Package ID not found...")
        except FileNotFoundError:
            print("Packages file not found. Please add packages first.")
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Failed to delete package.")

    def search_bookings():
        print("--------------- Search Bookings by Customer ID ---------------")
        id = input("Enter Customer ID: ")
        lines = []
        found = False
        try:
            with open('TourismManagementSystem/data/bookings.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    if str1[0] == id:
                        found = True
                        lines.append(line)
        except FileNotFoundError:
            print("Bookings file not found. Please add bookings first.")
        except Exception as e:
            print(f"An error occurred: {e}")
        if found:
            table = PrettyTable()
            table.field_names = ["Customer ID", "Booking ID", "Customer Name", "Package Name", "Booking Date", "Total Persons", "Total Amount($)", "Status"]
            for line in lines:
                str1 = line.strip().split(', ')
                table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4], str1[5], str1[6], str1[7]])
            print(table)
        else:
            print("No bookings found for this Customer ID...") 

    def show_all_bookings():
        print('*'*57," Show All Bookings ",'*'*57)
        table = PrettyTable()
        table.field_names = ["Customer ID", "Booking ID", "Customer Name", "Package Name", "Booking Date", "Total Persons", "Total Amount($)", "Status"]
        try:
            with open('TourismManagementSystem/data/bookings.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4], str1[5], str1[6], str1[7]])
            print(table)
            print('*'*136)
        except FileNotFoundError:
            print("Bookings file not found. Please add bookings first.")
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Failed to retrieve bookings.")

    def manage_customer_details():
        table = PrettyTable()
        table.field_names = ["Customer ID", "Name", "Email Id", "Phone Number"]
        try:
            with open('TourismManagementSystem/data/customerDetails.txt','r') as cd:
                for line in cd:
                    str1 = line.strip().split(', ')
                    table.add_row([str1[0], str1[1], str1[2], str1[3]])
            print('*'*30," Customer Details ",'*'*30)
            print(table)
            print('*'*80)
        except FileNotFoundError:
            print("Customer details file not found. Please add customer details first.")
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Failed to retrieve customer details.")

    def approve_bookings():
        table = PrettyTable()
        table.field_names = ["Customer ID", "Booking ID", "Customer Name", "Package Name", "Booking Date", "Total Persons", "Total Amount($)", "Status"]
        try:
            with open('TourismManagementSystem/data/bookings.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    if str1[7].strip().lower() == "pending":
                        table.add_row([str1[0], str1[1], str1[2], str1[3], str1[4], str1[5], str1[6], str1[7]])
    
            print("*"*52," Pending Bookings ",'*'*52)
            print(table)
            print("*"*125)
            bid = input("Enter Booking Id you want to approve: ")
            lines = []
            found = False
            with open('TourismManagementSystem/data/bookings.txt','r') as ed:
                for line in ed:
                    str1 = line.strip().split(', ')
                    if str1[1] == bid:
                        found = True
                        decision = input("Approve this booking? (y/n): ")
                        if decision.lower() == 'y' or 'yes':
                            str1[7] = "Approved"
                        else:
                            str1[7] = "Rejected"
                        lines.append(f'{str1[0]}, {str1[1]}, {str1[2]}, {str1[3]}, {str1[4]}, {str1[5]}, {str1[6]}, {str1[7]}\n')
                    else:
                        lines.append(line)
            if found:
                with open('TourismManagementSystem/data/bookings.txt','w') as ed:
                    ed.writelines(lines)
                print("Updated bookings status.")
            else:
                print("Please enter a valid booking ID.")
        except FileNotFoundError:
            print("Bookings file not found. Please add bookings first.")
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Failed to approve bookings.")

    def generate_reports():
            import datetime 

            print("--------------- Generate Sales and Booking Report ---------------")

            start_date_str = input("Start Date (YYYY-MM-DD, leave blank for beginning): ").strip()
            end_date_str = input("End Date (YYYY-MM-DD, leave blank for today): ").strip()

            start_date = None
            end_date = datetime.date.today()

            try:
                if start_date_str:
                    start_date = datetime.datetime.strptime(start_date_str, '%Y-%m-%d').date()
                if end_date_str:
                    end_date = datetime.datetime.strptime(end_date_str, '%Y-%m-%d').date()
                
                if start_date and start_date > end_date:
                    print("Start date is after end date. Using full range.")
                    start_date = None
                    end_date = datetime.date.today()
            except ValueError:
                print("Invalid date format detected. Using full range.")
                start_date = None
                end_date = datetime.date.today()

            bookings_file = 'TourismManagementSystem/data/bookings.txt'
            try:
                with open(bookings_file, 'r') as file:
                    lines = file.readlines()
            except FileNotFoundError:
                print(f"File not found: {bookings_file}")
                return

            total_bookings_in_range = 0 
            approved_count = 0
            pending_count = 0 
            rejected_count = 0 
            total_revenue = 0.0

            for line in lines:
                parts = line.strip().split(', ')
                if len(parts) != 8:
                    continue

                status = parts[7].strip().lower()
                
                try:
                    booking_date = datetime.datetime.strptime(parts[4].strip(), '%Y-%m-%d').date()
                except ValueError:
                    continue 
                    

                if (not start_date or booking_date >= start_date) and (booking_date <= end_date):
                    
                    total_bookings_in_range += 1 

                    if status == "approved":
                        approved_count += 1
                        try:
                            total_revenue += float(parts[6].strip())
                        except ValueError:
                        
                            pass 
                    elif status == "pending": 
                        pending_count += 1
                    elif status == "rejected": 
                        rejected_count += 1

            table = PrettyTable()
            table.field_names = ["Metric", "Value"]
            
            display_start = start_date.strftime('%Y-%m-%d') if start_date else 'Beginning'
            display_end = end_date.strftime('%Y-%m-%d')

            table.add_row(["Time Period", f"{display_start} to {display_end}"])
            table.add_row(["Total Bookings in Range", total_bookings_in_range]) 
            table.add_row(["Pending Bookings", pending_count]) 
            table.add_row(["Rejected Bookings", rejected_count])
            table.add_row(["Approved Bookings", approved_count])
            table.add_row(["Total Revenue ($)", f"{total_revenue:.2f}"])

            print('*' * 11," Sales and Booking Report ",'*' * 11)
            print(table)
            print("*" * 50)


if __name__ == '__main__':
    # Functions.add_packages()
    # Functions.view_packages()
    # Functions.update_packages()
    # Functions.delete_packages()
    Functions.manage_customer_details()
    # Functions.approve_bookings()
    # Functions.show_all_bookings()
    # Functions.search_bookings()
    # Functions.generate_reports()