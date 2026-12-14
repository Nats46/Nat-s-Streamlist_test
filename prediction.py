import streamlit as st
import pandas as pd
import numpy as np
import pickle
import json

# Load all files

with open('model_lin_reg.pkl', 'rb') as file_1:
  model_lin_reg = pickle.load(file_1)

with open('model_scaler.pkl', 'rb') as file_2:
  model_scaler = pickle.load(file_2)

with open('model_encoder.pkl','rb') as file_3:
  model_encoder = pickle.load(file_3)

with open('list_num_cols.txt', 'r') as file_4:
  list_num_cols = json.load(file_4)

with open('list_cat_cols.txt', 'r') as file_5:
  list_cat_cols = json.load(file_5)


def run_pred():
    with st.form('Form Fifa 2022'):
       name = st.text_input('Input Name',' ')
       age = st.slider("Age", 16,99)
       height = st.slider("Height", 100,300)
       weight = st.slider("Weight", 0,300)
       ValueEur = st.number_input('Input Price',min_value=0,value=200000)
       AttackingWorkrate = st.selectbox('Attacking WorkRate',('Low','Medium','High'))
       DefensiveWorkRate = st.selectbox('Defensive WorkRate',('Low','Medium','High'))
       PaceTotal = st.slider("Pace:", 0,100)
       ShootingTotal = st.slider("Shoot:", 0,100)
       PassingTotal = st.slider("Pass:", 0,100)
       DribblingTotal = st.slider("Dribble:", 0,100)
       DefendingTotal = st.slider("Def:", 0,100)
       PhysicalityTotal = st.slider("Physic:", 0,100)
       Overall = st.slider("Overall:", 0,100)
       submit=st.form_submit_button('Predict')
    data_inf = {
        'Name': name,
        'Age': age,
        'Height': height,
        'Weight': weight,
        'Price': ValueEur,
        'AttackingWorkRate': AttackingWorkrate,
        'DefensiveWorkRate': DefensiveWorkRate,
        'PaceTotal': PaceTotal,
        'ShootingTotal': ShootingTotal,
        'PassingTotal': PassingTotal,
        'DribblingTotal': DribblingTotal,
        'DefendingTotal': DefendingTotal,
        'PhysicalityTotal':PhysicalityTotal,
        'Overall':Overall,
    }

    data_inf = pd.DataFrame([data_inf])
    st.dataframe(data_inf)

    if submit:
       # Split between numerical columns and categorical columns
        data_inf_num = data_inf[list_num_cols]
        data_inf_cat = data_inf[list_cat_cols]

        # Feature Scaling and Feature Encoding

        ## Feature Scaling
        data_inf_num_scaled = model_scaler.transform(data_inf_num)

        ## Feature Encoding
        data_inf_cat_encoded = model_encoder.transform(data_inf_cat)

        ## Concate
        data_inf_final = np.concatenate([data_inf_num_scaled, data_inf_cat_encoded], axis=1)

        y_pred_inf = model_lin_reg.predict(data_inf_final)

        st.write('## Rating',str(int(y_pred_inf[0])))

if __name__=='__main__':
    run_pred()

def __call__():  # or define a top-level function and pass that
    st.title("prediction")
    run_pred()