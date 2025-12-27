email=input("enter your email : ")
#minimum 6 character required to make a gmail
#g@g.in
allowed = "abcdefghijklmnopqrstuvwxyz0123456789._@"
if(len(email)>=6):
    if(email[0].isalpha()):
        if('@' in email) and (email.count('@')==1) :
            if(email[-3]=='.') or (email[-4]=='.') :
                if(' ' not in email):
                    if(email.islower()):

                        d=1
                        for i in email:
                            if i not in allowed:
                                d+=1
                                break
                        if d==1:
                            print("valid email")
                        else:
                            print("wrong email 7")


                    else:
                        print('wrong email 6')

                else:
                    print("wrong email 5")

            else:print("wrong email 4")
        else:
            print("wrong email 3")
    else:
        print("wrong email 2")
else:
    print("wrong email 1")

