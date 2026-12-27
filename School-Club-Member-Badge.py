name = input("Enter your name:")
club = input("Enter your club:")
member_no = 103
points = 9.5
is_active = True
first_3= name[0:3]
last_club = club[-1:]
badge = first_3+last_club+str(member_no)

print ("Name :",name,"Type :",type(name))
print ("Club :",club,"Type :",type(club))
print ("Member No. :",member_no,"Type :",type(member_no))
print ("Member Points :",points,"Type :",type(points))
print ("Active :",is_active,"Type :",type(is_active))
print ("Badge Code :",badge)

print ("==== CLUB BADGE ====")
print ("Member :",name)
print ("Club :",club)
print ("Code :",badge)
print ("Points :",points," | Active :",is_active)