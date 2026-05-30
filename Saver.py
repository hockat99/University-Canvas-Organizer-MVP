import json
import pathlib
import CanvasApi               

def saveAssingmentData(name,date):

    #-------------SAVEDATEOFAPPOINTMENTS----------------------

    if pathlib.Path("appointments.json").exists():
        
        print("adding to existing data...")

        appointments = fReader()

        with open("appointments.json", "w") as f:

            counter = appointments.get("appointmentsTools").get("counter")+1
            appointments.get("appointmentsData").update({"appointment_"+str(counter) : (name,date)})
            appointments.get("appointmentsTools").update({"counter":counter})

            json.dump(appointments, f)

        print("data saved succesfully!!")

    else: 

        print("creating new data json file...")

        with open("appointments.json", "w") as f:

            appointmentDic = {

                "appointmentsData": { "appointment_0" : (name,date) },
                "appointmentsTools": { "counter": 0 }

            }

            json.dump(appointmentDic,f)


        print("data saved succesfully!!")

def fReader():

    with open("appointments.json", "r") as f:

        appointments = json.load(f)
    
    return appointments