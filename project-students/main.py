from flet import *
import sqlite3

coon = sqlite3.connect("dato.db",check_same_thread=False)
cursor = coon.cursor()
cursor.execute(""" CREATE TABLE IF NOT EXISTS student(
         id INTEGER PRIMARY KEY AUTOINCREMENT,
         stdname Text,
         stdmail Text,
         stdphone Text,
         stdaddress Text,
         stmathmitcal INTEGER,
         starabic INTEGER,
         stfrance INTEGER,
         stenglish INTEGER,
         stdrawing INTEGER,
         stchemistry INTEGER      
        
                         
                 


)""")

coon.commit()

def main(page:Page):

    page.title= "Students"
    page.scroll = 'auto'
    page.window.top= 1
    page.window.left= 960
    page.window.width = 390
    page.window.height = 740
    page.bgcolor= ' white'
    page.theme_mode= ThemeMode.LIGHT
    #############################

    tab_name = 'student'
    query =f'SELECT COUNT(*) FROM {tab_name}'
    cursor.execute(query)
    result = cursor.fetchone()
    row_count= result[0]

    def add(e):
        cursor.execute("INSERT INTO student(stdname,stdmail,stdphone,stdaddress,stmathmitcal,starabic,stfrance,stenglish,stdrawing,stchemistry) VALUES(?,?,?,?,?,?,?,?,?,?)",(tname.value,temil.value,tphone.value,taddress.value,mathmitc.value,arbic.value,france.value,English.value,drow.value,chamistry.value))
        coon.commit()
    
    def show(e):
        page.clean()
        c = coon.cursor()
        c.execute("SELECT * FROM student")
        users = c.fetchall()
        print(users)

        if not users == "":
            key = ['id','stdname','stdmail','stdphone','stdaddress','stmathmitcal','starabic','stfrance','stenglish','stdrawing','stchemistry']
            result = [dict(zip(key,values))for values in users]

            for x in result:

                m = x['stmathmitcal']
                a = x['starabic']
                f = x['stfrance']
                e = x['stenglish']
                d = x['stdrawing']
                c = x['stchemistry']

                res = m+a+f+e+d+c

                if res < 50:
                    t = Text("😭راسب",size=19,color='white')
                else:
                    t = Text("🤩ناجح",size=19,color='white')








                page.add(
                    Card(
                        
                        color= 'black',
                        content= Container(
                            content=Column([
                                ListTile(
                                    leading= Icon(icons.PERSON),
                                    title= Text('Name :'+ x['stdname'],color='black'),
                                    subtitle= Text("student Email :"+x['stdmail'],color= 'amber')


                                ),
                                Row([
                                    
                                    Text('phone :' +x['stdphone'], color='white'),
                                    Text("addrress :"+x['stdaddress'], color='white')
                                ],alignment=MainAxisAlignment.CENTER ),
                                Row([
                                    Text("رياضيات :"+ str(x['stmathmitcal']), color='blue'),
                                    Text("عربي :"+str(x['starabic']),color='blue'),
                                    Text("فرنسية :"+str(x['stfrance']),color='blue'),
                                    
                                ],alignment=MainAxisAlignment.END),


                                Row([

                                    Text("أنجليزية :"+str(x['stenglish']),color='blue'),
                                    Text("الرسم :"+str(x['stdrawing']),color='blue'),
                                    Text("كيمياء :"+str(x['stchemistry']),color='blue')


                                ],alignment=MainAxisAlignment.END),


                                Row([
                                    t
                                    
                                    
                                ],alignment=MainAxisAlignment.CENTER)
                                
                                
                            ])
                        )
                        



                    )

                )

                page.update()
                
                



            

            





 

    ###################
    

    ################################## fildes########################



    tname= TextField(label="اسم الطالب",icon=icons.PERSON,rtl=True,height=38)
    temil=TextField(label="البريد الالكتروني",icon=icons.MAIL,rtl=True,height=38)
    tphone=TextField(label="رقم الهاتف",icon=icons.PHONE,rtl=True,height=38)
    taddress=TextField(label="الموقع او السكن",icon=icons.LOCATION_CITY,rtl=True,height=38)

    ########################################fildes###########################


    ############################### marks#######################################

    marktext = Text("mark Students-درجات الطلاب",text_align="center",weight= "bold")
    mathmitc = TextField(label="رياضيات",width="110",rtl=True,height=38)
    arbic = TextField(label="عربي",width="110",rtl=True,height=38)
    france = TextField(label="فرنسية",width="110",rtl=True,height=38)
    English = TextField(label="انجليزية",width="110",rtl=True,height=38)
    drow = TextField(label="الرسم",width="110",rtl=True,height=38)
    chamistry = TextField(label="كيمياء",width=110,rtl=True,height=38)



    addbuutan = ElevatedButton(
        "أضافة طالب",
        width=170,
        style=ButtonStyle(bgcolor="blue",color="white",padding=15),
        on_click=add


    )

    showbuttun = ElevatedButton(
        " عرض كل الطلاب ",
        width=170,
        style=ButtonStyle(bgcolor="blue",color="white",padding=15),
        on_click=show


    )










    ################################## marks#########################









    page.add(
        Row([
            Image(src="aref.gif",width=280)
            
        ],alignment=MainAxisAlignment.CENTER),

        Row([
            Text("تطبيق الطالب والمعلم في جيبك",size=20,font_family="Arial",color="black")
            
        ],alignment=MainAxisAlignment.CENTER),

        Row([
            Text(" عدد الطلاب المسجلين : ",size=20,font_family="Arial",color="blue"),
            Text(row_count,size=20,font_family="Arial",color="black"),


            
            
            
        ],alignment=MainAxisAlignment.CENTER,rtl=True),

        tname,
        temil,
        tphone,
        taddress,

        Row(
            
            [
                marktext
                
            ], alignment=MainAxisAlignment.CENTER
        ),

        Row(
            
            [
                mathmitc,
                arbic,
                france

                
            ], alignment=MainAxisAlignment.CENTER
        ),
        Row(
            
            [
                English,
                drow,
                chamistry

                
            ], alignment=MainAxisAlignment.CENTER
        ),

        Row(
            
            [
                addbuutan,
                showbuttun
                
            ], alignment=MainAxisAlignment.CENTER, rtl=True
        )
    
    
        



    )



    page.update()



    


app(main)
 


