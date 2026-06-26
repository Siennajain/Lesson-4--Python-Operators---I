amount=int(input("enter amount to withdraw: "))

note1= amount//500
note2 = (amount%500)//200
note3 = ((amount%500)%200)//100
note4 = (((amount%500)%200)%100)//50
note5 = ((((amount%500)%200)%100)%50)//20
note6 = (((((amount%500)%200)%100)%50)%20)//10

print("number of 500 notes are", note1)
print("number of 200 notes are", note2)
print("number of 100 notes are", note3)
print("number of 50 notes are", note4)
print("number of 20 notes are", note5)
print("number of 10 notes are", note6)