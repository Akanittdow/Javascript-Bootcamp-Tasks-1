
"""
Compulsory Task 1: OOP Inheritance

Description:
This program demonstrates single inheritance in Python by creating
an OOPCourse subclass that inherits attributes and methods from the
Course parent class.

The Course class contains the course name, contact website, a method
to display contact details, and a method to display the head office
location.

The OOPCourse subclass defines a constructor to initialise the course
description and trainer attributes. It also includes methods to display
the trainer details and course ID.

An object named course_1 is created from the OOPCourse class to
demonstrate the inherited contact_details() method and the subclass
methods.

Author: Akani Touch Makhubele
"""


# Parent class
class Course:
    """A class to represent a course with contact details
      and location information.
      Attributes:
        name (str): The name of the course.
        contact_website (str): The contact website for the course."""
    name = "Fundamentals of Computer Science"
    contact_website = "www.hyperiondev.com"

    def contact_details(self):
        '''Display the contact details of the course.'''
        print("Please contact us by visiting", self.contact_website)

    def location(self):
        """Display the location of the head offices."""
        print("Our head offices are located in Cape Town")


# Subclass
class OOPCourse(Course):
    """A subclass of Course that represents an OOP course with additional attributes and methods."""
    def __init__(self):
        self.description = "OOP Fundamentals"
        self.trainer = "Mr Anon A. Mouse"

    def trainer_details(self):
        """Display the course description and trainer details."""
        print("Course:", self.description)
        print("Trainer:", self.trainer)

    def show_course_id(self):
        """Display the course ID."""
        print("Course ID: #12345")


# Creating an Object
course_1 = OOPCourse()

# CAlling methods
course_1.contact_details()
course_1.trainer_details()
course_1.show_course_id()
