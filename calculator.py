print('1) Triangle\n2) Rectangle\n3) Square\n4) Circle\n5) Quit')
choice=input('Which shape:')
if choice=="1":
    base=float(input("Base:"))
    height=float(input('Height:'))
    area=(height*base)/2
    print('The area is:',area)
elif choice=="2":
    length=float(input('length:'))
    width=float(input('Width:'))
    area=length*width
    print('The area is:',area)
elif choice=="3":
    side=float(input('Side:'))
    area=side**2
    print('The area is:',area)
elif choice=="4":
    radius=float(input('Radius:'))
    area=3.14*radius**2
    print('The area is:',area)
elif choice=="5":
    print('Goodbye!')
else:
    print("Invalid choice!")