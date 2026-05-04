import streamlit as slt # for GUI
import pandas as pd # Data operations
import os # for file locations

class student_app:
    def __init__(self):
        self.name=None
        self.section=None
        self.date_of_birth=None
        self.city=None
        self.board=None
        self.data=None
        self.file_path = 'student_data.csv' 

    def info(self):
        self.name=slt.text_input('Enter your name ',placeholder='Muhammad Talha') # get student name
        self.date_of_birth=slt.date_input('Enter your birth date') # get student date of birth
        self.secton=slt.selectbox('Select your section',['A1','A2','A3','A4']) # get student section
        self.city=slt.selectbox('Select your city',['Haroonabad','Lahore','Islamabad','Karachi']) # get student city
        self.board=slt.selectbox('Select your Board',['Bwp','Lahore','Isb','rwp']) # get student exam board
        if slt.button('Submit'): # submit button to save data
            self.data=self.update_data() # calling update_function
            slt.dataframe(self.data) # show dataframe reutrn from update_function
            slt.success('Data save successfully') # show success if save successfully

    def update_data(self):
        self.data = pd.DataFrame({
           'Name': [self.name],
           'Section': [self.section],
           'City': [self.city],
           'Board': [self.board],
           'DOB': [self.date_of_birth]
        })
    
        file_exists = os.path.isfile(self.file_path) # checking file exist or not
        self.data.to_csv(self.file_path, mode='a', index=False, header=not file_exists)  # update csv file if exist
        return self.data # return new data
    def show_info(self):
        if slt.button('Show Data'): # show data button
            slt.dataframe(pd.read_csv('student_data.csv'))

    def main(self):
        self.info()
        self.show_info()

if __name__ == '__main__':
    app=student_app()
    app.main()