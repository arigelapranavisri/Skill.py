import streamlite as st
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://in.images.search.yahoo.com/search/images;_ylt=AwrPqE.v1cRpUQIA.dK7HAx.;_ylu=Y29sbwNzZzMEcG9zAzEEdnRpZAMEc2VjA3BpdnM-?p=beauty+parlour+app+based+photo&fr2=piv-web&type=E210IN714G0&fr=mcafee#id=119&iurl=https%3A%2F%2Fimg.freepik.com%2Fpremium-photo%2Finterior-designer-beauty-parlour_1268068-3104.jpg&action=click");
        background-size: cover;
        background-position: center;
        background-color: lavender;
        color: white;
        font-family: 'Beauty Parlour', sans-serif;
        text-align: center;
    }
    """,
    unsafe_allow_html=True,
)
st.title("beauty parlor🎉")
st.header("Welcome to our beauty parlor!💇‍♀️💅")
st.write("We offer a wide range of beauty services to help you look and feel your best.💖")
st.subheader("Our Services:")
services = ["Haircut✂️", "Manicure💅", "Pedicure🦶", "Facial Treatment🌸", "Massage Therapy💆‍♀️",]
for service in services:
 st.write(f"- {service}")
st.subheader("Book an Appointment:")
name = st.text_input("Enter your name")
service_choice = st.selectbox("Select a service", services)
if st.button("Book Now"):
    price = services[service_choice]
    customers.append({"name": name or "<unknown>","phone": phone or "not provided","service": service_choice,"price": price,})
    st.success(f"Thank you, {name}! Your appointment for {service_choice} has been booked. We look forward to seeing you!😊")
    if st.button("View Saved Customers"):
    view_customers()