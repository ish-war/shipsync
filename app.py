import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.title("🚚 Transport & Services Portal")

# Excel file name
excel_file = "transport_data.xlsx"

# Ensure file exists with sheets
if not os.path.exists(excel_file):
    # Create an empty Excel file with two sheets
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        pd.DataFrame(columns=["Name", "Vehicle No", "Date & Time", "Weight", "From", "To"]).to_excel(writer, sheet_name="Driver", index=False)
        pd.DataFrame(columns=["Name", "Cargo", "Weight", "Date & Time", "Contact"]).to_excel(writer, sheet_name="Service", index=False)

choice = st.selectbox("Choose your role", ["Select", "Driver", "Service"])

if choice == "Driver":
    st.header("Driver Details Form")
    name = st.text_input("Name")
    vehicle_no = st.text_input("Vehicle No")
    date = st.date_input("Date")
    time = st.time_input("Time")
    weight = st.number_input("Weight of Cargo (kg)", min_value=0.0)
    from_loc = st.text_input("From (Starting Point)")
    to_loc = st.text_input("To (Destination)")

    if st.button("Submit"):
        date_time = datetime.combine(date, time)
        new_data = pd.DataFrame([{
            "Name": name,
            "Vehicle No": vehicle_no,
            "Date & Time": date_time,
            "Weight": weight,
            "From": from_loc,
            "To": to_loc
        }])

        # Append data to Driver sheet
        with pd.ExcelWriter(excel_file, engine="openpyxl", mode="a", if_sheet_exists="overlay") as writer:
            existing = pd.read_excel(excel_file, sheet_name="Driver")
            updated = pd.concat([existing, new_data], ignore_index=True)
            updated.to_excel(writer, sheet_name="Driver", index=False)

        st.success(f"Driver {name} details saved successfully!")

elif choice == "Service":
    st.header("Service Request Form")
    name = st.text_input("Name")
    cargo = st.text_input("Cargo Type")
    weight = st.number_input("Weight of Cargo (kg)", min_value=0.0)
    date = st.date_input("Date")
    time = st.time_input("Time")
    contact = st.text_input("Contact Number")

    if st.button("Submit"):
        date_time = datetime.combine(date, time)
        new_data = pd.DataFrame([{
            "Name": name,
            "Cargo": cargo,
            "Weight": weight,
            "Date & Time": date_time,
            "Contact": contact
        }])

        # Append data to Service sheet
        with pd.ExcelWriter(excel_file, engine="openpyxl", mode="a", if_sheet_exists="overlay") as writer:
            existing = pd.read_excel(excel_file, sheet_name="Service")
            updated = pd.concat([existing, new_data], ignore_index=True)
            updated.to_excel(writer, sheet_name="Service", index=False)

        st.success(f"Service request by {name} saved successfully!")
