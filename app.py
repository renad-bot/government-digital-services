from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Digital Services Analytics", layout="wide")
st.title("Government Digital Services | Performance Dashboard")
st.caption("Synthetic data • One month • Not official statistics")
df = pd.read_csv(Path(__file__).with_name("services.csv"))
df["errors_per_1000"] = 1000 * df.errors / df.users
selected = st.sidebar.multiselect("Services", df.service.tolist(), default=df.service.tolist())
d = df[df.service.isin(selected)]
if d.empty:
    st.info("Select at least one service.")
    st.stop()
a,b,c,e = st.columns(4)
a.metric("Service-level users", f"{d.users.sum():,}")
b.metric("Reported errors", int(d.errors.sum()))
c.metric("Mean service satisfaction", f"{d.satisfaction.mean():.1f}%")
e.metric("Errors / 1,000 users", f"{1000*d.errors.sum()/d.users.sum():.2f}")
left,right = st.columns(2)
left.plotly_chart(px.bar(d.sort_values("users"), x="users", y="service", orientation="h", title="Service usage"), use_container_width=True)
right.plotly_chart(px.bar(d.sort_values("satisfaction"), x="satisfaction", y="service", orientation="h", title="Satisfaction (%)", range_x=[0,100]), use_container_width=True)
left.plotly_chart(px.bar(d.sort_values("errors_per_1000"), x="errors_per_1000", y="service", orientation="h", title="Errors per 1,000 users"), use_container_width=True)
right.plotly_chart(px.scatter(d, x="errors_per_1000", y="satisfaction", size="users", hover_name="service", title="Errors vs satisfaction"), use_container_width=True)
if len(d)>1:
    st.plotly_chart(px.imshow(d[["users","errors","satisfaction","errors_per_1000"]].corr(), text_auto=".2f", zmin=-1,zmax=1,color_continuous_scale="RdBu_r",title="Exploratory correlations"),use_container_width=True)
st.subheader("Service improvement priorities")
st.dataframe(d.sort_values("errors_per_1000",ascending=False), hide_index=True)
st.caption("Satisfaction is an unweighted service mean. User counts may overlap. Correlation does not establish causation.")
