import plotly.graph_objects as go

def plot_forecast(df, forecast_price, stock_code):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x = df['Date'],
            y = df['Close'],
            mode = 'lines',
            name="Historical Price"
        )
    )

    forecast_index = list(range(len(df), len(df) + len(forecast_price)))

    fig.add_trace(
        go.Scatter(
            x=forecast_index,
            y=forecast_price,
            mode = "lines",
            name="Forecast",
        )
    )

    fig.update_layout(
        title = f"{stock_code} Stock Forecast",
        xaxis_title = "Time",
        yaxis_title = "Price",
    )

    return fig