from datetime import datetime
name=input("Enter your name:")

lists='''
Rice Rs 20/kg
Sugar Rs 30/kg
Salt Rs 20/kg
Oil Rs 80/kg
Paneer Rs 110/kg
Maggie Rs 50/kg
Boost Rs 90/each
Colgate Rs 85/each
'''
print(lists)

Price=0
Pricelist=[]
TotalPrice=0
Finalprice=0
ilist=[]
qlist=[]
Plist=[]

items={'Rice':20,'Sugar':30,'Salt':20,'Oil':80,
'Paneer':110,'Maggie':50,'Boost':90,'Colgate':85}
option=int(input("For list of items press 1"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("If you want to buy press1 or 2 for exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("Enter your items:")
        quantity=int(input("Enter quantity:"))
        if item in items.keys():
            Price=quantity*(items[item])
            Pricelist.append((item,quantity,items,Price))
            TotalPrice+=Price
            ilist.append(item)
            qlist.append(quantity)
            Plist.append(Price)
            gst=(TotalPrice*5)/100
            Finalprice=gst+TotalPrice
        else:
             print("sorry you entered item is not available")
    else:
        print("you entered wrong number")
    inp=input("can i bill the items yes or no:")
    if inp=='yes':
        pass
        if Finalprice!=0:
            print(25*"=","Priya Supermarket",25*"=")
            print(28*" ","Vinukonda")
            print("Name:",name,30*" ","Date:",datetime.now())
            print(75*"-")
            print("sno",8*" ",'items',8*" ",'quantity',3*" ",'Price')
            for i in range(len(Pricelist)):
                print(i, 8*" ", ilist[i], 8*" ", qlist[i], 3*" ", Plist[i])
                print(75*"-")
                print(50*" ",'Totalprice:','Rs',TotalPrice)
                print("gst amount",50*" ",'Rs',gst)
                print(75*"-")
                print(50*" ",'finalprice:','Rs',Finalprice)
                print(75*'-')
                print(50*" ","Thanks for visiting")
                print(75*'-')
            



