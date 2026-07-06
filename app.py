# My first streamlit app :)
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("D:\Week2-Data-Analysis-Dashboard\dataset\student_performance_100_records.csv")

#A function to make HomePage
def homepage():
    st.title("HomePage")
    #Welcome message.
    st.write("Welcome to my first app.")
    #Short description about the app
    st.write("This app will show you how data raw data is cleaned and presented in charts.")

#A function for DataSet Preview
def Dataset_preview():
    
    st.header("Dataset preview")
    st.write(df)    
    st.write("This is dataset includes information regarding their study habit,attendance percentage,their mid and final score.")
    num_rows=df.shape[0]
    num_coloumn=df.shape[1]
    st.write(f"The total number of students in this dataset is {num_rows}.The total features are {num_coloumn}.")
    st.write("Before we analyze the data,let's analyze our dataset for any missing value,duplicates,and data types.")


#Cleaning function

def clean_data():
    checking_missing_value = df.isnull().sum().sum()
    duplicate_value=df.duplicated().sum().sum()
    
    st.write(f"In this dataset there were {checking_missing_value} missing values and {duplicate_value} duplicated values.")
    clean_df = df.copy()
    clean_df[clean_df.select_dtypes(include="object").columns] = clean_df.select_dtypes(include="object").fillna("Unknown")
    clean_df = clean_df.drop_duplicates()
    st.write("We have cleaned the data now lets inspect their data types and convert any incorrect ones.")
    return clean_df

homepage()
Dataset_preview()
clean_df = clean_data()

def Dataset_summary(clean_df):
    #A section for DataSet summary
    st.header("DataSet Summary")
    data_info = df.dtypes
  
    st.write(data_info)

    st.write("Now that we have done all the cleaning,let's see the data statistics.")
    st.write("The table below summarizes the numerical features of the dataset.")
    summary = clean_df.describe()
    st.write(summary)
    st.write("Now let's jump into how data is analysed")
    


#Coding filtering options
def filtering():


    selected_option = st.selectbox(

    "Gender",
    ["Male","Female"]    )
    filtered_df = df[df["Gender"] == selected_option]



    
    
    age = st.slider(

        "Age",
        16,
        18 
    
    )

    filtered_df = filtered_df[filtered_df["Age"] == age]


    filtered_df = filtered_df[filtered_df["Age"]== age]
    Pass_Fail = st.selectbox(
       "Pass_Fail",
       ["Pass","Fail"]
   )
    filtered_df = filtered_df[filtered_df["Pass_Fail"]==Pass_Fail]
    return filtered_df

    

Dataset_summary(clean_df)
filtered_df=filtering()
st.write(filtered_df)


#Statistical Data

def statistical_data(clean_data):
    choice = st.selectbox(
        "Choose a statistic",
        ["Mean","Median","Mode","Maximum_value","Minimum_value","summary"]
    )
    if choice == "Mean":

        st.write(round(clean_data[["Study_Hours_Per_Week","Attendance_Percentage","Mid_Term_Score","Sleep_Hours","Final_Exam_Score"]].mean(),2))
    elif choice == "Median":
        st.write(clean_data[["Study_Hours_Per_Week","Attendance_Percentage","Mid_Term_Score","Sleep_Hours","Final_Exam_Score"]].median())
    elif choice == "Mode":
        st.write(clean_data.mode().iloc[0])
    elif choice == "Maximum_value":
        st.write(clean_data.max())
    elif choice =="Minimum_value":
        st.write(clean_data.min())
    elif choice == "summary":
        st.write(clean_data.describe())

#A function which makes all charts

def data_visualisation(clean_data):

    choice= st.selectbox(
        "Charts",
        ["Line","Bar","Pie","Histogram","Heatmap","Box"]
    )
    #Line chart
    
    if choice == "Line":
        
        fig, ax = plt.subplots()
        ax.set_title("Average final Exam Score by Age")
        st.write("This line chart represents student's age and their average exam score.")
        round(clean_data.groupby("Age")["Final_Exam_Score"].mean(),0).plot(kind="line",ax = ax)
        st.pyplot(fig)

    #Bar chart
    
    elif choice == "Bar":

        
        
        st.write("This bar chart tells how many hours students studied in order to pass.")
        
        fig, ax = plt.subplots()
        ax.set_title("Comparission of students who have passed in relation to number of hours studied.")
        clean_df.groupby("Pass_Fail")["Study_Hours_Per_Week"].mean().plot(kind = "bar",ax=ax)
        st.pyplot(fig)


    #Pie chart
    elif choice =="Pie":
       
        st.write("This chart tells us about about which gender scored the highest percentage of marks in final exams.")
        fig, ax = plt.subplots()
        ax.set_title("Percentage of highest percentage of marks by gender.")
        round(clean_data.groupby("Gender")["Final_Exam_Score"].mean(),2).plot(kind ="pie",autopct ="%1.1f%%",ax=ax)
        st.pyplot(fig)
    #Histogam chart
    elif choice =="Histogram":
        
        fig, ax =plt.subplots()
        ax.set_title("Distribution of student's final exam score")
        st.write("This histogram shows the distribution of students' final exam scores")
        sns.histplot(clean_data["Final_Exam_Score"],kde=True,ax = ax  )
        st.pyplot(fig)

    #Heatmap chart
    elif choice == "Heatmap":
       
        st.write("This chart shows the correlation between all numerical variables in the dataset.")
        fig, ax =plt.subplots()
        ax.set_title("Correlation of all numerical variable")
        sns.heatmap(clean_data.corr(numeric_only=True),annot=True,cmap="coolwarm",ax = ax)
        st.pyplot(fig)
        

    #Box chart
    elif choice == "Box":
        
        fig, ax =plt.subplots()
        ax.set_title("Maximum and minimum attendance rate")
        st.write("This last chart tell us about the maximum and minimum attendance rate.")
        clean_data["Attendance_Percentage"].plot(kind="box",ax=ax)
        st.pyplot(fig)

data_visualisation(clean_df)

# Function for Keu Insight Section

def key_insights(clean_df):
    average_final_score = round(clean_df["Final_Exam_Score"].mean(),2)
    average_attendance_percentage = round(clean_df["Attendance_Percentage"].mean(),2)
    average_mid_term_score = round(clean_df["Previous_Score"].mean(),2)
    average_sleep_hours = round(clean_df["Sleep_Hours"].mean(),2)
    st.write(f"The average final exam score is {average_final_score}.")
    st.write(f"The average attendance percentage is {average_attendance_percentage}. ")
    #st.write(f"The average mid term score is {average_mid_term_score}.")
    st.write(f"The average sleep hour is {average_sleep_hours} hours.")

key_insights(clean_df)


