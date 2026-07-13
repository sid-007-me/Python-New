# x=-4
# y=5
# z=3.14
# # result=round(z,2) #round offs floating no's
# # print(result)
# # result2=abs(x) #gives absolute value
# # print(result2)
# # result3=pow(y,2) #get the output by assigning power to the no
# # print(result3)

# result=max(x,y,z) #tells max values b/w numbers
# print(result)
# result2=min(x,y,z) #tells minimum values b/w numbers
# print(result2)


# import math
# print(math.pi)
# print(math.e)
# print(math.sqrt(9))#tells square root of a number
# print(math.ceil(2.3)) #rounds up a floating point no to the top
# print(math.floor(2.3))# rounds up to below

#Question
#Circumference of circle
import math
# r=float(input("Enter the radius of the circle: "))
# circumference= 2*math.pi*r
# print(f"Circumference of the circle is {round(circumference,2)}")

#question 2
#area of circle
# r=float(input("Enter the radii of the circle:"))
# area = math.pi*pow(r,2)
# print(f"Area of the circle is :{round(area,2)}")

#Question 3
#hypotenus of the triangle
a=float(input("Enter the base of the triangle:"))
b=float(input("Enter the perpendicular of the triangle:"))
hypotenus=math.sqrt(pow(a,2)+pow(b,2))
print(f"Hypotenus of the triangle is {hypotenus}")