
show databases; -- check databases

use school_management; -- here use your database name


create table stud_info(
	GRNO int(7) primary key,
    Student_Name varchar(40),
    Father_Name varchar(40),
    Mother_Name varchar(40),
    Class varchar(4),
    Section varchar(5),
    Contact_no int(15),
    Gender varchar(5),
	DOB date,
    Nationality varchar(50));
    
create table Teachers_info(
	ID int(10),
    Name varchar(40),
    Department varchar(20),
    Age int(3),
    Qualification varchar(100),
    Section varchar(15));

create table Non_Teaching_Staff(
	ID int(10),
    Name varchar(50),
    Department varchar(30),
    Designation varchar(30),
    Age int(3),
    Contact_no numeric,
    Email_id varchar(30),
    Salary numeric);
    
create table Results(
	Grno int(6),
    Name varchar(40),
    English int(5),
    Mathematics int(5),
    Chemistry int(5),
    Physics int(5),
    Informatics_Practices int(5),
    Percentage int(4));
    
    