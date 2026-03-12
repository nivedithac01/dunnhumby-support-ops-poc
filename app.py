import streamlit as st
from sample_data import av_issues, onboarding_readiness, stock_levels, ticket_summary


st.set_page_config(page_title="dunnhumby Support Ops POC", layout="wide")

st.title("dunnhumby Support Ops POC")
st.caption("Support operations visibility for office IT environments")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Open Tickets", ticket_summary["open_tickets"])
col2.metric("SLA Risk", ticket_summary["sla_risk"])
col3.metric("AV Issues This Week", ticket_summary["av_incidents"])
col4.metric("Ready for Onboarding", ticket_summary["onboarding_ready"])

st.subheader("Support Queue Overview")
st.dataframe(ticket_summary["table"], use_container_width=True)

st.subheader("Device Stock Risk")
st.dataframe(stock_levels, use_container_width=True)

st.subheader("Meeting Room and AV Issues")
st.dataframe(av_issues, use_container_width=True)

st.subheader("Onboarding Readiness")
st.dataframe(onboarding_readiness, use_container_width=True)
