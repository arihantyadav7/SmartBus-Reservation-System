seat=['vacant']*20
#print(seat)
print("----Welcome Bus Reservation System----")

while True:
   user_input=input(''' Select options from below:
                        1.View all seats
                        2.Book a seat
                        3.Cancel a booking
                        4.Exit the system
         ''')
    # for View all seats
   if user_input == "1":
    for i in range(len(seat)):
      print(f'seat no.{i+1}: {seat[i]} ')

   # for seat booking
   elif user_input == "2":
    num_of_seat=int(input("kitni seat book karni hai"))
    while num_of_seat>0:
      seat_num=int(input("seat number batao"))
      if seat[seat_num-1] == 'vacant':
        seat[seat_num-1]="booked"
        print("seat book ho gyi bhai ")
        num_of_seat-=1
      else:
        print("seat already booked ")

   # for seat cancellation
   if user_input =="3":
    num_of_seat=int(input("kitni seat cancelll karni hai"))
    while num_of_seat > 0:
      seat_num=int(input("seat number jise cancell karna hai "))
      if seat[seat_num-1]=='booked':
        seat[seat_num-1]="vacant"
        print("seat cancell ho gyi bappu")
        num_of_seat-=1
      else:
        print("invalid cancellation number ")

    # for exit
   elif user_input =="4":
    print("khatam tata byy byy gya ")
    break
   else:
    print("invalid syntax")
