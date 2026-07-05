first_name="Joydeb" #string
last_name="Nath" #string
age=21 #int
country="Bangladesh" #string
city="Chattogram" #string
is_married= False #boolean 

personal_info={'first_name':'Joydeb',
               'last_name':'Nath',
               'age':'21',
               'country':'Bangladesh',
               'city':'Chattogram',
               'is_married':'False'} #dictionary

skills=['HTML','CSS','JAVA','PYTHON'] #list
print(first_name) #print
print("length:", len(first_name)) #using len() function helps to find out length number
print(personal_info) #print
print("length:",len(personal_info)) #print
print(age) #print

print("country:",country) #print
print("city:",city) #print
print("is_married:",is_married) #print


#taking input from user
second_name = input("What's your name??") #input function helps to take input from user
age_input = input('Enter your earth live') #input function helps to take input from user
print(second_name) #must be print to see the output of input function
print(age_input) 



#changing data type
#int to float
num_int=10
print('num_int:', num_int)
num_float=float(num_int)
print('num_float:', num_float)

#float to int
gravity=9.81
print(int(gravity))

#int to string
num2_int=12
print(str(num2_int))

#string to int or float
num3='10.55'
print( int(float(num3)))
print( float(num3))
#string to list
name='JOYDEB'
print( list(name))