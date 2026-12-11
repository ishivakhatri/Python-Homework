
# data = open ("junk.txt")
# for line in data:
#     print (line [0:-1])
# data.close()

# infile = open("mean_temprature.txt","r")     error (try again)
# mean_temps =[]
# for line in infile:
#     data=line.split('')
#     mean_temp=float(data[3])
#     mean_temps.append(mean_temp)
#     print(max(mean_temps))
# infile.close()

# with open ("christchurch_sunshine.csv", encoding="utf-8") as file:
#     line=file.readline()
#     while line and line.strip():
#         line=file.readline()
#     file.readline()
#     file.readline()
#     for line in file:
#         if not line.strip():
#             break
#         fields=line.strip().split(",")
#         date= fields[1]
#         print(int(date[4:6]), int(date[6:8]), float(fields[3]))


#write lines example

# with open ("sunshine_output.csv", "w", encoding="utf-8") as output:    #code is error find out the error in chatgpt
#     output.write("month, day, sunshine_hours\n")
#     for line in lines[first_row]:
#         if line.strip()=="":
#             break
#         fields=line.strip().split(",")
#         date=fields[1]
#         month= int(date[4:6])
#         day= int(date[6:8])
#         sunshine=float(fields[3])
#         output.write(f"{month},{day},{sunshine:.3f}\n")




#loops

#  names=["Ana", "Ben", "chen"]     error (try again)
#  for name in names:
     
#      names.append("Mia")
# for name in names:
#     print(f"hi {name}!")