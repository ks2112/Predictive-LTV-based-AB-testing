

def simulate_investment(initial_amount, current_price, forecast_price):
    share = initial_amount /current_price
    portfolio_value = share*forecast_price
    final_value = portfolio_value.iloc[-1]
    roi = ((final_value - initial_amount)/ initial_amount)*100
    return {
        'roi': roi,
        'final_value': final_value,
        'portfolio_value': portfolio_value,
        'share': share,
    }