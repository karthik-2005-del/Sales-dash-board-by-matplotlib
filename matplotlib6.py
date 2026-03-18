import matplotlib.pyplot as plt
Months=['Jan','Feb','Mar','Apr','May','Jun']
Sales_A=[200,250,300,280,350,400]
Sales_B=[180,220,260,300,330,370]
plt.figure(figsize=(12,8))
plt.subplot(2,2,1)
plt.plot(Months,Sales_A,marker='o',label='product of A',linestyle='dotted',color="Black")
plt.plot(Months,Sales_B,marker='s',label='product of B',linestyle='dashed',color='Pink')
plt.title("Monthly sales of products A and B")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.legend()

Ad_Spend=[10,20,30,400,50,60]
Sales_Scatter=[100,150,200,260,300,360]
plt.subplot(2,2,2)
plt.scatter(Ad_Spend,Sales_Scatter,marker='o',label='Sales_Scatter',linestyle='dashed',color='g')
plt.xlabel("Ad_Spend")
plt.ylabel("Sales_Scatter")
plt.grid(True)
plt.legend()

Categories=['Electronics','Clothing','Food','Furniture']
Revenue=[500,300,400,350]
plt.subplot(2,2,3)
plt.bar(Categories,Revenue,color='y',label='Categories & Revenue')
plt.xlabel("Categories")
plt.ylabel("Revenue")
plt.grid(True)

Regions=['North','South','East','West']
Region_Sales=[30,25,20,25]
plt.subplot(2,2,4)
plt.pie(Region_Sales,labels=Regions,autopct='%1.1f%%',startangle=140)
plt.title("Sales Distribution by Region")
plt.axis('equal')
plt.tight_layout()
plt.show()