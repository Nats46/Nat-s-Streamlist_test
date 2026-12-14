import streamlit as st
from eda import run            # ← a plain function, not the module
from prediction import run_pred

pg_eda  = st.Page(run,       title="EDA",       icon="📊")
pg_pred = st.Page(run_pred,  title="Prediction", icon="🔮")

page = st.navigation([pg_eda, pg_pred])
page.run()   