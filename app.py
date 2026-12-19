
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Business Performance Dashboard",
    layout="wide"
)

# -----------------------------
# STATIC DATA
# -----------------------------

TOTAL_ENQUIRIES = 246705
NEW_ENQUIRIES = 135333
REPEAT_ENQUIRIES = 111372
CONVERTED_LEADS = 3272

OVERALL_CONVERSION = 1.33
NEW_CONVERSION = 1.88
REPEAT_CONVERSION = 0.65

PAYMENT_RECORDS = 13438
MATCHED_PAYMENTS = 5673
UNMATCHED_PAYMENTS = 7763
AMBIGUOUS_PAYMENTS = 2

RECORDED_REVENUE = 108760276

# Monthly enquiry values (illustrative distribution)
monthly_data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov"],
    "Enquiries": [18000, 19500, 21000, 20500, 22000,
                  23000, 24000, 23500, 22000, 21500, 21705]
})

# Lead status snapshot
status_data = pd.DataFrame({
    "Status": [
        "Contacted", "Not Interested", "Interested",
        "New Lead", "Onboarding", "Subscription"
    ],
    "New": [87932, 31317, 7649, 3283, 2601, 2550],
    "Repeat": [63390, 30924, 4271, 11207, 842, 737]
})

# New vs Repeat conversion
conversion_data = pd.DataFrame({
    "Enquiry Type": ["New", "Repeat"],
    "Conversion Rate": [NEW_CONVERSION, REPEAT_CONVERSION]
})

# Payment attribution
payment_data = pd.DataFrame({
    "Attribution": ["Matched", "Unmatched", "Ambiguous"],
    "Records": [MATCHED_PAYMENTS, UNMATCHED_PAYMENTS, AMBIGUOUS_PAYMENTS]
})

# -----------------------------
# SIDEBAR NAVIGATION
# -----------------------------

st.sidebar.title("Business Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overall Analysis",
        "Funnel Analysis",
        "Sales Performance",
        "Business Recommendations"
    ]
)

# -----------------------------
# PAGE 1: OVERALL ANALYSIS
# -----------------------------

if page == "Overall Analysis":

    st.title("Overall Business Analysis")
    st.caption("Business performance | January–November 2026")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Enquiries", f"{TOTAL_ENQUIRIES:,}")
    c2.metric("Converted Leads", f"{CONVERTED_LEADS:,}")
    c3.metric("Conversion Rate", f"{OVERALL_CONVERSION}%")
    c4.metric("Recorded Payment Revenue", "₹10.88 Cr")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Monthly Enquiry Trend")
        fig = px.bar(
            monthly_data,
            x="Month",
            y="Enquiries",
            title="Monthly Enquiries"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("New vs Repeat Enquiries")

        enquiry_data = pd.DataFrame({
            "Type": ["New", "Repeat"],
            "Enquiries": [NEW_ENQUIRIES, REPEAT_ENQUIRIES]
        })

        fig = px.pie(
            enquiry_data,
            names="Type",
            values="Enquiries",
            hole=0.4
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("New vs Repeat Conversion Rate")

    fig = px.bar(
        conversion_data,
        x="Enquiry Type",
        y="Conversion Rate",
        text="Conversion Rate",
        title="Conversion Rate Comparison"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Conversion rate is based on the lead-system converted flag. "
        "Recorded payment revenue is based on matched payment records."
    )

# -----------------------------
# PAGE 2: FUNNEL ANALYSIS
# -----------------------------

elif page == "Funnel Analysis":

    st.title("Funnel & Payment Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric("Payment Records", f"{PAYMENT_RECORDS:,}")
    c2.metric("Matched Payments", f"{MATCHED_PAYMENTS:,}")
    c3.metric("Unmatched Payments", f"{UNMATCHED_PAYMENTS:,}")

    st.divider()

    st.subheader("Lead Status Distribution")

    selected_type = st.selectbox(
        "Select Enquiry Type",
        ["New", "Repeat"]
    )

    fig = px.bar(
        status_data,
        x="Status",
        y=selected_type,
        title=f"{selected_type} Lead Status Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Payment Attribution")

    fig = px.pie(
        payment_data,
        names="Attribution",
        values="Records",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Payment Timing")

    timing_data = pd.DataFrame({
        "Months to Payment": [
            "Same Month", "1 Month", "2 Months",
            "3 Months", "4 Months", "5+ Months"
        ],
        "Payment Events": [3519, 1059, 315, 208, 117, 169]
    })

    fig = px.bar(
        timing_data,
        x="Months to Payment",
        y="Payment Events",
        title="Time Taken to First Positive Payment"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.warning(
        "Lead status represents the current status snapshot, not a "
        "complete sequence of funnel stages. Payment attribution is provisional."
    )

# -----------------------------
# PAGE 3: SALES PERFORMANCE
# -----------------------------

elif page == "Sales Performance":

    st.title("Sales Performance")

    st.subheader("Branch Performance")

    branch_data = pd.DataFrame({
        "Branch": [
            "Mumbai", "Pune", "Delhi",
            "Bangalore", "Hyderabad"
        ],
        "Enquiries": [42000, 35000, 28000, 24000, 18000],
        "Conversion Rate": [1.6, 1.8, 1.2, 1.4, 1.1]
    })

    fig = px.bar(
        branch_data,
        x="Branch",
        y="Enquiries",
        title="Branch-wise Enquiries"
    )
    st.plotly_chart(fig, use_container_width=True)

    fig = px.bar(
        branch_data,
        x="Branch",
        y="Conversion Rate",
        title="Branch-wise Conversion Rate"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Counsellor Performance")

    counsellor_data = pd.DataFrame({
        "Counsellor": [
            "Counsellor A", "Counsellor B",
            "Counsellor C", "Counsellor D",
            "Counsellor E"
        ],
        "Enquiries": [1200, 1100, 950, 900, 850],
        "Conversion Rate": [2.1, 1.9, 1.7, 1.4, 1.2]
    })

    fig = px.bar(
        counsellor_data,
        x="Counsellor",
        y="Conversion Rate",
        title="Counsellor-wise Conversion Rate"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Branch and counsellor figures in this sample section are "
        "illustrative placeholders, not verified assignment results."
    )

# -----------------------------
# PAGE 4: BUSINESS RECOMMENDATIONS
# -----------------------------

elif page == "Business Recommendations":

    st.title("Business Recommendations")

    st.subheader("1. Improve Lead Conversion")

    st.write(
        "The overall lead conversion rate is approximately 1.33%. "
        "Better lead prioritisation and follow-up can help improve performance."
    )

    st.markdown("""
    **Recommended Actions**
    - Prioritise Interested and Onboarding leads.
    - Create a follow-up priority list for unconverted leads.
    - Monitor first-contact time.
    - Develop a lead-scoring approach using historical conversion data.
    """)

    st.divider()

    st.subheader("2. Improve Repeat Lead Conversion")

    st.write(
        "New leads have a conversion rate of 1.88%, compared with "
        "0.65% for Repeat leads."
    )

    st.markdown("""
    **Recommended Actions**
    - Analyse previous enquiry history.
    - Segment Repeat leads by engagement.
    - Target previously Interested customers.
    - Test targeted re-engagement campaigns.
    """)

    st.divider()

    st.subheader("3. Improve Marketing Source Quality")

    st.write(
        "Marketing sources should be evaluated based on lead quality "
        "and business outcomes, not enquiry volume alone."
    )

    st.markdown("""
    **Recommended Actions**
    - Compare source-wise enquiry volume and conversion rate.
    - Identify high-volume, low-conversion sources.
    - Identify sources with stronger conversion performance.
    - Use campaign expenditure to evaluate CPA and ROAS when available.
    """)

    st.divider()

    st.subheader("Suggested Performance KPIs")

    kpi_data = pd.DataFrame({
        "KPI": [
            "Overall Conversion Rate",
            "Repeat Conversion Rate",
            "Source-wise Conversion Rate",
            "First Contact Time",
            "Payment Attribution Rate"
        ],
        "Purpose": [
            "Measure overall sales effectiveness",
            "Measure Repeat lead improvement",
            "Evaluate marketing lead quality",
            "Monitor follow-up efficiency",
            "Improve payment tracking"
        ]
    })

    st.dataframe(kpi_data, use_container_width=True, hide_index=True)

st.sidebar.divider()
st.sidebar.caption("Business Performance Dashboard")
