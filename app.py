import django, os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mehrad_blog.settings")
django.setup()
from pages.models import *

#region model

a = int(input(
    '0 = exit\n'
    '1 = students manager\n'
    '2 = teachers manager\n'
    '3 = event\n'
    '4 = students in event\n'
    '5 = delete\n'
    '6 = search for students\n'
    '7 = students in too many events\n'
    '8 = edit data\n'
    '9 = listing all\n'
))
if a == 0:
    exit()
elif a == 1:
    b = int(input(
    '1 = create students\n'
    '2 = listing students\n'
    ))
    if b == 1:
       print('creating students')
       print('your full name:')
       full_name = input()
       print('your age:')
       age = int(input())
       print('your nationality:')
       nationality = input()
       print('your nationality code:')
       nationality_code = int(input())
       print('your phone number:')
       phone_number = int(input())
       print('students created')
       Students = Student.objects.create(full_name = full_name, age = age, nationality = nationality,
       nationality_code = nationality_code, phone_number = phone_number,)
    elif b == 2:
       print('listing students')
       print(Student.objects.all())
elif a == 2:
    c = int(input(
        '1 = create teachers\n'
        '2 = listing teachers\n'
    ))
    if c == 1:
       print('creating teachers')
       print('your full_name:')
       teachers_full_name = input()
       print('your age:')
       age = int(input())
       print('your nationality:')
       nationality = input()
       print('your nationality code:')
       nationality_code = int(input())
       print('your phone number:')
       phone_number = int(input())
       print('teachers created')
       Teacher.objects.create(teachers_full_name = teachers_full_name, age = age, nationality = nationality, nationality_code = nationality_code, phone_number = phone_number)
    elif c == 2:
       print('listing teachers')
       print(Teacher.objects.all())
elif a == 3:
    d = int(input(
        '1 = create event\n'
        '2 = listing event\n'
    ))
    if d == 1:
        print('creating event')
        
        print('what is event ??')
        events = input()
        
        print('who is loged in ?? (enter students id)')
        student_id = int(input())
        
        new_event = Event.objects.create(events=events)
        
        student = Student.objects.get(id=student_id)
        new_event.students_login.add(student)
        
        print('event crated and student assigned')
    elif d == 2:
        print('listing event')
        print(Event.objects.all())
elif a == 4:
    print('listing students in event')
    event_id = int(input('enter event id to list students:'))
    event = Event.objects.get(id = event_id)
    students = event.students_login.all()
    print('students in this event')
    for student in students :
        print(student)
elif a == 5:
    e = int(input(
        '1 = delete students\n'
        '2 = delete teachers\n'
        '3 = delete event\n'
    ))
    if e == 1:
        print('deleting students')
        print('enter students id to delete:')
        student_id = int(input())
        student = Student.objects.get(id = student_id)
        student.delete()
        print('student delete successfully')
    elif e == 2:
        print('deleting teachers')
        print('enter teachers id to delete')
        teachers_id = int(input())
        teacher = Teacher.objects.get(id = teachers_id)
        teacher.delete()
    elif e == 3:
        print('deleting event')
        print('enter event id to delete')
        event_id = int(input())
        event = Event.objects.get(id = event_id)
        event.delete()
        print('event delete successfully')
elif a == 6:
    print('searching for students')
    print('students full_name:')
    name = input()
    students = Student.objects.filter(full_name__icontains=name)
    for student in students:
        print(f"ID: {student.id}, Name: {student.full_name}, phone number: {student.phone_number}")
elif a == 7:
    print('listing students in too many event')
    students = Student.objects.all()
    event_threshold = 1
    for student in students:
        event_count = Event.objects.filter(students_login=student).count()
        if event_count > event_threshold:
            print(f"ID: {student.id}, Name: {student.full_name}, Events: {event_count}")
        elif event_count < event_threshold:
            exit()
elif a == 8:
    f = int(input(
        '1 = edit students data\n'
        '2 = edit teachers data\n'
        '3 = edit events\n'
    ))
    if f == 1:
        student_id = int(input('enter student id to edit:'))
        student = Student.objects.get(id=student_id)
        new_name = input('enter new name:')
        new_phone = input('enter new phone number:')
        student.full_name = new_name
        student.phone_number = new_phone
        student.save()
        print('student edit successfullly')
    elif f == 2:
        teachers_id = int(input('enter teacher id to edit:'))
        teacher = Teacher.objects.get(id = teachers_id)
        new_name = input('enter new name:')
        new_phone = input('enter new phone number:')
        teacher.phone_number = new_phone
        teacher.teachers_full_name = new_name
        teacher.save()
        print('event edit successfully')
    elif f == 3:
        event_id = int(input('enter event id to edit:'))
        event = Event.objects.get(id = event_id)
        new_title = input('enter new event name:')
        event.events = new_title
        event.save()
        print('event edit successfully')
elif a == 9:
    print('listing all')
    print(Student.objects.all())
    print(Teacher.objects.all())
    print(Event.objects.all())
#endregion
