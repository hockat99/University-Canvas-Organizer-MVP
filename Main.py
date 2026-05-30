import datetime
import Saver
import CanvasApi
import calendar



def createNewAppointment():

    name = str(input("type name of the appointment:"))

    while True:

        format = "%Y-%m-%d"

        date = str(input("type date of the appointment:"))
        print()

        try:

            validDate = str(datetime.datetime.strptime(date,format))
            return name,validDate

        except Exception:

            pass


def sinchronizeCanvas():

    assignmentsArray = CanvasApi.getAssignments()

    for assignment in assignmentsArray:

        name, date = assignment

        Saver.saveAssingmentData(name,date)

    print("System: canvas synchronized succesfully!!\n")


def DisplayCalendar():

    calendarObj = calendar.Calendar()
    timeNow = datetime.datetime.now()
    monthMatrix = calendarObj.monthdayscalendar(timeNow.year,timeNow.month)
    appointments = list()

    print(f"{timeNow.strftime("%B"):^27}")
    print(f"{"":-^27}")
    print("Mo ","Tu ","We ","Th ","Fr ","Sa ","Su")
    print(f"{"":-^27}")

    for week in monthMatrix:

        for day in week :

            counter = ""
            
            for counter2,appointmentTuple in enumerate(Saver.fReader().get("appointmentsData").items(), start=0):
                
                appointmentID,appointmentDataTuple = appointmentTuple
                appointmentName, appointmentDate = appointmentDataTuple

                if appointmentDate[0:10] == str(timeNow.year)+"-"+"0"+str(timeNow.month)+"-"+str(day):

                    appointments.append(appointmentDataTuple)

                    counter = counter + "!"

            print(f"{str(day)+counter:^3}", end=" ")        
                    
        print()

    print()
    print("appointments found:")

    for report in appointments:

        print(f"Name: {report[0]},Date: {report[1]}")


while True:

    try:
            print('''
                
        |1|-Enter a new appointment
        |2|-see whats due for the month
        |3|-exit
                
            ''')
            
            opt = str(input("Type the index of the option needed:"))
            print()

            match opt:

                case "1":
                    
                    name, validDate = createNewAppointment()
                    Saver.saveAssingmentData(name,validDate)
                    print("Appointment created succesfully!!!")
                    input("Press enter to continue:")

                case "2":

                    sinchronizeCanvas()
                    DisplayCalendar()
                    input("Press enter to continue:")

                case "3":
                    
                    break  

                case _:    

                    input("Invalid index, try again") 

    except FileNotFoundError:

        input("SystemError: not even a single appointment has been created yet")

    except Exception as e:

        input("SystemError:",e)