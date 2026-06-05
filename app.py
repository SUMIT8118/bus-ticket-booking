import streamlit as st

st.set_page_config(
    page_title="Bus Ticket Booking",
    page_icon="🚌"
)

st.title("🚌 BUS TICKET BOOKING SYSTEM")

name = st.text_input("Traveler Name")

contact = st.text_input("Contact Number")

address = st.text_area("Address")

from_location = st.text_input("From Location")

to_location = st.text_input("To Location")

price = st.text_input("Ticket Price")

seat = st.text_input("Seat Number")

if st.button("BOOK TICKET"):

    st.success("✅ Ticket Booked Successfully!")

    st.subheader("Ticket Details")

    st.write("👤 Name:", name)
    st.write("📞 Contact:", contact)
    st.write("📍 From:", from_location)
    st.write("🏁 To:", to_location)
    st.write("💺 Seat:", seat)
    st.write("💰 Price:", price)
