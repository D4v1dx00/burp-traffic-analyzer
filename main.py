
file_path=input("Input file path: ").strip()
try:
    with open(file_path, "r", encoding="utf-8") as f:
            data = f.read()
            data=data.split("\n\n")
except FileNotFoundError:
    print("File not found!")
    exit()          
except PermissionError:
    print("Premission denied!")
    exit()              
codes=[]
methods=[]
def requests_methods_paths():
        n=0
        while n<len(requests):
            print(n+1,requests[n].splitlines()[0].split(" ")[0],requests[n].splitlines()[0].split(" ")[1])
            n=n+1
def responses_codes():   
        n=0
        while n<len(responses):
            print(n+1,responses[n].splitlines()[0].split(" ")[1],responses[n].splitlines()[0].split(" ")[2])
            n=n+1
def unique_codes_methods():   
        n=0
        while n<len(responses):
            if responses[n].splitlines()[0].split(" ")[1] not in codes:
                codes.append(responses[n].splitlines()[0].split(" ")[1])
            n=n+1
        n=0
        while n<len(requests):
            if requests[n].splitlines()[0].split(" ")[0] not in methods:
                methods.append(requests[n].splitlines()[0].split(" ")[0])
            n=n+1
                
            
def show_data():
        n=0
        while n<len(data):
            print(data[n],"\n")
            n=n+1
def show_request():
        n=0
        while n<len(requests):
            print(requests[n],"\n")
            n=n+1
def show_responses():
        n=0
        while n<len(responses):
            print(responses[n],"\n")
            n=n+1
def cookies():
    print("Request Cookie:")
    for i,request in enumerate(requests,start=1):
        for part in request.splitlines():
                if part.startswith("Cookie: "):
                    print(i,part)
        print("--------------------------------------")
    print("\n")
    print("Response Set-Cookie:")
    for i,response in enumerate(responses,start=1):
        for part in response.splitlines():
                if part.startswith("Set-Cookie: "):
                    print(i,part)
        print("--------------------------------------")
    print("\n")
requests=[]
responses=[]
others=[]

for i in data:
        i = i.strip()

        if i.startswith(("GET ", "POST ", "PUT ", "PATCH ", "DELETE ")):
            requests.append(i)

        elif i.startswith("HTTP/"):
            responses.append(i)
        else:
            others.append(i) # body or wrong requests - not used yet 
            

while True:
    
    print("1 - Show file \n2 - Show requests \n3 - Show responses \n4 - Show requests' methods and paths  \n5 - Show responses' codes \n6 - Unique codes and methods\n7 - Show cookies\n0 - Exit")
    value=input("Choose option:\n").strip()
    try:
         value=int(value)
    except ValueError:
         print("Wrong option!\n")
         continue
    print("--------------------------------------")
    match value:
        case 1:
            show_data()
        case 2:
            show_request()
        case 3:
            show_responses()
        case 4:
            requests_methods_paths()
            print("\n")
        case 5:
            responses_codes()
            print("\n")
        case 6:
            codes.clear()
            methods.clear()
            unique_codes_methods()
            print ("Unique codes: ")
            for x in codes:
                print (x)
            print ("Unique methods: ")
            for x in methods:
                print(x)
        case 7:
              cookies()
        case 0:
            break
        case _:
            print("Wrong option!")





