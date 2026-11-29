import tkinter
from tkcalendar import Calendar
from assignments import CourseAssignment, assignmentstatus
from tkinter import ttk
from datetime import date

class WidgetWindow:
    def __init__ (self, main, assignment, position):
        self.main = main
        self.position = position
        self.assignment = assignment
        self.window = tkinter.Toplevel(main.window)
        self.window.title("Add Assignment")
        
        #error message
        self.errorrow = tkinter.Label(self.window, text = "", fg = "red")
        self.errorrow.grid(row = 0, column = 0, columnspan= 2)
    
        #course code
        coursecode_label = tkinter.Label(self.window, text = "Course Code")
        coursecode_label.grid(row = 1, column = 0, sticky = "w")
        self.coursecode_entry = tkinter.Entry(self.window)
        self.coursecode_entry.grid (row = 1, column = 1, padx = 5, pady = 2)
        
        #title
        title_label = tkinter.Label(self.window, text = "Title")
        title_label.grid(row = 2, column = 0, sticky = "w")
        self.title_entry = tkinter.Entry(self.window)
        self.title_entry.grid (row = 2, column = 1, padx = 5, pady = 2)
        
        #Due date
        self.duedate_label = tkinter.Label(self.window, text = "Due Date")
        self.duedate_label.grid(row = 3, column = 0, sticky = "w")

        self.duedate_entry = Calendar(self.window, selectmode = "day", date_pattern="y-mm-dd")
        self.duedate_entry.grid(row = 3, column = 1, padx = 5, pady = 5)

        #weight
        weight_label = tkinter.Label(self.window, text = "Weight (%)")
        weight_label.grid(row = 4, column = 0, sticky = "w")
        self.weight_entry = tkinter.Entry(self.window)
        self.weight_entry.grid (row = 4, column = 1, padx = 5, pady = 2)
        
        #statusbox
        statusboxlabel = tkinter.Label(self.window, text = "Status")
        statusboxlabel.grid(row = 5, column= 0, sticky="w")
        self.statusbox = ttk.Combobox(self.window, values = assignmentstatus, state = "readonly")
        self.statusbox.set("Not Started")
        self.statusbox.grid(row = 5, column = 1, padx = 5, pady = 2)
        
        #options
        confirm = tkinter.Button(self.window, text = "Confirm", command = self.save)
        confirm.grid(row = 6, column = 0)
        cancel = tkinter.Button(self.window, text = "Cancel", command = self.window.destroy)
        cancel.grid(row = 6, column = 1)
        
        
        if self.assignment != None:
            self.window.title("Edit Assignment")
            self.coursecode_entry.insert(0, self.assignment.course)
            self.title_entry.insert(0, self.assignment.title)
            self.weight_entry.insert(0, str(self.assignment.weight))
            self.statusbox.set(self.assignment.status)
            self.duedate_entry.selection_set(date.fromisoformat(self.assignment.due))
            self.duedate_entry.see(date.fromisoformat(self.assignment.due))
            
            
        
    def save(self):
        coursecode = self.coursecode_entry.get().upper()
        title = self.title_entry.get()  
        duedate = self.duedate_entry.selection_get().isoformat()
        weight = self.weight_entry.get()
        status = self.statusbox.get()
       
    
        new_assignment = CourseAssignment(coursecode, title, duedate, weight, status)       
        errors = new_assignment.inputcheck()
        if errors:
            message = ""
            for problem in errors:
                message = message + problem + "\n"
            self.errorrow.config(text = message)
        else:
            self.main.form_saved(new_assignment, self.position)
            self.window.destroy()
        
    