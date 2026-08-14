#Seatwork 1
from pyscript import display, document


fullname = 'Julian Logan Opeda Anaque' # string
ag3_s = 15 # integer
height = 170 # float
dream_countries = ['France', 'Sweden', 'Norway'] #list
student_type = False #boolean
dict = {'Color':'Rasberry Red', 'car_brand':'Mitsubishi', 'shoe_size':"9.5", 'best_friends':'Darvine Jas Mitchell, Joaquin Ponce, Jacob Minguillo,'} #dict
five_fruits = set(['Mango', 'Banana', 'Apple', 'Grapes', 'Watermelon']) #set
days_in_a_week = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday') #tuple

display(f'Whats up! My name is {fullname}. I am {ag3_s} years old.', target='result')

display(f'I am {height} cm tall.', target='result')

display(f'I REALLY want to visit {dream_countries[0]}, {dream_countries[1]}, and {dream_countries[2]} someday.', target='result')

display(f'Am I a new student? {student_type}', target='result')

display(f'My favorite color is {dict["Color"]}. My car is a {dict["car_brand"]}. My shoe size is {dict["shoe_size"]} but it really depends on the brand. My best friends are {dict["best_friends"]} I dont know who I will be without them', target='result')

display(f'I actually dont eat fruits but if I had to choose, it would be {", ".join(five_fruits)}', target='result')

display(f'The days of the week are {days_in_a_week[0]}, {days_in_a_week[1]}, {days_in_a_week[2]}, {days_in_a_week[3]}, {days_in_a_week[4]}, {days_in_a_week[5]}, and {days_in_a_week[6]}', target='result')