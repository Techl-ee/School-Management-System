import mysql.connector as sql

from tabulate import tabulate


con=sql.connect(host='localhost',user='root',password='bismillah',database='School_Management')
csr=con.cursor()
#Checking Connection
if con.is_connected():
    print('MySQL Connected to Python')
#Inserting Records in stud_info
def ast():
    nos=int(input('Enter the number of data to be entered:'))
    for x in range(nos):
        print('Enter Students data')
        Grno=int(input('Grno:'))
        sname=input('Student Name:').upper()
        fname=input('Father Name:').upper()
        mname=input('Mother Name:').upper()
        clas=input('Class:').upper()
        sec=input('Section:').upper()
        c_no=input('Contact number:')
        Gender=input('Gender:').upper()
        DOB=input('Date of birth(YYYY-MM-DD):')
        Nationality=input('Nationality:').upper()
        sql="insert into stud_info values({},'{}','{}','{}','{}','{}',{},'{}','{}','{}');".format(
            Grno,sname,fname,mname,clas,sec,c_no,Gender,DOB,Nationality)
        csr.execute(sql)
        con.commit()
        print()
        print('\tData has been entered')
        
        
    main_menu()
   

#Removing Records in stud_info
def rst():
    sql="Select * from stud_info;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
    
    print(tabulate(rec, headers=['GRNO','Student_Name','Fathers_Name','Mother_Name','Class'
                                     ,'Section','Contact_NO','Gender','DOB','Nationality'],
                       tablefmt='double_outline'))
    csr.close()
    nos=int(input('Enter the number of data to be deleted:'))
    for x in range(nos):
        Grno=int(input('Grno:'))
        sql="delete from stud_info where grno={}".format(Grno)
        csr=con.cursor()
        csr.execute(sql)
        con.commit()
        print()

        print('\tData has been deleted')
    sql="Select * from stud_info;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
    
    print(tabulate(rec, headers=['GRNO','Student_Name','Fathers_Name','Mother_Name','Class'
                                     ,'Section','Contact_NO','Gender','DOB','Nationality'],
                       tablefmt='double_outline'))
    csr.close()

       
        
    main_menu()
#Displaying all records in stud_info
def dst():
    sql="Select * from stud_info;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
    for i in rec:
        print(tabulate(rec, headers=['GRNO','Student_Name','Fathers_Name','Mother_Name','Class'
                                     ,'Section','Contact_NO','Gender','DOB','Nationality'],
                       tablefmt='double_outline'))
        main_menu()



#Modifying data in stud_info
def ustd():
    nos=int(input('Enter the number of data to be updated:'))
    for x in range(nos):
        grno=int(input('Enter Grno whose details is to be changed:'))
        bef_chng=input('What is to be changed:')
        chng=input('Correct:').upper()
        sql="update stud_info set {}='{}' where grno={};".format(bef_chng,chng,grno)
        csr.execute(sql)
        con.commit()
        print('Data has been modified')
        sql="select * from stud_info where grno={};".format(grno)
        csr.execute(sql)
        rec=csr.fetchall()
        for i in rec:
            print(tabulate(rec, headers=['GRNO','Student_Name','Fathers_Name','Mother_Name','Class'
                                     ,'Section','Contact_NO','Gender','DOB','Nationality'],
                       tablefmt='double_outline'))
    main_menu()
        
#Inserting records in Teachers_info
def at():
    nos=int(input('Enter the number of details to be entered:'))
    for x in range(nos):
        print("Enter Teacher's data")
        ID=int(input('ID:'))
        name=input("Teacher's Name:").upper()
        dept=input('Department:').upper()
        age=int(input('Age:'))
        Qual=input('Qualification:').upper()
        Sec=input('Section:').upper()
        sql="insert into Teachers_info values({},'{}','{}',{},'{}','{}')".format(ID,name,dept,age,Qual,Sec)
        csr.execute(sql)
        con.commit()
        
        print('\nData has been entered')
        
    main_menu()
#Removing records from Teachers_info
def rt():
    sql="Select * from Teachers_info;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
   
    print(tabulate(rec, headers=['ID','Name','Department','Age','Qualification','Section'],
                       tablefmt='double_outline'))
    csr.close()
    nos=int(input('Enter the number of details to be removed:'))
    for x in range(nos):
        ID=int(input('ID:'))
        name=input('Name:')
        sql="delete from teachers_info where ID={} and name='{}'".format(ID,name)
        csr=con.cursor()
        csr.execute(sql)
        con.commit()

        print('Details have been deleted')
      
       
    main_menu()




#Display all records in Teachers_info
def dt():
    sql="Select * from Teachers_info;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
    for z in rec:
        print(tabulate(rec, headers=['ID','Name','Department','Age','Qualification','Section'],
                       tablefmt='double_outline'))
        csr.close()
        main_menu()

#Modifying Data in teachers_info
def ut():
    nos=int(input('Enter the number of data to be modified:'))
    for x in range(nos):
        chng=input('What is to be changed:')
        corr=input('Correct:').upper()
        ID=int(input('Enter the ID whose data is to be modified:'))
        sql="update teachers_info set {}='{}' where id={};".format(chng,corr,ID)
        csr.execute(sql)
        con.commit()
        sql="select * from teachers_info where id='{}';".format(ID)
        csr.execute(sql)
        rec=csr.fetchall()
        print('Data has been modified')
        for i in rec:
            print(tabulate(rec, headers=['ID','Name','Department','Age','Qualification','Section'],
                       tablefmt='double_outline'))
        
    main_menu()
    

#Adding data in non_teaching_info
def ants():
    nos=int(input('Enter the number of details to be entered:'))
    for x in range(nos):
            ID=int(input('ID:'))
            name=input('Name:').upper()
            dept=input('Department:').upper()
            desg=input('Designation:').upper()
            c_no=input('Contact Number:')
            e_id=input('Email id:')
            sal=int(input('Salary:'))
            sql="insert into non_teaching_staff values({},'{}','{}','{}',{},'{}',{})".format(
                ID,name,dept,desg,c_no,e_id,sal)
            csr.execute(sql)
            con.commit()
            print()
            print('Data has been entered')
            
    main_menu()
#Removing data in non_teaching_info
def rnts():
    sql="Select * from non_teaching_staff;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
    
    print(tabulate(rec, headers=['ID','NAME','Department','Designation','contact_no'
                                     ,'email_id','Salary'],
                       tablefmt='double_outline'))
    csr.close()
    nos=int(input('Enter the number of details to be deleted:'))
    for x in range(nos):
        ID=int(input('Enter ID whose details are to deleted:'))
        sql="delete from non_teaching_staff where ID={}".format(ID)
        csr=con.cursor()
        csr.execute(sql)
        con.commit()
        print()
        print('Successfully deleted')
    sql="Select * from non_teaching_staff;"
    csr=con.cursor()
    csr.execute(sql)
    rec=csr.fetchall()
    
    print(tabulate(rec, headers=['ID','NAME','Department','Designation','contact_no'
                                     ,'email_id','Salary'],
                       tablefmt='double_outline'))
    csr.close()
    main_menu()        
#Displaying all data in non_teaching_info
def dnts():
    sql="Select * from non_teaching_staff;"
    csr.execute(sql)
    rec=csr.fetchall()
    for x in rec:
        print(tabulate(rec,headers=['ID','Name','Department','Designation','Contact number','Email Id','Salary'],tablefmt='double_outline'))
        
        main_menu()
#Modifying data in non_teaching_info
def unts():
    nos=int(input('Enter the number of data to be modified:'))
    for x in range(nos):
        
        chng=input('Enter what is to be changed:')
        corr=input('Correct Data:')
        ID=int(input('Enter the ID whose data is to be modified:'))
        sql="Update Non_Teaching_Staff set {}='{}' where Id={}".format(chng,corr,ID)
        csr.execute(sql)
        con.commit()
        sql="Select * from non_teaching_staff where id={}".format(ID)
        csr.execute(sql)
        rec=csr.fetchall()
        for i in rec:
            print(tabulate(rec, headers=['ID','Name','Department','Designation','Contact number','Email Id','Salary'],
                           tablefmt='double_outline'))
            
        print('Data has been modified')



    main_menu()
#Adding data in results       
def ar():
    
    nos=int(input('Enter the number of details to be entered:'))
    for x in range(nos):
        Grno=int(input('Enter students Grno:'))
        #name=input('Enter Students Name:').upper()
        eng=int(input('Enter English Marks:'))
        math=int(input('Enter Mathematics Marks:'))
        chem=int(input('Enter Chemistry Marks:'))
        phy=int(input('Enter Physics Marks:'))
        ip=int(input('Enter Informatics Practices Marks:'))
        total=eng+math+chem+phy+ip
        Percen=(total/500)*100
        sql="""update results set english={},mathematics={},chemistry={},physics={},informatics_practices={}
        ,percentage={} where grno={};""".format(
            eng,math,chem,phy,ip,Percen,Grno)
        csr=con.cursor()
        csr.execute(sql)
        con.commit()
        print()
        print('\tRecords added')
        
    main_menu()
#Checking data in results 
def cr():
    grno=int(input('Enter the grno:'))
    sql="select * from results where grno={}".format(grno)
    csr.execute(sql)
    rec=csr.fetchall()
    for x in rec:
        print(tabulate(rec,headers=['Grno','Name','English','Mathematics','Chemistry','Physics','Informatics Practices','Percentage'],
                       tablefmt='double_outline'))
        main_menu()
#Modifying data in results 
def ur():
   
    nos=int(input('Enter the number of data to be modified:'))
    for x in range(nos):
        chng=input('what is to be changed:')
        corr=input('correct data:').upper()
        GRNO=int(input('Enter the GRNO whose data is to be modified:'))
        
        sql="update results set {}='{}' where GRNO={}".format(chng,corr,GRNO)
        csr.execute(sql)
        sql="update results set Percentage=(English+Mathematics+Chemistry+Physics+Informatics_Practices)/500*100 where GRNO={}".format(GRNO)
        csr.execute(sql)
        con.commit()
        sql="Select * from results where grno={}".format(GRNO)
        csr.execute(sql)
        rec=csr.fetchall()
        for i in rec:
            print(tabulate(rec, headers=['Grno','Name','English','Mathematics','Chemistry','Physics','Informatics Practices','Percentage'],
                           tablefmt='double_outline'))

        
        print('Data has been modified')
    main_menu()
    
        





#Exit
def e():
    exit()


def main_menu():
    print(''' Project By Ebad,Saad,Abdu XII B 6
\t
██╗███╗░░██╗████████╗███████╗██████╗░███╗░░██╗░█████╗░████████╗██╗░█████╗░███╗░░██╗░█████╗░██╗░░░░░
██║████╗░██║╚══██╔══╝██╔════╝██╔══██╗████╗░██║██╔══██╗╚══██╔══╝██║██╔══██╗████╗░██║██╔══██╗██║░░░░░
██║██╔██╗██║░░░██║░░░█████╗░░██████╔╝██╔██╗██║███████║░░░██║░░░██║██║░░██║██╔██╗██║███████║██║░░░░░
██║██║╚████║░░░██║░░░██╔══╝░░██╔══██╗██║╚████║██╔══██║░░░██║░░░██║██║░░██║██║╚████║██╔══██║██║░░░░░
██║██║░╚███║░░░██║░░░███████╗██║░░██║██║░╚███║██║░░██║░░░██║░░░██║╚█████╔╝██║░╚███║██║░░██║███████╗
╚═╝╚═╝░░╚══╝░░░╚═╝░░░╚══════╝╚═╝░░╚═╝╚═╝░░╚══╝╚═╝░░╚═╝░░░╚═╝░░░╚═╝░╚════╝░╚═╝░░╚══╝╚═╝░░╚═╝╚══════╝

░██████╗░█████╗░██╗░░██╗░█████╗░░█████╗░██╗░░░░░  ░░░░░██╗███████╗██████╗░██████╗░░█████╗░██╗░░██╗
██╔════╝██╔══██╗██║░░██║██╔══██╗██╔══██╗██║░░░░░  ░░░░░██║██╔════╝██╔══██╗██╔══██╗██╔══██╗██║░░██║
╚█████╗░██║░░╚═╝███████║██║░░██║██║░░██║██║░░░░░  ░░░░░██║█████╗░░██║░░██║██║░░██║███████║███████║
░╚═══██╗██║░░██╗██╔══██║██║░░██║██║░░██║██║░░░░░  ██╗░░██║██╔══╝░░██║░░██║██║░░██║██╔══██║██╔══██║
██████╔╝╚█████╔╝██║░░██║╚█████╔╝╚█████╔╝███████╗  ╚█████╔╝███████╗██████╔╝██████╔╝██║░░██║██║░░██║
╚═════╝░░╚════╝░╚═╝░░╚═╝░╚════╝░░╚════╝░╚══════╝  ░╚════╝░╚══════╝╚═════╝░╚═════╝░╚═╝░░╚═╝╚═╝░░╚═╝

     

1.Student details       
2.Teachers Details
3.Non-Teaching staff details
4.Result details
5.Exit        ''')
    
    choice=int(input('Enter the choice(1-5):'))
    if choice==1:
        menust()
    elif choice==2:
        menut()
    elif choice==3:
        menunts()
    elif choice==4:
        menur()
    elif choice==5:
        e() 
    else:
        print('Invalid choice')
        main_menu()
def menust():
        print('''
\t(A)Add New student's data
\t(B)Display all students data
\t(C)Delete student data
\t(D)Update student data
\t(E)Back to main menu
''')
        ask=input('Enter The choice(A/B/C/D/E):').upper()
        if ask=='A':
            ast()
        elif ask=='B':
            dst()
        elif ask=='C':
            rst()
        elif ask=='D':
            ustd()
        elif ask=='E':
            main_menu()
        else:
            print('Invalid choice')
            menust()


def menut():
    print('''
\t(A)Add new Teacher's data
\t(B)Display all Teacher's data
\t(C)Delete Teachers data
\t(D)Update Teacher's data
\t(E)Back to main menu
''')
    ask=input('Enter The choice(A/B/C/D/E):').upper()
    if ask=='A':
        at()
    elif ask=='B':
        dt()
    elif ask=='C':
        rt()
    elif ask=='D':
        ut()
    elif ask=='E':
        main_menu()
    else:
        print('Invalid Option')
        menut()
def menunts():
    print('''
\t(A)Add new Non-Teaching staff data
\t(B)Display all Non-Teaching staff data
\t(C)Delete Non-Teaching staff data
\t(D)Update Non-Teaching staff data
\t(E)Back to main menu''')
    ask=input('Enter The choice(A/B/C/D/E):').upper()
    if ask=='A':
        ants()
    elif ask=='B':
        dnts()
    elif ask=='C':
        rnts()
    elif ask=='D':
        unts()
    elif ask=='E':
        main_menu()
    else:
        print('Invalid Option')
        menunts()


def menur():
    print('''
\t(A)Add Result Records
\t(B)Search Result Records
\t(C)Update Result
\t(D)Back to main menu
''')
    ask=input('Enter The choice(A/B/C/D):').upper()
    if ask=='A':
        sql="insert ignore into results(grno,student_name) select grno,student_name from stud_info;"
        csr=con.cursor()
        csr.execute(sql)
        sql2="select * from results;"
        csr.execute(sql2)
        rec=csr.fetchall()

        print(tabulate(rec,headers=['Grno','Student_Name','English','Mathematics','Chemistry','Physics',
                                    'Informatics_Practices','Percentage'],
                       tablefmt='double_outline'))
        ar()
    elif ask=='B':
        cr()
    elif ask=='C':
        ur()
    elif ask=='D':
        main_menu()
    else:
        print('Invalid Option')
        menust()

#def login():
    #u=input('Enter the username:')
   #p=input('Enter the password:')

   
                






users=['admin1','1234']
        
def pswd():
    psw=input('Enter the password:')
    if psw=='project':
        main_menu()
    else:
        print('''Incorrect Password

Try Again''')
        pswd( )
pswd()
                
