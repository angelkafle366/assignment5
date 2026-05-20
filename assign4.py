# 1



dic={'id1':{



    'name': 'rahul',



    'email': 'rahul@gmail.com'},



 



    'id2':{



    'name':'sohan',



    'email': 'sohan@gmail.com'}



}



 



name=input("Enter your name: ").lower()



 



if name in dic['id1']['name'] or name in dic['id2']['name']:



 



    if name=='rahul':



        print(dic['id1']['email'])



    



    elif name=='sohan':



        print(dic['id2']['email'])



 



else:



    print("contact not foun")





 



# 2



shopping_list={"Milk","Bread","Eggs"}



bought={"Bread","Eggs"}



 



unbought_items=shopping_list-bought



 



if unbought_items:



    print("Shoopping complete!")



 



else:



    print("Uncomplete Shopping is ",*unbought_items)



 



 # ********** Or ***************



 



# hopping_list={'milk',"Bread","Eggs"}



# bought={"Bread","Eggs"}



# unbought_items=shopping_list-bought



 



# if not unbought_items:



#     print("Shoopping complete!")



 



# else:



#     print("Uncomplete Shopping is ",*unbought_items)



 



 



 



# 3



class_list=['ram','sita','laxman']



add_newStudent=input("Enter new students!").lower()



if add_newStudent in class_list:



    print("Already present")



 



else:



    class_list.append(add_newStudent)



    print(class_list)



 



 



 



# 4



votes=['Blue','Red','Blue',"Green","Blue"]



if 'Blue' in votes:



    if votes.count('Blue')>=3:



        print("Blue is win")



 



else:



    print("Blue didnot win")



 



 



 



# 5



name=input("Enter your name: ").lower()



grades={



    'ram':92,



    'sita':98



}



 



if name ==grades.keys():



    if grades.keys()=='ram':



        print("You marks is ",grades['ram'])



 



    elif grades.keys()=='Sita':



        print("You marks is ",grades['sita'])



 



else:



    print("grade is not available.")



    



 







# 6



 



applicant={



    "name":"Priya",



    "Skills":['Java','SQL'],



     'experience':2



}



 



required_skills={"Python","Java"}







new_applicant=set(applicant['Skills'])



 



if applicant['experience']>=2 and set(applicant['Skills']).intersection(required_skills):



    print("priya qualifies")



 



else:



    print("priya does not qualify")



 



 



# 7



print(" --- Q7: Baggage Checker ---")



 



banned_items = {"scissors", "knife", "lighter"}



weight       = float(input("Enter baggage weight (kg): "))



item         = input("Enter item name: ").lower()



 



if weight <= 7 and item not in banned_items:



    print("Bag allowed")



else:



    print("Bag not allowed")



 



 



# 8



print(" --- Q8: Update Salary ---")



 



sample_dict = {



    "emp1": {"name": "Jhon",  "salary": 7500},



    "emp2": {"name": "Emma",  "salary": 8000},



    "emp3": {"name": "Shyam", "salary": 500}



}



 



print("Before:", sample_dict["emp3"])



sample_dict["emp3"]["salary"] = 8500



print("After: ", sample_dict["emp3"])







 



 



# 9



print(" --- Q9: Common Items ---")



 



ram_items    = {"apple", "banana", "mango"}



laxman_items = {"orange", "grapes", "peach"}



 



common = ram_items & laxman_items



 



if common:



    print("They have some common items:", common)



else:



    print("They picked completely different items")



 



 



 



# 10



print(" --- Q10: Access Token Validator ---")



 



data_list  = [10, 20, 30]



data_tuple = (10, 20, 30)



data_set   = {10, 30}



data_dict  = {"a": 1, "b": 2}



val        = 20



 



if val in data_list and val in data_tuple:



    if "b" in data_dict and val not in data_set:



        print("Verified Token Routed")



        print("Path A")



    else:



        print("Access Denied / Route Diverted")



        print("Path B")



else:



    print("System Rejects Token")



    print("Path C")



 



 



# Q16



print(" --- Q16: Menu Order ---")



 



menu  = {"Pizza": 15, "Burger": 10, "Salad": 8}



order = "Pizza"



 



if order in menu:



    print(f"{order} price: ${menu[order]}")



else:



    print("Item not found")



 



 



# 17



print(" --- Q17: Score Status ---")



 



student_data = {"name": "Sam", "score": 85}



 



if student_data["score"] >= 80:



    student_data["status"] = "Pass"



else:



    student_data["status"] = "Review"



 



print("Final dictionary:", student_data)



 



 



# 18



print(" --- Q18: Login System ---")



 



database   = {"admin": "1234", "user": "abcd"}



user_input = input("Enter username: ")



user_pass  = input("Enter password: ")



 



if user_input in database and database[user_input] == user_pass:



    print("Login Successful")



else:



    print("Login Failed")



 



 



# 19



print(" --- Q19: Email Blacklist ---")



 



all_emails         = ["ram123@gmail.com", "hari77@gmail.com"]



blacklisted_emails = {"hari77@test.com"}



current_email      = "hari77@test.com"



 



if current_email in all_emails and current_email not in blacklisted_emails:



    print("Email Sent")



else:



    print("Blocked")



 



 



# 20



print(" --- Q20: Inventory Dispatch ---")



 



inventory        = {"A1": 50, "B2": 0, "C3": 10}



restricted_zones = {"B2", "Z9"}



target           = "B2"



 



if target in inventory:



    if target not in restricted_zones and inventory[target] > 0:



        print("Dispatch item")



    else:



        print("Stock error")



else:



    print("Invalid zone")



 



 



# 21



print(" --- Q21: Student Enrollment ---")



 



valid_courses = {"python", "robotics", "java"}



hs_grades     = [9, 10, 11, 12]



 



name   = input("Enter student name: ")



course = input("Enter course (python/robotics/java): ").lower()



grade  = int(input("Enter grade (9-12): "))



 



if course not in valid_courses:



    print(f"{name} selected an invalid course")



elif grade < 9:



    print("Grade too low")



elif grade > 12:



    print("Grade too high")



elif course == "robotics" and grade == 9:



    print(f"{name} is not eligible for {course} — grade too low")



else:



    print(f"{name} is approved for {course}")