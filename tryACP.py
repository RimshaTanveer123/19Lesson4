try: 
    num = int(input("Enter your age: "))
    if num % 2 == 0: 
        print("age is even")
    else:
        print("age is odd")

#handles value error exception    
except ValueError:
    print("Please Enter Valid Value")
	
except:
    print("something is wrong")