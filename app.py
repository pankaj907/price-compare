import serpapi
import pandas as pd

import streamlit as st
import matplotlib.pyplot as plt






def compare(med_name):
    params = {
        "engine": "google_shopping",
        "q": "med_name",
        "api_key": "8526e6081faa3d5f476fd07fe20a9315a50d0951477082b0c78a25979921187e",
        "gl":"in"
     }
    search = serpapi.GoogleSearch(params)
    results = search.get_dict()
    shopping_results = results["shopping_results"]
    return shopping_results








col1, col2 = st.columns(2)
col1.image("e_pharmacy.png", width=300)
col2.header("E-PHARMACY PRICE COMPARISON SYSTEMS")

st.sidebar.title("Enter name of medicine:")
med_name=st.sidebar.text_input("Enter name here:")
number =st.sidebar.text_input("Enter number of options here:")

medicine_comp= []
med_price = []
if med_name is not None:
    if st.sidebar.button("Price Compare"):
        shopping_results = compare(med_name)
        lowest_price = float((shopping_results[0].get("price"))[1:])
        print(lowest_price)
        lowest_price_index = 0
        st.sidebar.image(shopping_results[0].get("thumbnail"))
        for i in range(int(number)):
            current_price =float((shopping_results[i].get("price"))[1:])
            medicine_comp.append(shopping_results[i].get("source"))
            med_price.append(float((shopping_results[i].get("price"))[1:]))

            #---------------------------------------
            st.title(f"option{i+1}")
            col1, col2 = st.columns(2)

            col1.write("Company")
            col2.write(shopping_results[i].get("source"))

            col1.write("Title:")
            col2.write(shopping_results[i].get("title"))

            col1.write("Price:")
            col2.write(shopping_results[i].get("price"))

            url=shopping_results[i].get("product_link")
            col1.write("Buy Link:")
            col2.write("[Link](%s)" % url)

            if (current_price < lowest_price):
                lowest_price = current_price
                lowest_price_index = i

        # this is best option
        st.title("Best Option:")

        col1, col2 = st.columns(2)
        col1.write("Company")
        col2.write(shopping_results[lowest_price_index].get("source"))

        col1.write("Title:")
        col2.write(shopping_results[lowest_price_index].get("title"))

        col1.write("Price:")
        col2.write(shopping_results[lowest_price_index].get("price"))

        url = shopping_results[lowest_price_index].get("product_link")
        col1.write("Buy Link:")
        col2.write("[Link](%s)" % url)

        #-----------------
        # graph comparision

        df=pd.DataFrame(med_price,medicine_comp)
        st.title("Chart Comparison:")
        st.bar_chart(df)

        fig,ax=plt.subplots()
        ax.pie(med_price,labels=medicine_comp,shadow=True)
        ax.axis('equal')
        st.pyplot(fig)







