# Collecting and Displaying data
from pyscript import display, document

def collecting_data(e):
    print("Name input:", document.getElementById("name"))
    print("Age input:", document.getElementById("age"))
    print("School input:", document.getElementById("school"))

    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    student_name = f"Name: {name}"
    student_age = f"Age:\t{age}"
    student_school = f"School: {school}"
    note = f'{name} is {age} and studies in {school}.'

    message = f'''
{student_name}
{student_age}
{student_school}

{note}
'''

    document.getElementById("Connie").innerText = message
