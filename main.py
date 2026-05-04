import streamlit as slt
import pandas as pd
import os
slt.header('Student details')

def update_data(name, date, section, city, board):
    data = pd.DataFrame({
        'Name': [name],
        'Section': [section],
        'City': [city],
        'Board': [board],
        'DOB': [date]
    })
    
    file_path = 'student_data.csv'
    file_exists = os.path.isfile(file_path)
    data.to_csv(file_path, mode='a', index=False, header=not file_exists)
    
    return data


name=slt.text_input('Enter your name ',placeholder='Muhammad Talha')
date_of_brith=slt.date_input('Enter your birth date')
section=slt.selectbox('Select your section',['A1','A2','A3','A4'])
city=slt.selectbox('Select your city',['Haroonabad','Lahore','Islamabad','Karachi'])
Board=slt.selectbox('Select your Board',['Bwp','Lahore','Isb','rwp'])
if slt.button('Submit'):
    data=update_data(name,date_of_brith,section,city,Board)
    slt.dataframe(data)
    slt.success('Data save successfully')

if slt.button('Show Data'):
    slt.dataframe(pd.read_csv('student_data.csv'))

      