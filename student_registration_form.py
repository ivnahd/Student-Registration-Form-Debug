from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.checkbox import CheckBox
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.core.window import Window


class MyApp(App):
    def build(self):
        self.rootpanel = TabbedPanel(do_default_tab = False)
        self.rootpanel.tab_width = Window.width / 2

        registration_tab = TabbedPanelItem(text = 'Registration Form')
        self.form_layout = self.buildformscreen()
        registration_tab.add_widget(self.form_layout)
        self.rootpanel.add_widget(self.form_layout)

        view_tab = TabbedPanelItem(text = 'View Student Information')
        self.view_layout = self.buildviewscreen()
        view_tab.add_widget(self.view_layout)
        self.rootpanel.add_widget(self.view_layout)
        return self.rootpanel
        

    def buildviewscreen(self):
        print("View Screen")
        return('View Screen')
    def buildformscreen(self):
        mainlayout = BoxLayout(orientation = 'vertical', padding = 10)
        
        glayout = GridLayout(cols = 2, spacing = 10, row_force_default = True, row_default_height = 40)
        checklayout = GridLayout(cols = 2, spacing = 7)

        namelabel = Label(text = "Name")
        agelabel = Label(text = "Age")
        genderlabel = Label(text = "Gender")
        gradelabel = Label(text = "Grade")
        addresslabel = Label(text = "Address")

        self.nameinput = TextInput(hint_text = 'Type your name here')
        self.ageinput = TextInput(hint_text = 'Type your age here', input_filter = 'int')
        self.genderinput = Spinner(text = 'Select a gender', values = ['Male', 'Female'])
        self.gradeinput = TextInput(hint_text = 'Type your grade here')
        self.addressinput = TextInput(hint_text = 'Type your address here')

        selectsub = Label(text = "Select Subjects", size_hint_y = None, height = 10)
        
        self.mathcheck = CheckBox()
        mathlabel = Label(text = "Math")
        self.Sciencecheck = CheckBox()
        sciencelabel = Label(text = "Science")
        self.Englishcheck = CheckBox()
        englishlabel = Label(text = "English")
        self.sscheck = CheckBox()
        sslabel = Label(text = "Social Studies")
        
        subbutton = Button(text = 'Submit', size_hint_y = None, height = 50, on_press = self.submit_data)
        self.status_label = Label(text = "", size_hint_y = None, height = 30)

        glayout.add_widget(namelabel)
        glayout.add_widget(self.nameinput)
        glayout.add_widget(agelabel)
        glayout.add_widget(self.ageinput)
        glayout.add_widget(genderlabel)
        glayout.add_widget(self.genderinput)
        glayout.add_widget(gradelabel)
        glayout.add_widget(self.gradeinput)
        glayout.add_widget(addresslabel)
        glayout.add_widget(self.addressinput)

        
        checklayout.add_widget(self.mathcheck)
        checklayout.add_widget(mathlabel)
        checklayout.add_widget(self.Sciencecheck)
        checklayout.add_widget(sciencelabel)
        checklayout.add_widget(self.Englishcheck)
        checklayout.add_widget(englishlabel)
        checklayout.add_widget(self.sscheck)
        checklayout.add_widget(sslabel)
        

        mainlayout.add_widget(glayout)
        mainlayout.add_widget(selectsub)
        mainlayout.add_widget(checklayout)
        mainlayout.add_widget(subbutton)
        mainlayout.add_widget(self.status_label)


        return mainlayout
    def submit_data(self, instance):
        selected_subjects = []

        name = self.nameinput.text.strip()
        age = self.ageinput.text.strip()
        gender = self.genderinput.text
        grade = self.gradeinput.text.strip()
        address = self.addressinput.text.strip()

        if self.mathcheck.active == True:
            selected_subjects.append('Math')
        if self.Sciencecheck.active == True:
            selected_subjects.append('Science')
        if self.Englishcheck.active == True:
            selected_subjects.append('English')
        if self.sscheck.active == True:
            selected_subjects.append('Social Studies')
        
        if not name or not age or gender == 'Select a gender' or not grade or not address or not selected_subjects:
            self.status_label.text = "Please fill in all of the fields." 
        else:



            try:
                with open('students.txt', 'a') as file:
                    line = f'{name}, {age}, {gender}, {grade}, {address}, {", ".join(selected_subjects)}\n'
                    file.write(line)
                self.status_label.text = "Thank you! Your data has been saved."
                self.clear_form()
            except:
                self.status_label.text = "Error retrieving data. Please revise data and try again."
    def clear_form(self):
        self.nameinput.text = ''
        self.ageinput.text = ''
        self.genderinput.text = ''
        self.gradeinput.text = ''
        self.addressinput.text = ''
        
        self.mathcheck.active = False
        self.Sciencecheck.active = False
        self.Englishcheck.active = False
        self.sscheck.active = False
        
if __name__ == '__main__':
    MyApp().run()