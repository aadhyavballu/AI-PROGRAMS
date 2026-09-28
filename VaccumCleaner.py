room_A = input("Enter the status of room A :").upper()
room_B = input("Enter the status of room B :").upper()
position=input("Input the position of the vaccum cleaner : ").upper()
print("Initial state:")
print("room A :",room_A)
print("room B :", room_B)
print("position:",position)
if position=="A":
    if room_A== "DIRTY":
        print("Suck")
        room_A="CLEAN"
    if room_B=="DIRTY":
         print("MOVE RIGHT")
         position = "B"
         print("Suck")
         room_B ="CLEAN"
elif position == "B":
    if room_B=="DIRTY":
            print("Suck")
            room_B="CLEAN"
    if(room_A=="DIRTY"):
             print("MOVE RIGHT")
             position="A"
             print("Suck")
             room_A ="CLEAN"
print("Final state:")
print("room A :",room_A)
print("room B :", room_B)
print("position:",position)
