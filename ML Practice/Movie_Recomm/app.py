import streamlit as st
import  pickle
import pandas as pd

movies_list = pickle.load(open('indices.pkl','rb'))
movies_list = movies_list['title'].values

st.title('Movie Recommend System')

option = st.selectbox(
    'Search Movie Name', movies_list
)