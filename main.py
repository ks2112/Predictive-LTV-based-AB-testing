import streamlit as st
from datetime import datetime

from structure.data_loader import load_stock_data
from structure.forecasting import SARIMAForecaster
from structure.investment_stimulator import simulate_investment
from structure.ab_testing import run_ab_testing
from structure.visualization import plot_forecast

st.set_page_config(page_title="Stock A/B Testing", layout="wide")
st.title("Stock A/B Testing using SARIMA")
st.sidebar.header("User Input")

stock_a = st.sidebar.text_input("Stock A","AAPL")
stock_b = st.sidebar.text_input("Stock B","TSLA")

forecast_days = st.sidebar.slider("Forecast Days",7,60,30)

investment_amount = st.sidebar.number_input(
    "Investment Amount",
    min_value=1000,
    value=100000,
)

start_date = st.sidebar.date_input(
    "Start Date",
    value=datetime(2020, 1, 1),
)

end_date = st.sidebar.date_input("End Date",value=datetime.today())

if st.button("Run Analysis"):

    with st.spinner("Loading data.."):
        df_a = load_stock_data(stock_a, start_date, end_date)
        df_b = load_stock_data(stock_b, start_date, end_date)

    st.subheader("Historical Data")

    col1, col2 = st.columns(2)

    with col1:
        st.write(df_a.tail())

    with col2:
        st.write(df_b.tail())

    #forecasting
    model_a = SARIMAForecaster()
    model_b = SARIMAForecaster()


    model_a.train(df_a['Close'])
    model_b.train(df_b['Close'])

    forecast_a = model_a.forecast(steps=forecast_days)
    forecast_b = model_b.forecast(steps=forecast_days)

    st.subheader("Forecast Charts")

    fig_a = plot_forecast(df_a, forecast_a, stock_a)
    fig_b = plot_forecast(df_b, forecast_b, stock_b)

    st.plotly_chart(fig_a, use_container_width=True)
    st.plotly_chart(fig_b, use_container_width=True)

    #investment simulation

    current_price_a = df_a['Close'].iloc[-1]
    current_price_b = df_b['Close'].iloc[-1]

    result_a = simulate_investment(
        investment_amount,
        current_price_a,
        forecast_a,
    )
    result_b = simulate_investment(
        investment_amount,
        current_price_b,
        forecast_b,
    )

    st.subheader("Results")

    col3, col4 = st.columns(2)

    with col3:
        st.metric("Group A Final Value", f"₹{result_a['final_value']:.2f}")
        st.metric("Group A ROI", f"{result_a['roi']:.2f}%")

    with col4:
        st.metric("Group B Final Value", f"₹{result_b['final_value']:.2f}")
        st.metric("Group B ROI", f"{result_b['roi']:.2f}%")

    #ab testing
    ab_results = run_ab_testing(
        result_a["portfolio_value"],
        result_b["portfolio_value"],
    )

    st.subheader("Results")
    st.write(f"T-Statistic: {ab_results['t_statistic']:.4f}")
    st.write(f"P-Value: {ab_results['p_value']:.4f}")
    st.write(f"Mean Group A Return: {ab_results['mean_a']:.2f}")
    st.write(f"Mean Group B Return: {ab_results['mean_b']:.2f}")

    st.success(ab_results["decision"])
