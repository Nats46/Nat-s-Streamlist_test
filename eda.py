import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
import plotly.express as exp
from PIL import Image


def run():
    # add title 
    st.title('Fifa 2022 Player Rating Prediction')
    # add image
    img = Image.open('ball-2022.png')
    st.image(img,caption='fifa ball 2022')
    # load data
    data = pd.read_csv('https://raw.githubusercontent.com/FTDS-learning-materials/phase-1/refs/heads/v2.3/w1/P1W1D1PM%20-%20Machine%20Learning%20Problem%20Framing.csv')
    st.dataframe(data)
    # plot attacking workrate
    st.write('## Plot Attack Workrate')
    fig = plt.figure(figsize=(10,5))
    sns.countplot(x='AttackingWorkRate', data=data)
    st.pyplot(fig)

    # chart by user option
    st.write('## Histogram berdasarkan opsi user')
    options = st.selectbox('Player Name', ('Age','Overall'),index = 0)
    fig = plt.figure(figsize=(10,5))
    sns.histplot(data[options],bins=20,kde=True)
    st.pyplot(fig)

    # pake plotly
    st.write('## Scatterplot w/ Plotly')
    fig = exp.scatter(data,x='ValueEUR',y='Overall',hover_data=['Name','Age'])
    st.plotly_chart(fig)

if __name__=='__main__':
    run()


def __call__():  # or define a top-level function and pass that
    st.title("EDA")
    run()