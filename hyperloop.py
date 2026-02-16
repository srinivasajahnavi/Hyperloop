import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os
import requests
import json

# Set page configuration(website title)
st.set_page_config(page_title="Hyperloop", page_icon="🚀", layout="wide")

#css code for image background
page_bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1628498188904-036f5e25e93e?w=900&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8c3RhcnJ5JTIwc2t5fGVufDB8fDB8fHww");
    background-size: cover;
    background-position: center center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
</style>"""
st.markdown(page_bg_img, unsafe_allow_html=True)

#setting title of the website
st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1>🚀 HYPERLOOP COMMAND CENTER</h1>
        <p style='color: white; font-size: 18px; font-weight: 500;'>
            Leap Onto The Loop - Next Generation Transportation
        </p>
    </div>
""", unsafe_allow_html=True)
st.latex("E=mc^2")
st.divider()
#upload data
#file_uploader is used to upload the file and it returns a file object which can be read using pandas
fl=st.sidebar.file_uploader(":file_folder: Upload a file",type=(["csv"]))
#if file is given, st.write is used to display the file name and pandas is used to read the file and store it in a dataframe.
if fl is not None:
    filename=fl.name
    st.write(filename)
    df=pd.read_csv(filename)
#If no file is given, it reads the default file from the given path and stores it in a dataframe
else:
    os.chdir(r"/Users/srinivasasarangapani/Downloads")
    df=pd.read_csv("Hyperloop.csv",lineterminator='\n')

#delta puts the arrow next to metric
#len(df) is used to get the total number of pods

with st.sidebar:
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Pods", len(df), delta=None)
    with col2:
        active_pods = len(df[df['status'] == 'Operational'])
        st.metric("Active", active_pods)
    
    avg_speed = df['speed'].mean()
    avg_battery = df['battery_level'].mean()
    st.metric("Avg Speed", f"{avg_speed:.0f} km/h")
    st.metric("Avg Battery", f"{avg_battery:.0f}%")

st.sidebar.markdown("---")



def pod_tracker():
    col_a, col_b = st.columns([0.5,0.5])
    st.markdown("---")
    st.markdown(":orange[Use the filters to select the vehicle type and sort the data by speed or battery level.]")
    #To select vehicle type
    #df["status"] is used to get the unique values of the "status" column.
    # multiselect is used to create a dropdown menu with those values. The selected values are stored in the variable "Status"
    with col_a:
        Status = st.multiselect("Select Status", df["status"].unique())
    with col_b:
        sort_by = st.selectbox("Sort By", ["speed", "battery_level"])
    #if status is not selected, it creates a copy of the original dataframe and stores it in df2
    if not Status:
        df2=df.copy()
    #If status is selected, it filters the dataframe based on the selected status and stores it in df2
    else:
        df2=df[df["status"].isin(Status)].copy()
        df3=df2.sort_values(by=sort_by,ascending=False)
        st.dataframe(df3,use_container_width=True)




#https://www.fmcsa.dot.gov/safety/driver-safety/cmv-driving-tips-too-fast-conditions
def weather_info():

    st.subheader("Speed recomended :car:")
    st.markdown("---")
    col_a, col_b, col_c= st.columns([0.5,0.5,0.5])
    with col_b:
        car=st.multiselect("Select Vehicle ", df["Vehicle"].unique())
        df4=df[df["Vehicle"].isin(car)].copy()
        st.markdown("---")
    with col_a:
       city = st.text_input("Enter City Name")
       st.markdown("---")
    if car and not city:
        st.warning("Please select a vehicle and enter a city name to get the recommended speed.")
    if not car and city:
        st.warning("Please select a vehicle and enter a city name to get the recommended speed.")
        return
    if city:
        api_key="7be89b0aabb11bbd7a868fe1ca5ebd96"
        base_url="http://api.openweathermap.org/data/2.5/weather?"
        complete_url=base_url+"appid="+api_key+"&q="+city
        response=requests.get(complete_url)
        x=response.json()
        if x["cod"]!="404":
            with col_c:
                st.metric(label="Temperature", value=x["main"]["temp"]-273.15, delta="°C")
            z=x["weather"][0]["main"]
            if z=="Rain":
                speed=df4["speed"]*(0.334)
                with col_b:
                    st.image("https://cdn-icons-png.flaticon.com/512/1163/1163624.png",width=50)    
                    st.write(x["weather"][0]["description"].capitalize(),"in",city)
                with col_a:
                    st.metric(label="Recommended Speed", value=speed, delta="km/h")
            elif z=="Snow":
                speed=df4["speed"]*(0.5)
                with col_b:
                    st.image("https://cdn-icons-png.flaticon.com/512/642/642102.png",width=50)
                    st.write(x["weather"][0]["description"].capitalize(),"in",city)
                with col_a:
                    st.metric(label="Recommended Speed", value=speed, delta="km/h")
            elif z=="Clear":
                speed=df4["speed"]

                with col_b:
                    st.image("https://cdn-icons-png.flaticon.com/512/1163/1163624.png",width=50)
                    st.write("The weather is clear in",city)
                with col_a:
                    st.metric(label="Recommended Speed", value=speed, delta="km/h") 
            elif z=="Clouds":
                speed=df4["speed"]*(0.8)
                with col_b:
                    st.image("https://cdn-icons-png.flaticon.com/512/1163/1163624.png",width=50)
                    st.write(x["weather"][0]["description"].capitalize(),"in",city)
                with col_a:
                    st.metric(label="Recommended Speed", value=speed, delta="km/h")
            elif z=="Fog":
                speed=df4["speed"]*(0.6)
                with col_b:
                    st.image("https://cdn-icons-png.flaticon.com/512/1163/1163624.png",width=50)
                    st.write(x["weather"][0]["description"].capitalize(),"in",city)
                with col_a:
                    st.metric(label="Recommended Speed", value=speed, delta="km/h")
            elif z=="Thunderstorm":
                speed=df4["speed"]*(0.3)
                with col_b:
                    st.image("https://cdn-icons-png.flaticon.com/512/1163/1163624.png",width=50)
                    st.write(x["weather"][0]["description"].capitalize(),"in",city)
                with col_a:
                    st.metric(label="Recommended Speed", value=speed, delta="km/h")

            
        else:
            st.write("City Not Found")
        return x
    


#df5=dataframe for car1 
# df6=dataframe for car2. 
# df7 is the concatenation of df5 and df6 which is used to plot the graph.
def comparision_chart():
    st.subheader("Comparison Chart")
    col_a, col_b = st.columns([0.5,0.5])
    with col_a:
        car1=st.selectbox("Vehicle 1 ", df["Vehicle"].unique())
    with col_b:
        car2=st.selectbox("Vehicle 2 ", df["Vehicle"].unique())
    if(car1==car2):
        st.error("Please select different vehicles for comparison")
    
    st.write("\n")
    st.write("choose what to compare :")
    option=st.selectbox("Select Option",["speed","battery_level"])
    df5=df[df["Vehicle"].isin([car1])].copy()
    df6=df[df["Vehicle"].isin([car2])].copy()
    df7=pd.concat([df5,df6])
    if option=="speed":
        fig=px.bar(df7,x="Vehicle",y="speed",color="Vehicle",barmode="group")
        fig.update_layout(yaxis_title="Speed (km/h)")
        fig.update_layout(bargroupgap=0.025)
        st.plotly_chart(fig,use_container_width=True)
    elif option=="battery_level":
        fig=px.bar(df7,x="Vehicle",y="battery_level",color="Vehicle",barmode="group")
        fig.update_layout(yaxis_title="Battery Level (%)")
        fig.update_layout(bargroupgap=0.025)
        st.plotly_chart(fig,use_container_width=True)   

#response is a JSON array of posts each containing a title and body.
#200 means data is fetched.
#slider used for numver of tips

def energy_tips():

    st.subheader("Energy Saving Tips :bulb:")
    cola, colb = st.columns([0.25,0.5])
    with cola:
        number=st.slider("Number of Tips", min_value=1, max_value=10, value=5)
    #This URL returns a JSON array of the first 10 posts from the JSONPlaceholder database.
    response=requests.get("https://jsonplaceholder.typicode.com/posts")
    if response.status_code==200:
        data=response.json()
        i=1
        for i in range(number):
           st.write(i+1,".",data[i]["title"])
           if response.status_code!=200:
               st.error("Failed to fetch more tips")
               break     

    else:
        st.error("Failed to fetch related articles")

# a button is created
#when pressed, a new fact is displayed
def facts():
    if st.sidebar.button("DID U KNOW ? :bulb:"):
        response=requests.get("https://uselessfacts.jsph.pl/random.json?language=en")
        if response.status_code==200:
            data=response.json()
            st.sidebar.write(data["text"])
        else:
            st.sidebar.error("Failed to fetch a fact")

facts()
    
                          
#creation of tabs at the top
tab1, tab2, tab3, tab4= st.tabs(["Pod Tracker","Weather Information","Comparison Chart","Energy Tips"])

with tab1:
    pod_tracker()

with tab2:
    weather_info()

with tab3:
    comparision_chart()
    
with tab4:
    energy_tips()
    


