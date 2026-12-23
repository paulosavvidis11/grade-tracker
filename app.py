grades=[]
courses=[]
while True:
    print("1:Add lesson. ")
    print("2:Display the courses and the grades. ")
    print("3:Display the average. ")
    print("4:Exit. ")
    ch=input("Choose your choice. ")
    if(ch=='1'):
        print("Type your course. ")
        courses.append(input(""))
        print("Type your grade. ")
        temp=float(input(""))
        while temp<0 or temp>10:
            print("Wrong Input")
            temp=float(input(""))
        grades.append(temp)

    elif(ch=='2'):
        i=0
        for i in range(len(grades)):
            print(courses[i],": " ,grades[i])
    elif(ch=='3'):
        if(len(grades)==0):
            print("ERROR")
        else:
            avrg=sum(grades)/len(grades)
            print(avrg)
    elif(ch=='4'):
        break
    else:
        print("Wrong Input. ")
