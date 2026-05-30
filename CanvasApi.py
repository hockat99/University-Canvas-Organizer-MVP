
import requests

token = "17977~c3eTNFaMHH4fNfeU3Jw3A9BeFZR7xEPDxR6KGMzLYcHhXMJVzX4yLMNVvcT3hHKK"
endPointsDic = {"default": "courses", "getassignments": "courses/{}/assignments"}
coursesDic = {"POO": "72326", "ORG Y GESTION DE EMPRESAS": "72320", "FILOSOFIA": "70053", "COMUNICACIONII": "69910", "CALCULOII": "71539"}
baseUrl = "https://upao.instructure.com/api/v1/{}?access_token={}"


#-------------------FUNCION DE PARA ENVIAR PETICIONES A CANVAS API---------------------#

def requester(url):

        request = requests.get(url)

        #print("---PETICION ENVIADA--")
        #print("dirreccion: " + request.url)
        #print("Status de la peticion: ", request.status_code)

        return request

#--------------------PROCESO PRINCIPAL---------------------#

def getAssignments():

        data = requester(baseUrl.format(endPointsDic.get("default"),token)).json()

        for coursesNames,coursesID in coursesDic.items(): 

                courseAssignments = requester(baseUrl.format(endPointsDic.get("getassignments").format(coursesID),token))
                assignmentsData = courseAssignments.json()

                assignmentsArray = []

                for counter, assignments in enumerate(assignmentsData, start=1):
                                
                        if assignments.get("availability_status", {}).get("status") == "open":

                                assignmentsInfo = coursesNames, assignments.get("availability_status", {}).get("date")
                                assignmentsArray.append(assignmentsInfo)


                        elif assignments.get("availability_status", {}).get("status") == None:

                                continue

                        else:
                                
                                continue

                return assignmentsArray      
